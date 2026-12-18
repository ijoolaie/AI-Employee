# Release Artifact Package

## Status

**Contract status:** Active template/specification  
**Latest published certified release:** `v1.4.17`  
**Release truth:** `docs/releases/RELEASE_TRUTH_LEDGER.md`

## Purpose

A release package is built from one immutable Git commit/tag and contains only approved runtime inputs. It is not a source snapshot and must never contain credentials, customer data, local state, or development caches.

## Build

For an untagged preparation build, use a provisional version label. The manifest records `source_tag: null` so a version label is never misrepresented as an existing Git tag:

```bash
python scripts/build_release_package.py v1.4.18
```

For publication, use the workflow with `mode=publish`, `ref=refs/tags/<version>`, and the successful Production Certification workflow run ID. The workflow downloads the immutable evidence artifact and verifies the run, workflow, checksum, release version, target/checked-out SHA, repository, PASS result, and zero product-gate failures before package creation.

The example next version is provisional only. It must not be tagged or published until its exact-SHA gates pass.

The command verifies that the repository has exactly one authoritative Alembic migration head and records:

- release version;
- exact source commit SHA;
- actual source tag (null for untagged prepare-only builds);
- source commit timestamp;
- Alembic migration head;
- certification-evidence reference (null for prepare-only unless supplied);
- approved runtime allowlist;
- packaged file inventory.

`source_commit_sha` MUST equal the exact immutable Git commit used to build the artifact. It MUST be the 40-character Git commit SHA and MUST NOT be inferred from the version string.

## Artifact outputs

```text
dist/release/
├── <version>/
│   └── ai-employee-<version>/
│       ├── RELEASE-MANIFEST.json
│       ├── backend/...
│       ├── frontend/...
│       ├── delivery/...
│       └── docker-compose.production.yml
├── ai-employee-<version>-runtime.tar.gz
└── SHA256SUMS
```

Archive metadata is normalized so the same source commit produces deterministic package bytes. `SHA256SUMS` is generated from the final archive.

## Runtime allowlist

The package includes approved runtime material such as:

- `backend/app`
- `backend/alembic`
- `backend/alembic.ini`
- `backend/Dockerfile`
- `backend/requirements.txt`
- `frontend`
- `delivery`
- `docker-compose.production.yml`
- `README.md`
- `CHANGELOG.md`

Tests, development environments, caches, generated frontend state, local storage and Git metadata are excluded.

## Secret boundary

The builder rejects known secret-file names and scans packaged text for private-key material and common API-key formats. Real credentials are supplied by deployment environments, never by the release archive.

## CI release gate

 `.github/workflows/release-artifact.yml` has two distinct modes:

- `prepare-only` (default for manual dispatch and automatic on tag push): checks out the exact requested ref, validates edition contracts and the single Alembic head, builds the runtime and four edition packages, verifies checksums/identity, and uploads reviewable Actions artifacts. It does **not** create a GitHub Release, tag, or release assets.
- `publish` (explicit manual dispatch only): requires an existing `refs/tags/<version>`, exact tag/commit identity, a successful exact-SHA Production Certification workflow run ID and matching immutable evidence artifact, successful package checks, and a release that does not already exist. It creates a new immutable GitHub Release with `--verify-tag`; it never overwrites or clobbers an existing release.

A tag push is intentionally prepare-only. Publication requires a separate explicit dispatch after review. The publish input is a successful Production Certification workflow run ID; the workflow downloads the named evidence artifact, verifies its checksum and exact `release_version`, `target_sha`, `checked_out_sha`, run ID, repository, PASS result and zero product-gate failures. It does not trust a caller-supplied arbitrary file path.

## Current evidence

Historical release-system example — **v1.2.0** (not the current release):

- Release workflow run: `32738347495`
- Runtime artifact: `ai-employee-v1.2.0-runtime`
- Editions artifact: `ai-employee-v1.2.0-editions`

This evidence is release-system evidence only. It does not by itself certify an externally deployed production target.

## Acceptance

- [x] Versioned runtime artifact builder.
- [x] Exact commit identity in release manifest.
- [x] Migration head recorded and single-head enforced.
- [x] Release artifact checksum generated.
- [x] Deterministic archive metadata.
- [x] Secret-file exclusion and content scan.
- [x] Separate prepare-only and explicit publish workflow modes.
- [x] Real release-system evidence retained for v1.2.0.

## Stage 5 workflow safety boundary\n\n- Top-level workflow permission is read-only; only the publish job receives `contents: write`.\n- Publish requires explicit `workflow_dispatch`, an existing exact version tag, and a successful exact-SHA Production Certification run ID whose immutable artifact matches the tagged commit.\n- Publish refuses to proceed if the GitHub Release already exists; asset clobbering is not permitted.\n- An untagged preparation manifest records no source tag; the edition manifest separately records the package version and actual source tag.\n\n## Next artifact work

Future release/package changes must preserve the distinction between:

- current certified vendor release;
- active implementation baseline;
- historical release evidence;
- externally deployed production evidence.
