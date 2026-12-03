"""Summarize selected evidence from a local CycloneDX 1.6 JSON BOM."""

import argparse
from collections import Counter
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import sys


COMPONENT_TYPES = set(
    "application framework library container platform operating-system device device-driver "
    "firmware file machine-learning-model data cryptographic-asset".split()
)
CRYPTO_TYPES = {"algorithm", "protocol", "certificate", "related-crypto-material"}
VEX_STATES = set("resolved resolved_with_pedigree exploitable in_triage false_positive not_affected".split())
VEX_REASONS = set(
    "code_not_present code_not_reachable requires_configuration requires_dependency "
    "requires_environment protected_by_compiler protected_at_runtime protected_at_perimeter "
    "protected_by_mitigating_control".split()
)
CVE = re.compile(r"CVE-[0-9]{4}-[0-9]{4,}", re.ASCII)
GHSA = re.compile(r"GHSA(?:-[23456789cfghjmpqrvwx]{4}){3}", re.ASCII)
ALGORITHM = re.compile(
    r"RSA(?:-(?:1024|2048|3072|4096))?|ECDSA|ECDH|Ed25519|X25519|"
    r"ML-KEM(?:-(?:512|768|1024))?|ML-DSA(?:-(?:44|65|87))?|SLH-DSA|"
    r"AES(?:-(?:128|192|256)(?:-GCM|-CBC)?)?|SHA-(?:1|224|256|384|512)", re.I | re.ASCII
)


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("JSON contains duplicate member names")
        obj[key] = value
    return obj


def invalid_constant(_):
    raise ValueError("JSON contains a non-finite number")


def timestamp(value):
    pattern = r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,9})?(?:Z|[+-][0-9]{2}:[0-9]{2})"
    if isinstance(value, str) and re.fullmatch(pattern, value):
        try:
            datetime.fromisoformat(re.sub(r"\.\d+", "", value).replace("Z", "+00:00"))
            return value
        except ValueError:
            return None
    return None


def read_local(path):
    if str(path).replace("\\", "/").startswith("//") or "://" in str(path):
        raise ValueError("supply an ordinary local JSON file")
    local = Path(path).resolve(strict=True)
    if str(local).replace("\\", "/").startswith("//") or not local.is_file():
        raise ValueError("supply an ordinary local JSON file")
    data = local.read_bytes()
    obj = json.loads(data, object_pairs_hook=unique_object, parse_constant=invalid_constant)
    if not isinstance(obj, dict):
        raise ValueError("expected a JSON object at the root")
    return obj, sha256(data).hexdigest()


def objects(parent, field, base):
    items = parent.get(field, [])
    if not isinstance(items, list):
        raise ValueError(f"{base}/{field} must be an array")
    for index, item in enumerate(items):
        pointer = f"{base}/{field}/{index}"
        if not isinstance(item, dict):
            raise ValueError(f"{pointer} must be an object")
        yield item, pointer


def choice(obj, key, allowed, path):
    value = obj.get(key)
    if key in obj and (not isinstance(value, str) or value not in allowed):
        raise ValueError(f"{path}/{key} has an invalid value for CycloneDX 1.6")
    return value


def nested(items, field):
    for item, pointer in items:
        yield item, pointer
        yield from nested(objects(item, field, pointer), field)


def add_ref(item, pointer, refs):
    if "bom-ref" in item:
        ref = item["bom-ref"]
        if not isinstance(ref, str) or not ref or ref in refs:
            raise ValueError(f"{pointer}/bom-ref must be a unique non-empty string")
        refs[ref] = pointer


def inventory(bom):
    meta = bom.get("metadata", {})
    if not isinstance(meta, dict):
        raise ValueError("/metadata must be an object")
    roots = []
    if "component" in meta:
        if not isinstance(meta["component"], dict):
            raise ValueError("/metadata/component must be an object")
        roots.append((meta["component"], "/metadata/component"))
    roots.extend(objects(bom, "components", ""))
    refs, crypto, counts = {}, [], Counter()
    for item, path in nested(roots, "components"):
        kind = choice(item, "type", COMPONENT_TYPES, path)
        if kind is None or not isinstance(item.get("name"), str):
            raise ValueError(f"{path} requires a component type and name")
        counts[kind] += 1
        add_ref(item, path, refs)
        if kind != "cryptographic-asset":
            continue
        row = {"pointer": path}
        if "cryptoProperties" in item:
            props = item["cryptoProperties"]
            if not isinstance(props, dict) or "assetType" not in props:
                raise ValueError(f"{path}/cryptoProperties requires an assetType")
            row["asset_type"] = choice(props, "assetType", CRYPTO_TYPES, path + "/cryptoProperties")
            if row["asset_type"] == "algorithm" and ALGORITHM.fullmatch(item["name"]):
                row["algorithm_label"] = item["name"].upper()
        crypto.append(row)
    for item, path in nested(objects(bom, "services", ""), "services"):
        add_ref(item, path, refs)
    return dict(counts), crypto, refs


