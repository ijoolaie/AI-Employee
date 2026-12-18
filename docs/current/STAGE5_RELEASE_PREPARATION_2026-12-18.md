# Stage 5 — Release preparation checkpoint

**Verified:** 2026-12-18  
**Repository:** `ijoolaie/AI-Employee`  
**Preparation branch:** `chore/arm64-stage5-release-preparation-20261218`  
**Base:** Stage 4 documentation HEAD `3d853b4cafad4c9538fab623356d68ea80f027db`  
**Stage 4 CI-tested source/workflow SHA:** `72516bb31156b580d0df3fc55cf936954ad0ae97`  
**Default branch:** `main` at `ff9c6b128acbc2cffaedcf9195820d15dcfe5106`  
**Latest published release:** `v1.4.17` at `b403c0dcdea579e017738a6fdea138c2b1a2999c`  
**Proposed next version:** `v1.4.18` (provisional only; not reserved, tagged, or published)

## Decision

**NO-GO — release candidate is not yet certified or publishable.**

This checkpoint records the preflight and implements a two-mode release workflow. It does not claim that a release artifact was built, that exact-SHA Production Certification passed, or that product acceptance is complete.

## Verified preparation evidence

- Stages 1–4 have recorded completion evidence. Stage 4 full CI passed on exact source/workflow SHA `72516bb31156b580d0df3fc55cf936954ad0ae97` (run [50322821540](https://github.com/ijoolaie/AI-Employee/actions/runs/50322821540)).
- Stage 4's ten extended-stability gates passed; their evidence and limitations are recorded in `docs/00_START_HERE/CURRENT_STATUS.md`.
- `main` remains at `ff9c6b128acbc2cffaedcf9195820d15dcfe5106`. The Stage 3/4 work is on isolated, unmerged branches. Therefore the proposed candidate source is the Stage 4 branch, not current `main`.
- The release workflow now separates `prepare-only` (artifact generation and review; no publication) from explicit `publish` (manual-only, existing exact version tag, successful Production Certification run ID, checksum/identity validation, no clobber). The runtime and edition manifests now distinguish a package version from an actual Git tag.
- The workflow was not dispatched because the available GitHub connector does not expose a workflow-dispatch action. Therefore the new prepare-only/publish path is implemented but not yet runtime-verified by a GitHub Actions run.
- Release metadata confirms `v1.4.17` remains the latest published release. The backend/frontend package version `1.1.1` and API version `1.0.0-rc.8` are separate internal metadata values; they must not be blindly rewritten to the product release version.

## Release blockers

1. **No exact-SHA Production Certification for the proposed candidate.** Stage 4 CI and stability workflows are not a substitute for the dedicated Production Certification gate. The exact candidate SHA must pass that gate before publication.
2. **Candidate is not on `main`.** Stage 3/4 branches remain unmerged. No merge is performed as part of this preparation checkpoint.
3. **Separate product acceptance remains open.** Issue [#1350](https://github.com/ijoolaie/AI-Employee/issues/1350) is still OPEN; human Vendor/Reseller/Customer portal UX acceptance and audit/migration closeout are outstanding. Stages 1–4 do not close this gate.
4. **Security alert status needs fresh review.** The previous snapshot reported four default-branch alerts (one critical, two high, one low); this checkpoint did not re-read alert details or claim remediation.
5. **Workflow runtime verification is NOT RUN.** The available GitHub integration can inspect and edit repository resources but does not expose a workflow-dispatch action. Therefore neither the new `prepare-only` build nor `publish` path was executed. No tag, GitHub Release, artifact, or release asset was created.

## Admission checklist

- [x] Record exact current `main` SHA and latest published release identity.
- [x] Identify the Stage 4 source SHA and exact CI evidence.
- [x] Inspect release workflow and package-builder contracts.
- [x] Implement separate prepare-only and explicit publish modes with a no-clobber publication gate.
- [x] Preserve separation between package metadata, API version, and product release version.
- [ ] Merge the approved candidate source to `main` after separate review/authorization.
- [ ] Resolve or explicitly disposition the Issue #1350 product acceptance gates.
- [ ] Re-review and disposition current default-branch security alerts.
- [ ] Run dedicated Production Certification on the exact immutable candidate SHA and retain its successful `production-certification-evidence-<version>-<sha>` artifact/run ID.
- [ ] Dispatch `prepare-only` from that same SHA; verify runtime and all edition packages, manifests, migration head, checksums, secret exclusion, and certification evidence reference.
- [ ] Generate and review release notes and delivery manifest.
- [ ] Obtain explicit release-publication authorization before creating a tag or publishing assets.

## Safety boundary

No tag was created. No GitHub Release was created or modified. No artifact was published. No merge, deployment, production access, persistent database mutation, or secret access occurred. Stage 6 deployment remains NOT STARTED and requires separate explicit authorization.

## Exit status

The release-preparation audit is documented, but the release candidate itself is **BLOCKED / NOT READY** pending the checklist above. Do not mark Stage 5 complete or start Stage 6 based solely on Stages 1–4 CI evidence.
