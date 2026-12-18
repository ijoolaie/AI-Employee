#!/usr/bin/env python3
"""Validate generated Vendor, Self-Hosted, Reseller and Customer packages."""
from __future__ import annotations

import argparse
import hashlib
import json
import tarfile
from pathlib import Path

EXPECTED = {"vendor", "self-hosted", "reseller", "customer"}
SECRET_NAMES = {".env", ".env.local", ".env.production", ".env.production.local"}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _validate_archive(
    path: Path,
    *,
    edition: str,
    release_version: str,
    source_tag: str | None,
    commit_sha: str,
) -> None:
    if not path.exists():
        raise SystemExit(f"missing artifact: {path}")
    with tarfile.open(path, "r:gz") as tar:
        members = [m for m in tar.getmembers() if m.isfile()]
        if not members:
            raise SystemExit(f"empty artifact: {path}")
        names = {Path(m.name).name for m in members}
        if SECRET_NAMES & names:
            raise SystemExit(
                f"{edition}: secret file included in artifact: {sorted(SECRET_NAMES & names)}"
            )
        manifest_members = [
            m for m in members
            if m.name.endswith("/delivery/profile/EDITION-MANIFEST.json")
        ]
        profile_members = [
            m for m in members
            if m.name.endswith("/delivery/profile/PROFILE.json")
        ]
        if len(manifest_members) != 1 or len(profile_members) != 1:
            raise SystemExit(f"{edition}: expected exactly one edition manifest and profile")
        manifest = json.load(tar.extractfile(manifest_members[0]))
        profile = json.load(tar.extractfile(profile_members[0]))
    if manifest.get("edition") != edition:
        raise SystemExit(f"{edition}: embedded manifest edition mismatch")
    vendor = manifest.get("vendor", {})
    if vendor.get("release_version") != release_version:
        raise SystemExit(f"{edition}: release version mismatch")
    if vendor.get("release_tag") != source_tag:
        raise SystemExit(f"{edition}: source tag mismatch")
    if vendor.get("commit_sha") != commit_sha:
        raise SystemExit(f"{edition}: source commit mismatch")
    if manifest.get("secrets", {}).get("included") is True:
        raise SystemExit(f"{edition}: manifest claims included secrets")
    if profile.get("edition") != edition:
        raise SystemExit(f"{edition}: embedded profile mismatch")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    manifest_path = root / "EDITION-RELEASE-MANIFEST.json"
    if not manifest_path.exists():
        raise SystemExit(f"missing edition release manifest: {manifest_path}")
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1:
        raise SystemExit("unsupported edition release manifest schema")
    release_version = data.get("vendor_release_version")
    source_tag = data.get("vendor_release_tag")
    commit_sha = data.get("vendor_commit_sha")
    artifacts = data.get("artifacts")
    if not isinstance(release_version, str) or not release_version.startswith("v"):
        raise SystemExit("invalid vendor release version")
    if source_tag is not None and source_tag != release_version:
        raise SystemExit("source tag must match the package version when present")
    if not isinstance(commit_sha, str) or len(commit_sha) != 40 or any(
        c not in "0123456789abcdef" for c in commit_sha.lower()
    ):
        raise SystemExit("invalid vendor commit SHA")
    if data.get("editions") != ["vendor", "self-hosted", "reseller", "customer"]:
        raise SystemExit(
            "edition manifest must declare vendor, self-hosted, reseller and customer in canonical order"
        )
    if not isinstance(artifacts, list) or {
        item.get("edition") for item in artifacts
    } != EXPECTED:
        raise SystemExit(
            "edition manifest must contain exactly vendor, self-hosted, reseller and customer artifacts"
        )
    for item in artifacts:
        edition = item["edition"]
        artifact = item["artifact"]
        path = root / edition / artifact
        if item.get("path") != f"{edition}/{artifact}":
            raise SystemExit(f"{edition}: manifest path mismatch")
        if item.get("source_commit_sha") != commit_sha:
            raise SystemExit(f"{edition}: artifact source commit mismatch")
        digest = _sha256(path)
        if digest != item.get("sha256"):
            raise SystemExit(f"{edition}: checksum mismatch")
        _validate_archive(
            path,
            edition=edition,
            release_version=release_version,
            source_tag=source_tag,
            commit_sha=commit_sha,
        )
    print("phase6 edition packages valid")
    print(f"vendor_release_version={release_version}")
    print(f"vendor_release_tag={source_tag or '(untagged)'}")
    print(f"vendor_commit_sha={commit_sha}")
    print("artifacts=vendor,self-hosted,reseller,customer")


if __name__ == "__main__":
    main()