def printed_id(value):
    if isinstance(value, str) and (CVE.fullmatch(value) or GHSA.fullmatch(value)):
        return value
    return None


def statements(bom, refs, kev):
    rows = []
    for vuln, path in objects(bom, "vulnerabilities", ""):
        row = {"pointer": path}
        ids = set()
        if printed_id(vuln.get("id")):
            row["id"] = vuln["id"]
            ids.add(vuln["id"])
        for alias, _ in objects(vuln, "references", path):
            if printed_id(alias.get("id")):
                ids.add(alias["id"])
        if ids - {row.get("id")}:
            row["alias_ids"] = sorted(ids - {row.get("id")})
        if kev is not None:
            row["local_kev_matches"] = sorted(ids.intersection(kev))
        if "analysis" in vuln:
            vex = vuln["analysis"]
            if not isinstance(vex, dict):
                raise ValueError(f"{path}/analysis must be an object")
            row["reported_analysis"] = {"pointer": path + "/analysis"}
            for key, allowed in (("state", VEX_STATES), ("justification", VEX_REASONS)):
                if key in vex:
                    row["reported_analysis"][key] = choice(vex, key, allowed, path + "/analysis")
        if "affects" in vuln:
            targets = []
            for target, target_path in objects(vuln, "affects", path):
                ref = target.get("ref")
                if not isinstance(ref, str) or not ref:
                    raise ValueError(f"{target_path}/ref must be a non-empty string")
                entry = {"pointer": target_path}
                if ref in refs:
                    entry["target_pointer"] = refs[ref]
                else:
                    entry["reference_resolution"] = "outside_index_or_unresolved"
                if "versions" in target:
                    version_rows = []
                    for version, version_path in objects(target, "versions", target_path):
                        version_row = {"pointer": version_path}
                        if "status" in version:
                            version_row["reported_status"] = choice(
                                version, "status", {"affected", "unaffected", "unknown"}, version_path
                            )
                        version_rows.append(version_row)
                    entry["version_constraints"] = version_rows
                targets.append(entry)
            row["reported_affects"] = targets
        rows.append(row)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bom", help="path to a local CycloneDX 1.6 JSON BOM")
    parser.add_argument("--kev", help="path to a local CISA KEV JSON catalog snapshot")
    args = parser.parse_args()
    try:
        bom, digest = read_local(args.bom)
        if bom.get("bomFormat") != "CycloneDX" or bom.get("specVersion") != "1.6":
            raise ValueError("expected CycloneDX JSON specVersion 1.6")
        summary = {"bom_sha256": digest, "spec_version": "1.6"}
        counts, crypto, refs = inventory(bom)
        meta = bom.get("metadata", {})
        if declared_time := timestamp(meta.get("timestamp")):
            summary["bom_declared_timestamp"] = declared_time
        for prop, _ in objects(meta, "properties", "/metadata"):
            if prop.get("name") == "example:synthetic" and prop.get("value") == "true":
                summary["declared_synthetic_example"] = True
        summary["component_counts"] = counts
        summary["crypto_inventory"] = crypto
        kev = None
        if args.kev:
            feed, kev_digest = read_local(args.kev)
            if "vulnerabilities" not in feed:
                raise ValueError("KEV catalog requires /vulnerabilities")
            kev = set()
            for record, path in objects(feed, "vulnerabilities", ""):
                cve = record.get("cveID")
                if not isinstance(cve, str) or not CVE.fullmatch(cve):
                    raise ValueError(f"invalid CVE identifier at KEV {path}/cveID")
                kev.add(cve)
            summary["kev_snapshot_sha256"] = kev_digest
            if released := timestamp(feed.get("dateReleased")):
                summary["kev_declared_release"] = released
        summary["vulnerabilities_section_present"] = "vulnerabilities" in bom
        summary["reported_vulnerabilities"] = statements(bom, refs, kev)
        summary["caveats"] = [
            "Counts cover metadata.component, root components and their nested components. Services are indexed only for references.",
            "A BOM records declared inventory at a point in time. Missing entries do not establish coverage, deployment or absence of risk.",
            "Only selected fields, recognized algorithm labels and CVE/GHSA IDs are shown. Use pointers to review source context locally.",
            "Reported analysis and version constraints require product, version, source and date verification. A KEV ID match alone cannot establish applicability.",
        ]
        print(json.dumps(summary, ensure_ascii=True, indent=2))
    except (OSError, ValueError, RecursionError) as error:
        if isinstance(error, OSError):
            parser.exit(2, "Input error: could not read the local JSON file.\n")
        parser.exit(2, f"Input error: {error}\n")


if __name__ == "__main__":
    main()
