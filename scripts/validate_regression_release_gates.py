from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def require(path: str, *fragments: str) -> None:
    text = (ROOT / path).read_text(encoding="utf-8")
    missing = [fragment for fragment in fragments if fragment not in text]
    if missing:
        raise SystemExit(f"{path}: missing required gate fragments: {missing}")


def main() -> None:
    require(
        ".github/workflows/ci.yml",
        "branches: [main, phase8/workitem-execution-foundation]",
        "'backend/**'",
        "'frontend/**'",
        "'scripts/**'",
        "'docs/releases/**'",
        "'docker-compose*.yml'",
        "Validate Alembic graph traversal",
        "Backend tests",
        "Production build",
        "Build and verify untagged prepare-only release packages",
        "PREPARE_ONLY_PACKAGE_SMOKE=PASS",
    )
    require(
        ".github/workflows/release-artifact.yml",
        "workflow_dispatch:",
        "mode:",
        "prepare-only",
        "publish",
        "Checkout exact release ref",
        "Verify checked-out commit and tag identity",
        "Download and verify exact-SHA Production Certification evidence",
        "gh run view",
        "gh run download",
        "certification_run_id",
        "contents: write",
        "Publish is allowed only by explicit workflow_dispatch",
        "Publish requires exact ref refs/tags/$version",
        "refusing to overwrite or clobber",
        "gh release list --limit 1000",
        "EXACT_SHA_PRODUCTION_CERTIFICATION=PASS",
        "gh release create",
        "--verify-tag",
        "ref:",
        "Verify base package checksum",
        "Verify four edition packages",
        "if-no-files-found: error",
        "source_tag",
        "vendor_release_version",
        "certification-evidence.json.sha256",
    )
    workflow = (ROOT / ".github/workflows/release-artifact.yml").read_text(encoding="utf-8")
    if "--clobber" in workflow:
        raise SystemExit("release workflow must never overwrite existing release assets")
    if "Publish is allowed only by explicit workflow_dispatch" not in workflow:
        raise SystemExit("release publication must require explicit manual dispatch")

    # Keep runtime and edition manifests honest about package version versus
    # an actual immutable Git tag. This is a source-level contract check only.
    require(
        "scripts/build_release_package.py",
        '"source_tag": tag',
        '"certification_evidence": args.certification_evidence',
    )
    require(
        "scripts/build_edition_packages.py",
        "commit_sha",
        "source_tag = _source_tag()",
        '"release_version": release_version',
        '"vendor_release_version": args.release_tag',

    )
    require(
        "scripts/validate_edition_packages.py",
        "vendor_release_version",
        "source_tag",
        "checksum mismatch",
    )

    print("REGRESSION_RELEASE_GATE_CONTRACT=PASS")


if __name__ == "__main__":
    main()
