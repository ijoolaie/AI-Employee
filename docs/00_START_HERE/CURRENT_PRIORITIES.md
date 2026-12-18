# Stage 5 priority — release candidate admission (verified 2026-12-18)

1. Keep proposed next version `v1.4.18` provisional; latest published release remains `v1.4.17`.
2. Resolve the Stage 3/4 review/merge boundary before selecting the immutable candidate SHA.
3. Close or explicitly disposition Issue #1350's human portal UX and audit/migration acceptance gates.
4. Re-read and disposition current default-branch security alerts.
5. Run Production Certification on the exact candidate SHA and retain the successful evidence artifact/run ID.
6. Dispatch `prepare-only` on that exact SHA; verify runtime + four edition packages, manifests, single migration head, checksums, secret exclusion, and certification evidence.
7. Review release notes/manifest and obtain separate explicit authorization before tag and publish. Stage 6 deployment remains separately gated.

Stage 5 implementation: separate `prepare-only` and explicit manual `publish` modes are committed on `chore/arm64-stage5-release-preparation-20261218`. Draft PR #1524 has 25/25 triggered workflows green on PR head `334c786fc96f787378e03aedb0faf5dc4cc58c1b` (CI run 50352748986). The CI prepare-only smoke successfully built/validated the untagged runtime and four edition packages. Release workflow orchestration/publish remain NOT RUN because workflow dispatch is not exposed; exact-candidate Production Certification remains outstanding. Candidate admission remains NO-GO pending the gates above. Details: `docs/current/STAGE5_RELEASE_PREPARATION_2026-12-18.md`.


---

# Current priorities - verified 2026-12-18

Current origin/main: ff9c6b128acbc2cffaedcf9195820d15dcfe5106
Stage 4 branch: chore/arm64-stage4-extended-stability-20261218
CI-tested source/workflow SHA: 72516bb31156b580d0df3fc55cf936954ad0ae97; later branch commits are documentation-only.
Stage 4 full CI: run 50322821540 SUCCESS; 10 distinct stability gates passed, with HA repeated twice and load repeated three times.

1. Stage 1 ARM64 compatibility proof: COMPLETE.
2. Stage 2 ARM64 production-like integration: COMPLETE.
3. Stage 3 core-feature tests: COMPLETE on isolated branch; not merged to main.
4. Stage 4 extended stability: COMPLETE on isolated branch; not merged to main.
5. Stage 5 release preparation: IN PROGRESS; preflight audit recorded, candidate NO-GO pending exact-SHA certification and admission blockers.
6. Stage 6 real deployment: NOT STARTED.
7. Stage 7 final handoff: NOT STARTED.

Issue #1350 remains OPEN and separate from this staged engineering sequence. Its remaining order is P0 open-PR dispositions, P1 human portal UX acceptance, P2 existing audit attribution and synthetic migration compatibility closeout, P3 one bounded final technical/required-CI pass, then P4 evidence publication and closure. Stage 4 does not bypass P1/P2 or close Issue #1350.

Open PR snapshot from the latest reviewed inventory: 14 Dependabot PRs had green checks; #1511 was held for a failing frontend E2E heading assertion; #1452 was held for unresolved human UX/navigation acceptance; #1451 remained Draft with overlap against merged #1457. No PR was merged or closed during Stages 3-4.
Default-branch security alert snapshot: 4 alerts (1 critical, 2 high, 1 low); not remediated in Stage 4.

Permanent constraints: do not begin Stage 5, merge to main, release, deploy, mutate persistent data, or access Staging/Production until separately authorized. Preserve unrelated dirty worktrees.

# Current priorities - verified 2026-12-18

Current origin/main: ff9c6b128acbc2cffaedcf9195820d15dcfe5106
Stage 3 CI-tested source/test SHA: 017a3f92b4badbbb7fbca875a0cc259397bcb17d; documentation checkpoint commit: 8b3f9555899708295b891f9c7253fd6f14c0123a on the same unmerged branch.
Stage 3 core-feature CI: run 50318124472 SUCCESS (2,103 backend passed; 150 frontend contract passed; 93 frontend unit passed; 12 Playwright passed; lint/build/migrations passed).

1. Stage 1 ARM64 compatibility proof: COMPLETE.
2. Stage 2 ARM64 production-like integration: COMPLETE.
3. Stage 3 core-feature tests: COMPLETE on the isolated branch; not merged to main.
4. Stage 4 extended stability tests: COMPLETE on the isolated Stage 4 branch; not merged to main.
5. Issue #1350 remains OPEN. Keep its separate finish-line order: P0 open-PR dispositions, P1 human portal UX acceptance, P2 existing audit attribution and synthetic migration compatibility closeout, then P3 one bounded final technical/required-CI pass, then P4 evidence publication and closure. The Stage 3 project-sequence pass does not bypass P1/P2 or close Issue #1350.

Open PR disposition snapshot: 14 Dependabot PRs have green checks and remain unmerged; #1511 is held for its failing frontend E2E heading assertion; #1452 is held for unresolved human UX/navigation acceptance; #1451 remains Draft pending final overlap/diff disposition against merged #1457. No merge/close action was taken.

Permanent constraints: do not begin Stage 5, merge to main, release, deploy, mutate persistent data, or access Staging/Production without the required explicit authorization. Preserve unrelated dirty worktrees.

# Current priorities — fixed finish-line plan (verified 2026-11-22)

Current main: `f41cd870e64def364b11cb6b8b7e2d7390052d0e`
Only active delivery track: Issue #1350. Scope is frozen.

**Canonical plan:** [Issue #1350 Finish-Line Rule and Bounded Completion Plan](../current/ISSUE_1350_FINISH_LINE_POLICY_AND_PLAN_2026-11-22.md)

1. **P0 — PR disposition:** resolve the 8 Issue-related open PRs by comparing them with merged evidence. Six Dependabot PRs remain independent maintenance.
2. **P1 — Human portal acceptance:** one actual review of Vendor, Reseller and Customer navigation, identity and allowed/denied switching. Fix only explicit requirement violations.
3. **P2 — Audit and migration closeout:** confirm existing required audit attribution and accept synthetic migration compatibility evidence. No speculative ledger or production/staging backfill.
4. **P3 — Final bounded technical pass:** reuse existing portal, isolation, async Run/Workflow and Email/WhatsApp tests; run focused checks and required CI once.
5. **P4 — Closeout:** publish exact evidence and final main SHA, then close Issue #1350 when the fixed checklist is complete. Production rollout remains under Issue #19.

**Permanent rule:** no new scope, repeated general audits, duplicate tests/PRs or hypothetical permutations without explicit approval. Normal security controls and required CI remain; redundant process is removed, not security requirements.
---

# Current priorities - verified 2026-11-21

Current main: dc514b1147e95fc713be857225bcdcc6c1af0384
Only active implementation track: Multi-Vendor tenant ownership, delegated authorization and portal acceptance - Issue #1350 (OPEN).

1. P0 - Notifications/Outbox acceptance: continue the source-backed actor ? hierarchy ? delivery-kind matrix. Email/WhatsApp commercial entitlement is now revalidated before provider I/O; ambiguous broker acknowledgement no longer overwrites dispatched/dead/uncertain rows. Remaining retry/dead-letter ownership, stale/revoked delegated context, content isolation and provider-boundary permutations need exact evidence. Do not duplicate already-covered cases.
2. P1 - Actor ? Resource ? Action: select only a concrete uncovered hierarchy/resource/action cell from the acceptance audit. Vendor descendant user administration, nested Customer file lifecycle/sibling isolation, and exact-tenant handoff recipient resolution already have merged evidence.
3. Gated - Immutable audit/failure policy: no Outbox/AssignmentCommand ledger implementation until event semantics, actor attribution, failure/privacy behavior and transaction coupling are decided.
4. Gated - Historical Vendor permission backfill: requires sanitized historical snapshot review; no staging/production rehearsal or mutation.
5. Gated - Human portal UX: requires human visual acceptance; CI is not a substitute.
6. Keep Issue #1350 OPEN until all acceptance evidence and gated decisions are complete.

Execution: start from the current handoff, status, priorities and acceptance audit; make one bounded source-backed change; run only focused checks; update documentation and Issue #1350 with verified evidence. PostgreSQL only on isolated disposable instances. No unrelated product tracks or broad repeated sweeps.

The previous 2026-11-19 priority snapshot below is retained as history and is superseded by this section.
---

## Current priorities - 2026-11-19 (supersedes older dated snapshots)

Only active path: Multi-Vendor tenant ownership, delegated authorization and portal acceptance — Issue #1350.

1. P0 - Actor x Resource x Action completion: Reseller -> direct Customer user and file lifecycles now have live PostgreSQL evidence. Vendor -> direct Customer/Reseller child-user routes do not exist; settle parent-admin authority vs child-admin identity before implementation. Continue only with remaining source-backed hierarchy permutations.
2. P1 - Exact-head isolated CI evidence: local PostgreSQL acceptance now passes for Outbox entitlement/provider fencing (8), Test Center suspended-tenant delayed execution (5), delegated Portal/reporting and sibling invoice export denial (21), and Lifecycle race/API cases (5). Run the exact-head GitHub CI evidence when the branch is authorized for CI; do not confuse local results with GitHub checks.
3. P1 - Report/analytics acceptance: delegated usage optimization and cost forecast now return HTTP 200 in the live PostgreSQL Portal scenario; exact-head CI evidence remains pending.
4. P1 - Audit attribution: grant create/revoke, portal activation, delegated invitation and Run/Workflow/Test Center worker events are source-backed. Decide whether Outbox dispatch and AssignmentCommand terminal transitions require immutable ledger entries; separately define failure-audit transaction/privacy policy for auth, permission and portal-context denials.
5. Gated - Realtime architecture decision, legacy migration rehearsal, human visual acceptance, persistent DB mutation and external release require separate explicit decisions/authorization.

Execution rule: each step begins with the updated handoff/status/priority/audit record and ends with a concise evidence update. Run only the focused check needed for that step. PostgreSQL tests may run without additional approval only against a dedicated ephemeral database, isolated from Staging/Production, with no persistent data mutation. No broad or repeated test sweeps, alternative implementation paths, or unrelated product tracks.

Project hygiene: keep only source, tests, documentation and artifacts required to reproduce/operate the project. Every test must clean up its own fixtures; ephemeral DBs and containers must be removed automatically after use. Remove generated/cache/duplicate files only after proving they are disposable; preserve all user work and operational data.

Detailed current facts and constraints: docs/current/AI_EMPLOYEE_MASTER_HANDOFF_2026-11-18.md.
Source-backed gap register: docs/current/MULTI_VENDOR_ACCEPTANCE_MATRIX_AUDIT_2026-11-08.md.

---
## Current verified checkpoint — 2026-10-31 (PostgreSQL + SMTP sink acceptance)

- Evidence baseline: `main` at `f90211484b0b64f042785cd7f69504ef0449ccd9`; PR #1327 merged the acceptance documentation as `46d1407c8171de936556dd616bc68e50fdc023ae` after all CodeQL and Release identity checks passed.
- Docker Desktop is running; Docker Engine 29.8.2. The dedicated PostgreSQL 16.15 container `ai-employee-support-test-postgres` is healthy on localhost:15433, using isolated database `support_test`. Its named volume was preserved.
- Backed up `support_test` before migration (custom-format dump, 456,448 bytes). Applied Alembic migrations w24–w27; database is at `w27_product_inventory_nullable`.
- PostgreSQL-backed verified-email/customer-scoped-order acceptance: 1 passed; PostgreSQL handoff persistence/tenant-isolation tests: 2 passed. Combined focused support/email suite including the DB test: 92 passed in 1.89s. A further handoff/notification/dispatcher/worker regression group passed 25 tests in 2.28s. Expanded customer-support matrix across 18 files: **136 passed in 69.24s** (rerun with both validated async/sync test DB URLs).
- Actual application email worker delivered two synthetic messages to a local Mailpit SMTP sink (localhost:1025): a customer email-verification message and a configured staff handoff notification (`Customer requested human support` to `ops@example.test`). Mailpit confirmed both receipts; PostgreSQL confirmed both outbox rows reached `dispatched` with no error. This proves local non-production SMTP transport only—not real provider delivery, inbox placement, SPF/DKIM/DMARC, actual staff response, or an SLA.
- Issue #1258 remains OPEN. Remaining gates: real-provider SMTP validation, actual staff owner/response and an approved measurable SLA (#1288), broader tenant/privacy + multi-turn order/ETA/handoff acceptance, and real customer validation. Notification/assignment/SLA semantics are documented in `docs/architecture/CUSTOMER_HANDOFF_NOTIFICATION.md`.
- Original Windows checkout remains dirty and 132 commits behind; preserve it. All latest acceptance work ran in a separate clean worktree based on this `main`; no reset/clean/fast-forward was performed on the original checkout.
- PR #1257 remains Draft/on hold pending authenticated real-runtime desktop/mobile evidence and explicit human visual approval. Latest production-certified release remains `v1.4.17`; no production deployment or release promotion is claimed.

---

## Historical checkpoint — 2026-10-31 (PR #1324 merged; superseded by the current checkpoint above)

- At this checkpoint, `main` was `cacfd67c94bda7cf916ee7f3cac2a07c293a8074`; PR #1324 merged there after all 12/12 exact-head checks passed. PR #1325 subsequently merged the documentation checkpoint; current `main` is `b1c956ab4f7ee2500cd07b7acb7cc4a2bbddef3d`.
- PR #1324 adds regression tests for expired/exhausted email-verification challenges, invalid-code attempt accounting, challenge invalidation after email changes, and duplicate active Shopify customer emails. It is test-only; no application behavior changed. The focused local support/email suite reported 91 passed; Ruff, compileall and diff check passed.
- Issue #1258 remains OPEN. PostgreSQL-backed identity/order acceptance and local Mailpit SMTP sink delivery have since passed; remaining work is real-provider SMTP validation, named staff owner/SLA, broader tenant/privacy and multi-turn order/ETA/handoff coverage, and real customer validation.
- Only open PR: #1257, intentionally Draft/on hold after visual review rejected its synthetic close-up captures. Do not merge or resume World visual work until higher-priority gates are met and authenticated real-runtime desktop/mobile evidence receives explicit human approval.
- Local Windows checkout currently has uncommitted changes and is 132 commits behind `origin/main`; preserve those changes and do not reset or fast-forward that worktree blindly.
- Latest production-certified release remains `v1.4.17` at `b403c0dcdea579e017738a6fdea138c2b1a2999c`. No live Shopify sync, production deployment, or release promotion is claimed.

---

## Verified checkpoint — 2026-10-31 (PR #1322 merged)

- Current main: 9afec9b16d4e932347ea3d018124ec902e449758. PR #1320 passed all 17 exact-head checks; PR #1322 passed all 35 exact-head checks before squash merge.
- Shopify product freshness is independent via last_product_sync_at. Missing/null Shopify inventoryQuantity remains SQL/API NULL; provider-reported zero remains zero. Manual product creation retains zero default; manual updates remain explicit.
- Migration w27_product_inventory_nullable makes inventory nullable. Historical stored zeroes are not mass-converted because their original provider state cannot be inferred; future successful provider syncs refresh values.
- One open PR remains: #1257 is Draft/on hold pending authenticated real-runtime screenshots and human visual approval.
- Issue #1258 remains open for broader support acceptance: verified customer identity, customer-scoped order access, trusted order/provider freshness, staff notification with named owner/SLA, privacy tests, and real customer validation. PR #1322 closes only the unknown-inventory subtask.
- Other blockers: #1288 (SMTP delivery/owner/SLA), #1305 (retention/audit/purge approval), #1061 (customer discovery), #1044 (deferred), and #19/#210/#259/#269 (external gates).
- Local validation: 60 focused tests plus 6 additional tests passed; Ruff, compileall, diff check, and Alembic single-head inspection passed. Offline SQL generation is blocked by a pre-existing migration requiring a live bind. Full PR CI, including frontend checks, passed on the exact PR head.
- Latest production-certified release remains v1.4.17 at b403c0dcdea579e017738a6fdea138c2b1a2999c. No live Shopify sync, production deployment, or release promotion is claimed.

---

## Latest validation update — 2026-10-31

PR #1319's validation state on HEAD `a8a0cfe519146cbcb6d8221d3f1f0442e64d62c8`:
- All 27 pull-request workflow runs returned `completed/success`, including the main CI workflow, Architecture Guard, Phase 14.14 Security/Privacy (with `pip-audit` passing after the `pypdf==6.21.4` update), CodeQL, and the full backend/frontend CI pipeline.
- The CI workflow completed successfully; this includes the backend test job and frontend browser-regression job.
- PR #1318's Documentation Truth Consistency and CodeQL workflows both completed successfully on HEAD `2aa7401de48b85b23b76ba6baf564d63a793f852`.
- Both PRs remain open and unmerged at this checkpoint. No review submissions or unresolved review threads were returned by GitHub. Recheck current base/head and required checks immediately before any merge.

## Follow-up implementation checkpoint — 2026-10-31

The pagination truncation issue now has a bounded implementation PR: [#1319](https://github.com/ijoolaie/AI-Employee/pull/1319).

- `backend/app/services/shopify_service.py`: `_paginate()` now raises `ValidationAppError` if `hasNextPage` remains true on the configured final page; it also rejects missing or non-advancing cursors.
- `backend/tests/services/test_shopify_pagination.py`: regression coverage added for completion exactly at the page limit, continuation beyond the limit, missing/repeated cursors, and preservation of existing product/order sync metadata when pagination fails.
- PR #1319's full pull-request workflow set has now completed successfully on HEAD `a8a0cfe519146cbcb6d8221d3f1f0442e64d62c8`; the pagination implementation has regression coverage for page-limit overflow, missing/repeated cursors, and preservation of sync metadata on failure.
- No live Shopify API request or production sync was performed. The product freshness watermark and explicit unknown-inventory representation remain unimplemented and are the next scoped engineering increments.

The current open PR inventory is **3**: #1257 (World visual hold), #1318 (this documentation update), and #1319 (pagination fix awaiting validation). The nine open issue dispositions recorded above remain unchanged.

---

## Verified source-audit checkpoint — 2026-10-31

Repository: `ijoolaie/AI-Employee`; default branch `main`.
Verified current main HEAD at inspection: [`8053dbabfe6a0b961336b37ec890c42b2472174f`](https://github.com/ijoolaie/AI-Employee/commit/8053dbabfe6a0b961336b37ec890c42b2472174f). This is the documentation-only merge for PR #1317; PR #1315's application merge remains `90da90d14c54bafd72983eed87b7f10d91bd042b`.

### Live GitHub triage

- Pre-work open PR inventory: **1** — #1257, intentionally Draft/on hold after explicit rejection of synthetic desktop/mobile visual evidence. This checkpoint adds documentation PR #1318; the current open PR inventory is therefore **2** (#1257 on hold and #1318 awaiting required review/checks). Do not merge #1257 or resume World visual work until higher-priority gates are met and authenticated real-runtime evidence receives human approval. Do not merge #1318 until its required checks pass.
- Open issue inventory: **9** — #1258, #1044, #1061, #1288, #1305, #19, #210, #259 and #269. Each was reviewed against its current body and available comments. Existing dispositions remain: #1258 active engineering/customer-support acceptance; #1044 deferred; #1061 blocked on real customer discovery; #1288 blocked on configured non-production SMTP, named response owner and measurable SLA; #1305 blocked on approved retention/audit/schedule; #19/#210/#259/#269 are intentional external production/RBAC/release/customer-acceptance gates. None should be closed merely to reduce the open count.
- PR #1317 is closed and its commit is present at current `main`; it corrected the master handoff to distinguish PR #1315's application merge SHA from the later documentation HEAD.

### New source-backed Shopify correctness findings — Issue #1258

Inspected current-main source in `backend/app/services/shopify_service.py`, `backend/app/models/product.py`, `backend/app/schemas/product.py`, `backend/app/services/customer_channel_service.py` and `backend/app/modules/employees/order/service.py`. Findings were recorded in [Issue #1258 comment](https://github.com/ijoolaie/AI-Employee/issues/1258#issuecomment-6539722784).

1. **Pagination can silently truncate.** `_paginate(..., max_pages=50)` returns accumulated rows even when the final page still reports `hasNextPage=true`. A caller can then treat an incomplete dataset as a successful sync. In particular, `sync_orders()` may write `last_order_sync_at` after this partial result, weakening the freshness guarantee introduced by PR #1315.
2. **Product freshness is not recorded.** `sync_products()` writes `last_product_sync_count` but no successful product-sync timestamp/watermark. Order freshness does not establish inventory freshness.
3. **Unknown inventory is collapsed into zero.** Shopify mapping uses `int(variant.get("inventoryQuantity") or 0)`; missing/null quantity becomes indistinguishable from a real zero. The Product model and response schema currently require a non-null integer, so an explicit unknown state is not represented.

### Ordered next engineering increment

1. Harden `_paginate`: if the page limit is reached while `hasNextPage` remains true, raise a clear failure rather than return partial data. Add exact-limit and over-limit tests. Assert failed/partial pagination does not mark the integration freshly synced or advance any watermark.
2. Add a product-sync freshness watermark only after complete pagination and successful persistence; do not use `Product.updated_at` as provider freshness.
3. Define and test an explicit unknown/unavailable inventory representation, distinct from a verified zero, before exposing customer-facing stock claims. Preserve manually maintained inventory semantics.
4. Keep public stock/order answers fail-closed until per-resource freshness policy and verified customer-scoped read contracts are present.

### Evidence and boundaries

This checkpoint is source inspection plus GitHub triage and an issue comment. **No tests were run, no application code was changed, and no Shopify live request, customer validation, SMTP delivery, deployment or release certification is claimed.** The existing identity verification, customer-scoped order endpoint and tenant boundaries from PR #1315 must remain intact.

Latest production-certified release remains `v1.4.17` at `b403c0dcdea579e017738a6fdea138c2b1a2999c`; current mainline is not covered by that certification.

---

## Verified checkpoint — 2026-10-30 (PRs #1310 and #1311 merged)

Application baseline: `main` at `3d3f7f72c4c5e56a4d7e3f1c73cd282c41aea10f` after the two merges below. This documentation checkpoint does not change application behavior.

- PR [#1310](https://github.com/ijoolaie/AI-Employee/pull/1310) merged as `f262a1df58ba4d8c24fccc7e4573ee04c3efe4fb`. All 15/15 exact-head checks passed before merge; all 11/11 post-merge checks on the merge SHA have now completed successfully. Missing-slot preflight skips RAG retrieval, memory retrieval/embedding and automatic memory extraction; the regression test instruments the actual provider/embedding boundaries.
- PR [#1311](https://github.com/ijoolaie/AI-Employee/pull/1311) merged as `3d3f7f72c4c5e56a4d7e3f1c73cd282c41aea10f`. It was synchronized with the #1310 merge, all 4/4 exact-head checks passed, and all 5/5 post-merge checks have now completed successfully.
- Open PR inventory: only [#1257](https://github.com/ijoolaie/AI-Employee/pull/1257), intentionally Draft/on hold for human visual acceptance. Do not merge based on CI or synthetic screenshots.
- [Issue #1258](https://github.com/ijoolaie/AI-Employee/issues/1258) remains the active engineering/product acceptance tracker. Implemented slot provenance and conservative preflight are partial increments, not proof of trusted order/payment/stock/policy outcomes, durable staff delivery, browser-to-real-API acceptance, complete tenant/privacy acceptance, or live customer acceptance.
- [Issue #1288](https://github.com/ijoolaie/AI-Employee/issues/1288) remains blocked on authorized non-production SMTP delivery evidence, a named human owner and an agreed measurable SLA. Mocked SMTP/outbox tests do not prove delivery.
- [Issue #1305](https://github.com/ijoolaie/AI-Employee/issues/1305) remains blocked on explicit owner approval of retention duration, audit requirements and purge schedule. Logical expiry is not physical erasure; do not enable purge before approval.
- [Issue #1061](https://github.com/ijoolaie/AI-Employee/issues/1061) remains blocked on real prospective-customer discovery (target: five decision-maker conversations and two concrete sample/trial commitments). No customer demand or revenue is claimed.
- [Issue #1044](https://github.com/ijoolaie/AI-Employee/issues/1044) and Draft PR #1257 remain deferred pending actual-runtime desktop/mobile evidence and explicit human visual approval. [Issue #1250](https://github.com/ijoolaie/AI-Employee/issues/1250) remains upstream advisory watch; no guessed dependency override or suppression.
- External gates #19, #210, #259 and #269 remain open for target-production RBAC, exact-SHA release promotion, production operations/security/DR and customer acceptance evidence. No repository CI result closes these gates.
- Latest production-certified release remains `v1.4.17` at `b403c0dcdea579e017738a6fdea138c2b1a2999c`. The newer mainline commits are not covered by that certification. No deployment or new release certification is claimed.

The older dated checkpoints below are retained as historical records; this verified checkpoint supersedes their pending/running descriptions of PRs #1310 and #1311.

---

## Provider-boundary follow-up — 2026-10-30

- PR #1309 is closed as superseded; its backend failure exposed a test that patched the memory-extraction facade wrapper instead of the underlying provider boundary.
- Replacement PR [#1310](https://github.com/ijoolaie/AI-Employee/pull/1310) is based on current main and instruments the real memory AI gateway and embedding function, while asserting RAG/memory retrieval is skipped during missing-slot preflight. Exact-head CI is running; do not merge until all required checks pass.
- Documentation PR [#1311](https://github.com/ijoolaie/AI-Employee/pull/1311) records this correction across the current status, priorities, customer handoff and roadmap; this update also adds the master handoff checkpoint.
- Issue #1258 remains open for trusted-evidence and policy outcomes, durable handoff/outbound approval, browser-to-real-API, full tenant/privacy acceptance and real customer validation. No production deployment or new release certification is claimed.

---

## Current priority update — Run-path customer-support preflight merged (2026-10-30)

1. **Continue Issue #1258 acceptance** after PRs #1303 and #1307: verify trusted policy/evidence outcomes for ETA, variants, bulk discount, returns/payment, damaged orders; durable handoff and outbound approval; browser-to-real-API; and complete tenant/privacy acceptance. Do not equate green CI with live customer acceptance.
2. PR #1307 merged as `31e869542d12aa141745667b8d44b9c1d9650c93` from exact tested head `f202aa0208f112ed7b8c773f2530fd276a64ae2d`; all 15 exact-head checks passed. All **11/11 post-merge check-runs** on `31e869542d12aa141745667b8d44b9c1d9650c93` completed successfully; zero failures or pending checks. This does not certify production.
3. **Keep Issue #1305 gated** until the owner approves retention duration, audit requirements and purge schedule. Logical expiry is not physical erasure.
4. **Continue Issue #1288** only with real non-production SMTP delivery evidence, a named human owner and measurable response SLA.
5. **Continue Issue #1061** customer discovery with five decision-maker conversations and at least two concrete sample/trial commitments before broadening integrations.
6. Keep World visual acceptance #1044 deferred; PR #1257 remains Draft/on hold pending explicit human visual approval.
7. Certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`; no deployment or release was performed.

---

## Current priority update — structured customer slots merged (2026-10-30)

1. **Finish Issue #1258 acceptance** after PR #1303: exercise the remaining Run-path scenarios (ETA, variants, bulk discount, returns/payment), durable handoff and outbound approval, browser-to-real-API, and privacy/tenant isolation. Do not equate the 23 passing exact-head checks with live customer acceptance.
2. **Keep Issue #1305 gated** until the owner approves retention duration, audit requirements and purge schedule. Logical expiry is implemented; physical erasure is not. Do not deploy a purge job before approval and bounded PostgreSQL isolation/idempotency/cutoff tests.
3. **Continue Issue #1288 operational acceptance** only with real non-production SMTP delivery evidence, a named human owner/acknowledgement process and measurable response SLA. Mocked SMTP tests do not establish delivery.
4. **Continue Issue #1061 customer discovery** with five decision-maker conversations and at least two concrete sample/trial commitments before broadening integrations.
5. **Keep World visual acceptance #1044 deferred**; PR #1257 remains Draft/on hold pending explicit human visual approval and higher-priority reliability/customer evidence.
6. Main merge SHA is `1cb51001d3a8922b1e48c9d87b376a1cb4aa7831`. All **17/17 post-merge workflows completed successfully**; no failures or pending checks remain. This does not certify production or a new release.
7. Certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`; no deployment or release was performed.

---

## Current priority update — human handoff merged; MVP evidence next (2026-10-25)

1. PR [#1264](https://github.com/ijoolaie/AI-Employee/pull/1264) is squash-merged as `ef30af24c47d3ddea20bf420be1ada044d2adaf8` after all 16 exact-head checks completed successfully, including backend PostgreSQL-backed handoff coverage, DAST, recovery, and semantic real-stack E2E.
2. The bounded public-chat handoff recognizes explicit current-message requests, persists `status=human` / `handoff_requested=true`, acknowledges the customer, leaves the conversation unassigned, and returns without creating an AI Run. This does **not** establish staff notification, assignment, an SLA, live channel behavior, or production readiness.
3. Next priority: continue [Issue #1061](https://github.com/ijoolaie/AI-Employee/issues/1061) and validate one narrow customer problem with real prospective customers. Engineering tests and synthetic journeys are not customer evidence; target five decision-maker conversations and at least two concrete sample/trial commitments before broadening integrations.
4. Keep [World visual acceptance #1044](https://github.com/ijoolaie/AI-Employee/issues/1044) open and deferred to the final phase. PR #1257's synthetic screenshots were visually rejected; do not merge it or start another visual redesign PR until higher-priority reliability/core workflow/customer-evidence blockers are addressed.
5. PR #1263 remains merged as `fcaf23680ca7d4bd7ccd06a4e1b05b942def6948`; it does not certify live WhatsApp delivery. Do not deploy or change the certified release as part of this checkpoint.

---

## Current priority — after World mobile merge (2026-10-22)

1. **World visual acceptance:** [Issue #1044](https://github.com/ijoolaie/AI-Employee/issues/1044) remains the next World-specific gate after PRs #1252 and #1255. The GLB provenance record, fixed-footprint collision implementation/tests, and fresh desktop 1440×900/mobile 390×844 screenshots have been inspected; the undefined-map console warning is fixed in #1255. Remaining: close-up character review, obstacle-aware movement scope decision, accessibility/authorization review, and explicit user approval. Do not open another PR without a confirmed defect.
2. **MVP/customer evidence:** continue [Issue #1061](https://github.com/ijoolaie/AI-Employee/issues/1061). Local synthetic Report Employee and support journeys are engineering evidence only; the next unblocker is access to real prospective customers, five decision-maker conversations, and at least two concrete sample/trial commitments. Do not add broad integrations before this.
3. **Open issue dispositions:** #1250 is upstream/advisory-watch only (no guessed dependency override); #269, #259, #210 and #19 are intentional operator-controlled external validation/release/RBAC gates. Keep open until their stated evidence exists.
4. **Repository status:** latest application change is PR #1255 at `71dca017e078e0eaaf701e37e4da29d367dd1932`; documentation-only reconciliations #1253 and #1254 are merged. Live inventory after #1255 returned zero open PRs and seven open issues.
5. **Release boundary:** the latest published certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`. Engineering `main` and green CI do not certify production, customer acceptance, live-provider behavior or revenue.

---

## Current priority — post-merge acceptance and MVP (2026-10-21)

1. **Current main:** `b7b6bb3856f291d6110578e9e7b666e883caf7bc`. PR [#1243](https://github.com/ijoolaie/AI-Employee/pull/1243) is merged; all seven post-merge workflow runs passed on this exact SHA.
2. **Customer support acceptance:** [Issue #1043](https://github.com/ijoolaie/AI-Employee/issues/1043) remains open. Three focused browser tests passed, but they used current-main test source against the existing older local UI stack and mocked API calls. The CI backend suite separately passed its isolated PostgreSQL persistence/isolation tests. Still required: fresh current-main local UI acceptance and a browser-to-real-API journey covering create, reload, reply/thread persistence, and authorized attachment upload/download.
3. **Local Run artifact acceptance:** after syncing the local checkout to current `main`, run a fresh workforce Run and verify the persisted artifact appears in Run detail and downloads correctly. Do not treat CI as local UI acceptance.
4. **Main-branch merge protection:** [Issue #975](https://github.com/ijoolaie/AI-Employee/issues/975) remains an owner/admin action. Configure required stable PR checks in repository Settings and verify the rule with a test PR; do not claim protection until verified.
5. **MVP focus:** follow [Issue #1061](https://github.com/ijoolaie/AI-Employee/issues/1061): finish the current-state audit, reproduce one end-to-end customer workflow, and validate one narrow customer problem before adding roles or broad integrations. Preserve local-first operation.
6. **Release boundary:** latest published certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`. Engineering `main` and green CI do not certify production, live-provider behavior, customer acceptance, or revenue.

---

## Current priority — post-merge synchronization (2026-10-20)

1. PR #1223 (Next.js 16.4.2) and documentation PR #1221 (local test tenant/license runbook plus status/README corrections) are merged.
2. Dependency PRs #1222, #1224, #1225, #1226, #1227, #1229 and #1230 were merged after their reported workflows completed successfully on the exact reviewed heads. PR #1228 (react-dom 19.3.1) merged as `8ac0d407f6ffdcd95295f493e6ac96efd5edb947`; PR #1231 (eslint-config-next 16.4.2) merged as `bc91023a29690c291382d86f9802a006efd8970a`. Each had five reported workflow runs successful on its exact reviewed head before merge.
3. No dependency-update PRs remain open as of this checkpoint. Confirmed main package/lockfile alignment: Next.js 16.4.2, React 19.3.1, React DOM 19.3.1, and eslint-config-next 16.4.2.
4. PR [#1236](https://github.com/ijoolaie/AI-Employee/pull/1236) is merged as `4956dafc50febd380ee3bcbf70e474aa7dcd5c00` from exact tested head `96981a3fd2138310faed2b89fff369bb3ed123fd`. It adds a tenant-safe Run artifact list/download API, private digest-based audit references, Run-detail metadata/download UI, and focused backend/frontend contract coverage. [Issue #1234](https://github.com/ijoolaie/AI-Employee/issues/1234) is closed. Historical artifacts whose audit records predate this linkage are intentionally omitted; perform a fresh local Run and UI download acceptance before claiming local UI acceptance.
5. Keep the release boundary explicit: certified release remains v1.4.17 at b403c0dcdea579e017738a6fdea138c2b1a2999c. Current main and CI/local acceptance do not establish production deployment, live-provider behavior, or customer acceptance.

---
## Workforce approval boundary trace — PR #1189 merged (2026-10-16)

- PR [#1189](https://github.com/ijoolaie/AI-Employee/pull/1189) was squash-merged as `33bb42dbdeae7f4481b33302e9400f319b1735e5` after all 11 reported check runs completed successfully on exact head `5a8b7286f1695b8689ba3ef35441413629ec0789`. The new parameterized regression test keeps seven unimplemented Software Developer privileged operations approval-required but unbound; no runtime capability was added.
- Source trace checked the role contract, Tool Registry, RunService approval pause/resume, persisted approval decision/outbox, runtime workforce governance and generic tool governance. On the resume path, RunService validates the persisted approval against tenant, Run, tool, tool-call ID, approved status and exact arguments before registry execution; generic tool governance then consumes the approval as part of the gated execution path. The approval decision is persisted with a transactional outbox resume signal.
- Existing focused tests cover a correctly bound persisted approval, argument mismatch denial, approval replay prevention in generic tool governance, and tenant/Run/tool/tool-call/status query constraints. This was source/test inspection plus CI evidence, not a fresh local pytest run or live provider execution.
- No reproducible approval-flow mismatch was established in this bounded trace. Next measurable step: build the operation-level evidence matrix for role → registry/permission → semantic handler → governance/approval → provider support → persisted result/audit → positive/negative tests → exact-head CI, distinguishing local/CI evidence from external validation.
- Progress unchanged: operational readiness 78%; full product-scope coverage 46%; A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable progress 77%; certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

---

## Workspace edit/readback and provider fail-closed checkpoint — PR #1187 merged (2026-10-16)

- PR [#1187](https://github.com/ijoolaie/AI-Employee/pull/1187) was squash-merged as `fd3da218b161426afcd775c89cd9831fce3b5aec` from exact tested head `d0876a31f3465fb50df804813698f1720622c36d`.
- The W2 real-stack verifier now confirms that edits persist on readback, the updated timestamp is present, and a different tenant cannot edit the artifact. Exact-head CI, backend/frontend checks, CodeQL, Architecture Guard, W2 and W21 real-stack jobs reported success.
- Provider-boundary audit found existing fail-closed coverage for the default unconfigured provider, unknown provider names, runtime context attempting to select a provider, and unconfigured `workspace_test`, `workspace_lint`, `workspace_build`, `git_branch`, `git_pr_proposal`, `ci_status`, and `health_check`. The GitHub provider tests also cover missing tenant mapping, unsafe inputs, transport/payload errors, unsupported operations, and ambiguous branch-create outcomes.
- No additional reproducible provider-boundary defect was established by this source/test inspection. This is not a fresh local pytest run and does not establish live provider writes.
- Next bounded step: inspect role-level routing and tool/semantic-operation mapping for a demonstrated mismatch between advertised capability and executable behavior. Only add a focused test/fix if a concrete gap is found; keep external GitHub writes, production deployment and local-machine-only test claims out of scope.
- Progress unchanged: operational readiness 78%; full product-scope coverage 46%; A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable progress 77%; certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

---

## Workspace artifact lifecycle checkpoint — PR #1185 merged (2026-10-16)

- PR [#1185](https://github.com/ijoolaie/AI-Employee/pull/1185) was squash-merged as `e78e885fd542f9af6fed108e0312fa80d67e0cd0` from exact tested head `87111c4944ee8a74b8f9ca6264ba666f195e3aaa`.
- The W2 real-stack semantic verifier now asserts cross-tenant deletion denial, owner deletion success, absence from the owner's listing after deletion, read-after-delete failure, and cleanup of generated change-set fixtures.
- Exact-head automated workflows reported success for CI, CodeQL, Architecture Guard, Workforce W2 Engineering E2E, and W21 AI Business Network E2E. Production infrastructure, ephemeral DAST and HA recovery workflows also reported success, but they remain excluded from the user-requested progress denominator.
- Evidence boundary: this is automated real-stack test evidence from CI; it is not a claim that the user's local checkout was rerun after merge, nor does it establish live provider writes or production readiness.
- Next bounded local-first step: inspect the Software Developer workspace lifecycle and provider-dependent operation tests for any remaining unconfigured-provider path that does not fail closed. Add tests only for a demonstrated gap; do not repeat the deletion assertions or make live external writes.
- Progress unchanged: operational readiness 78%; full product-scope coverage 46%; A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable progress 77%; certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

---

## Source/test audit checkpoint — Software Developer governance path (2026-10-16)

- Reviewed the current source path across `backend/app/services/ai_workforce_roles.py`, `backend/app/ai/tool_registry.py`, `backend/app/services/workforce_runtime_governance.py`, `backend/app/services/workforce_semantic_domains.py`, `backend/app/services/workforce_engineering_providers.py`, `backend/app/services/run_service.py`, and the related provider/governance tests.
- Existing guardrails observed: role/capability-contract snapshot validation; tenant-scoped AgentInstance lookup; exact approval identity scoped by tenant + Run + tool + tool-call ID + approved status; approved arguments must exactly match; gated operation binding is rechecked during resume; GitHub branch provider validates exact returned ref and SHA and reconciles ambiguous writes with a single read-only lookup rather than blind retry.
- Existing test coverage includes wrong/missing role, stale contract, tenant-scoped Agent lookup, exact persisted approval, argument mismatch, approval-required metadata, malformed/unsafe GitHub inputs, transport errors, response identity mismatch, ambiguous-write reconciliation and fail-closed behavior.
- No new reproducible source defect was established by this bounded read-only audit, so no speculative code change was made. This was source/test inspection, not a fresh local pytest execution or a live GitHub operation.
- Hard capability boundary remains: configured CI-status read and branch creation only. Git commit, PR creation, deployment and rollback are not implemented by this adapter. External/live GitHub write validation remains out of local-first scope unless separately authorized.
- Next local-first step: exercise the non-external Software Developer workspace artifact lifecycle (create → list/read → edit → delete) and verify tenant isolation, then test provider-dependent operations fail closed when unconfigured. Use the existing local stack; no production or external provider tests.
- Progress unchanged: operational readiness 78%; full product-scope coverage 46%; A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable progress 77%; certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

---

## Local validation checkpoint — Report Employee real-tool run (2026-10-16)

- The user completed one real local Report Employee Run after setting both API and Worker to `AI_DEFAULT_PROVIDER=lm_studio`, with model `google/gemma-4-e4b` and LM Studio endpoint `http://host.docker.internal:1234/v1`.
- Run: `30979101-70fb-4944-b978-55ee03dc550b`; status `success`; Trace contains 7 events and a successful `tool.call` for `analyze_dataset` with `error=null`, latency 675 ms, 3 rows, 3 columns, 3 products, total revenue 2800, total units sold 23, `forecast_available=false`, and `artifact_count=5`.
- Model provider evidence: `lm_studio` / `google/gemma-4-e4b`; two provider calls and a completed Run were recorded.
- Report totals matched the test fixture: Book A $1200, Book B $1000, Book C $600; 23 units and $2800 total revenue. User confirmed all generated files downloaded and opened successfully: PDF, Excel and three charts.
- Trace stores only allowlisted result metrics; raw tool arguments/results remain intentionally absent from audit metadata.
- This closes the local acceptance criteria for the Report Employee → CSV analysis → report artifact path. It does not prove every employee role, customer acceptance, external provider operations, production deployment, or a new certified release.
- Progress rubric remains unchanged: operational readiness 78%; product-scope coverage 46%; A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable progress 77%. The successful local path is evidence for one bounded capability, not a basis for inflating coarse phase scores.
- Next: resume the bounded Software Developer source/test audit through role contract → Tool Registry/permissions → semantic handler/approval → provider → persisted result/audit. Keep the GitHub adapter boundary explicit (CI-status reads and branch creation only); any live branch-write trial requires verified tenant/repository/token configuration, a disposable branch, an explicit authorization and cleanup plan. Do not execute a live external write as part of this documentation checkpoint.

## Priority update — 2026-10-15

1. **P0 — Load the merged lock fix into the local runtime.** The host checkout is on merge commit `8c1067a0`, but the Docker containers were created before the pull. Rebuild/recreate API and Worker with the same three Compose files; avoid touching unrelated services unless dependency/Compose behavior requires it.
2. **P0 — Validate one real CSV analysis.** Use the existing `report-analyst-test.csv` and `analyze_dataset` tool. Expected totals: 23 units, revenue 2800; per product revenue 1200 / 1000 / 600. Inspect terminal Run state, output/artifact, Worker logs and PostgreSQL locks. Do not count deterministic placeholder output.
3. **P1 — If the run still stalls, collect one correlated evidence bundle**: Run ID, Worker task logs across the failure window, PostgreSQL `pg_stat_activity` and `pg_blocking_pids(pid)` while the wait is active, and the exact API/Worker image/source SHA. Avoid speculative fixes or repeated five-minute runs.
4. **P2 — Resume the separate software-developer provider audit** only after the local runtime issue is closed; keep capability boundaries explicit (the GitHub adapter supports CI-status reads and branch creation, not commit creation, PR creation, deployment, or rollback).
5. Keep external-server/production tests out of the progress denominator. Do not increase progress based only on a merged PR or CI.

Current progress checkpoint: operational 78%; full product-scope 46%; A0/A1/A2/A3/A4 = 100/30/100/0/0. Certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

---

## Current priority update — after PR #1168 (2026-10-15)

1. Next validate the supported `git_branch` operation only in a disposable test repository/branch, with explicit authorization, verified tenant-to-repository/token configuration, and a cleanup plan.
2. Preserve the provider boundary: CI-status reads and branch creation only; Git commit, PR creation, deploy, and rollback remain unsupported by this adapter.
3. Treat CI and mocked regression tests as source/test evidence, not proof of live external writes or production readiness. Never blindly retry an ambiguous POST.
4. Keep progress scores unchanged until broader A1 role/operation evidence meets its threshold; A3/A4 remain externally gated.

PR #1168 merged as `9f64f8f78b9e828911629bce4ea2230c7015042f` from exact tested head `79c28b1e5926ea2379846ddc6d3a413cd898cf4f`; all 17/17 check-runs passed. The provider now validates exact response ref identity as well as SHA; regression coverage proves a mismatched ref is not accepted as success. No live GitHub write or production configuration is established.

---

## Current priority update — after PR #1160 (2026-10-14)

1. Continue the Software Developer path audit only where source/tests show a concrete gap across approval → Tool Registry → semantic handler → provider → persisted result/audit; avoid repeating completed audits.
2. Before any supervised live trial, verify tenant/repository/token configuration and confirm operational safeguards. Mocked tests and CI do not prove live GitHub writes.
3. Keep provider boundaries explicit: CI-status reads and branch creation only; Git commit, PR creation, deploy, and rollback remain unsupported by this adapter.
4. Keep progress scores unchanged until broader A1 role/operation evidence meets its threshold; A3/A4 remain externally gated.

PR #1160 squash-merged as `5e451a5c3891edaa59b6616e3ba1a4c5cd9a97cd` from exact head `0ee845eb4499234db653e96e51264e07cca254fe`; all 17/17 check-runs passed. Ambiguous create outcomes now receive one read-only ref lookup, never a blind POST retry. Exact requested ref + requested SHA => `reconciled`; different SHA => `conflict`; otherwise remains `outcome_unknown`. Tests are mocked and do not prove production execution.

---

## Current priority update — after PR #1158 (2026-10-14)


1. Implement and test safe read-after-write reconciliation for GitHub branch creation returning `outcome_unknown`; never retry blindly when a write may already have succeeded.
2. Verify that reconciliation is tenant/repository/branch scoped and that it distinguishes the requested branch/SHA from an unrelated pre-existing branch before deciding whether a retry is safe.
3. Continue the Software Developer path audit through approval, Tool Registry, semantic handler, provider, persisted Run result, and audit evidence.
4. Preserve capability boundaries: current engineering provider supports CI-status reads and branch creation only; Git commit, PR creation, deploy, and rollback remain unsupported. Live operator configuration and production execution are not verified.
5. Keep progress rubric unchanged until broader role-operation evidence meets the existing threshold: A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable 77%; full scope 46%.

---

## Current priority update — 2026-10-14 (after PR #1155)

1. After the merged #1155 change, audit whether callers treat `outcome_unknown` as a stop-and-reconcile state rather than retrying a branch-create write blindly.
2. Continue tracing the Software Developer role-operation path across approval, Tool Registry, semantic handler, provider, persisted result and audit evidence.
3. Keep the provider boundary explicit: CI-status reads and branch creation only; Git commit, PR creation, deploy and rollback are not implemented by this adapter.
4. Keep progress scores unchanged until the broader A1 role/operation evidence threshold is met; A3/A4 remain externally gated.

PR #1155 exact head `eca8e2fa5bdbfcb8279f1f415d02ed64cc947aaf` passed 17/17 check-runs and 14/14 workflow runs before squash merge `6947679d0fe89e8c81584f19ba2560480eb336b0`. The tests are mocked; no live GitHub write or production configuration is proven.

---

## Current priority update — 2026-10-14 (after PR #1153)

1. Continue the Software Developer provider audit with exact source/tests and close only a demonstrated correctness or safety gap.
2. Keep the real-operation boundary explicit: provider support currently covers GitHub CI-status reads and branch creation only; commit/PR/deploy/rollback execution is not implemented by this adapter.
3. Verify operator configuration and supervised live behavior separately before claiming an external GitHub write path is operational. Do not substitute mocked tests or CI for this evidence.
4. Preserve progress scores until the broader A1 role/operation evidence threshold is met; A3/A4 remain externally gated.

Completed immediately before this checkpoint: PR #1152 corrected the Git reference lookup route; PR #1153 added per-component branch-ref validation. PR #1153 passed all 17 checks on its exact head before squash merge.

---

## Progress checkpoint — PR #1150 workspace-key collision fix merged (2026-10-14)

- PR [#1150](https://github.com/ijoolaie/AI-Employee/pull/1150) was squash-merged into `main` as [`5bd31f8823d83e1cbb00515ed80ada2b4d4c2ca7`](https://github.com/ijoolaie/AI-Employee/commit/5bd31f8823d83e1cbb00515ed80ada2b4d4c2ca7) from exact tested head [`7335e2d90bfd0057560343794c168a59b6fd2e81`](https://github.com/ijoolaie/AI-Employee/commit/7335e2d90bfd0057560343794c168a59b6fd2e81).
- Exact-head evidence: 27/27 commit check-runs concluded success. [Workforce Semantic Real-Stack E2E run 38583617654](https://github.com/ijoolaie/AI-Employee/actions/runs/38583617654) passed, including deterministic real-stack startup, migration graph verification, deterministic market provider, the semantic workforce matrix, diagnostics collection and shutdown.
- The fix replaces lossy slash-to-underscore workspace key mapping with a SHA-256-derived key based on the normalized logical path. Regression coverage asserts distinct keys and independent readback for paths such as `src/app.py` and `src_app.py`; the E2E lookup was corrected to validate persisted workspace payloads by logical path and content rather than assuming the old key format.
- Evidence boundary: this establishes the merged source fix and automated CI/real-stack test evidence only. It does not establish live GitHub write execution, external provider execution, deployment, production readiness, customer acceptance, or a new release certification.
- Progress rubric unchanged: A0/A1/A2/A3/A4 = 100/30/100/0/0; agent-actionable progress 77%; full-scope context 46%. One additional correctness defect is fixed, but the broad A1 role/operation evidence threshold is not met, so do not raise the rubric scores.
- Follow-up: continue the source/test-backed role-operation audit through role contract → Tool Registry/permission → semantic handler → approval/governance → provider → persisted result/audit and positive/negative tests. In particular, do not equate `git_commit_proposal` role binding with actual Git commit execution: provider support remains `not_configured`.
- PR metadata reconciliation: the stale “CI is pending— wording in PR #1150 was corrected after exact-head checks passed.

---

## Progress checkpoint — Software Developer capability binding merged (2026-10-14)

PR [#1144](https://github.com/ijoolaie/AI-Employee/pull/1144) was squash-merged as [`3a95c0649c0f884f43d694c0a9dd76c060c3d70c`](https://github.com/ijoolaie/AI-Employee/commit/3a95c0649c0f884f43d694c0a9dd76c060c3d70c), from exact tested head [`f47b25a764c7b39696ae78b55e5991d630999894`](https://github.com/ijoolaie/AI-Employee/commit/f47b25a764c7b39696ae78b55e5991d630999894). All 28 check runs passed on that exact head.

The `ai_software_developer` role now explicitly binds its approval-gated `git_commit_proposal` capability to `workforce_git_commit_proposal`. A regression test checks the exact binding, `run.execute` permission, and human-approval gate. This closes a role-contract/Tool Registry binding gap; it does **not** implement Git commit execution. The provider does not yet execute this operation, so no actual Git write or live GitHub integration is claimed.

Progress rubric unchanged: A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable progress 77%; full-scope context 46%. Next: continue the bounded Software Developer path audit from registry dispatch through semantic handler, provider support, and persisted execution/result evidence; identify and test the next evidenced mismatch. No deployment or broad external engineering execution is claimed.

---

## Progress checkpoint — truncated CI-status response regression merged (2026-10-14)

PR [#1143](https://github.com/ijoolaie/AI-Employee/pull/1143) was squash-merged as [`6d17a52ea4c607e371f5acc197c7f82e9ef4bba9`](https://github.com/ijoolaie/AI-Employee/commit/6d17a52ea4c607e371f5acc197c7f82e9ef4bba9), from exact tested head [`045a37c6cfb8b36f8e6d09e8d81698bd20dd48a6`](https://github.com/ijoolaie/AI-Employee/commit/045a37c6cfb8b36f8e6d09e8d81698bd20dd48a6). All 13 check runs passed on that exact head.

Added a regression test proving the read-only GitHub CI-status provider handles a truncated response body (`http.client.IncompleteRead`) as `provider_error` with `executed=False`, rather than allowing an uncaught exception. This complements the prior provider stream-error hardening.

**Evidence boundary:** the test uses a mocked response; it does not prove live GitHub connectivity, production provider configuration, or external CI execution. For branch-creation writes, an unreadable response still leaves the external outcome unverified.

Progress rubric unchanged: A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable progress 77%; full-scope context 46%. Next: continue the source/test-backed Software Developer role audit across role contract → Tool Registry → semantic handler → provider → persisted result and failure tests. Do not claim deployment or broad external engineering execution without separate evidence.

---

## Progress checkpoint — incomplete HTTP response stream handling merged (2026-10-14)

PR [#1142](https://github.com/ijoolaie/AI-Employee/pull/1142) was squash-merged as [`b3da7b6273e6967d6f34797fb24a5c10a2f92783`](https://github.com/ijoolaie/AI-Employee/commit/b3da7b6273e6967d6f34797fb24a5c10a2f92783), from exact tested head [`605d482d063615a7befa057e2d2916f5e4865679`](https://github.com/ijoolaie/AI-Employee/commit/605d482d063615a7befa057e2d2916f5e4865679). All 17 check runs passed on that exact head.

The GitHub engineering provider now catches `http.client.HTTPException` response-stream failures in addition to transport resets and OS-level read errors. Regression tests cover `ConnectionResetError` and truncated-body `IncompleteRead` for both branch lookup and branch creation; covered failures fail closed as `provider_error` with `executed=False`.

**Evidence boundary:** if the branch-create response body cannot be read, GitHub may already have accepted the write; its external outcome remains unverified. These mocked regression tests and passing CI do not prove live GitHub provider configuration or production execution.

Progress rubric unchanged: A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable progress 77%; full-scope context 46%. Next: continue the source/test-backed Software Developer role audit across role contract → registry → semantic handler → provider → persisted result and failure tests. Do not claim deployment or broad external engineering execution without separate evidence. A3/A4 remain externally gated.

---

## Progress checkpoint — provider response stream errors fixed and merged (2026-10-14)

PR [#1141](https://github.com/ijoolaie/AI-Employee/pull/1141) was squash-merged as [`d1751bea33b6fd0c0eb024cc11984dba754dab78`](https://github.com/ijoolaie/AI-Employee/commit/d1751bea33b6fd0c0eb024cc11984dba754dab78), from exact tested head [`c142997b06a19446015f57b04e31cbf3e9b7c4b2`](https://github.com/ijoolaie/AI-Employee/commit/c142997b06a19446015f57b04e31cbf3e9b7c4b2). All 17 check runs passed on that exact head, including backend, provider-contract, frontend, semantic E2E, security/privacy, CodeQL, DAST, infrastructure, architecture, observability, recovery, rollback, tenant isolation/RBAC, and real-stack checks.

The change catches generic `OSError` failures while reading GitHub provider response bodies and adds regression tests for a connection reset during branch lookup and branch-create response reads. Failures return `provider_error` with `executed=False` in the covered code path. Important evidence boundary: if the create response stream fails, GitHub may already have accepted the write; external outcome remains unverified. This does not prove live GitHub connectivity or production provider configuration.

A0/A1/A2/A3/A4 remain 100/30/100/0/0; actionable progress remains 77%, full-scope context 46%. These are rubric indicators, not production or commercial readiness. Next: continue the source/test-backed A1 role/provider audit and select the next bounded gap from inspected code and tests. A3/A4 remain externally gated.

---

## Progress checkpoint — GitHub CI-status provider failure-path tests merged (2026-10-14)

PR [#1139](https://github.com/ijoolaie/AI-Employee/pull/1139) was squash-merged as [`bdf6efbc777af41d2fb8081ff93708bc0aed8c33`](https://github.com/ijoolaie/AI-Employee/commit/bdf6efbc777af41d2fb8081ff93708bc0aed8c33) from exact tested head [`e7c3f31842f0449451633b337ce60e0623c62080`](https://github.com/ijoolaie/AI-Employee/commit/e7c3f31842f0449451633b337ce60e0623c62080). All 13 check runs passed on that exact head, including frontend, backend, provider-contract, semantic E2E, security, infrastructure, architecture, and recovery checks.

Regression tests cover read-only GitHub CI-status provider timeout, HTTP 503, and syntactically invalid JSON; each must return `provider_error` and `executed=False`. Existing coverage includes missing tenant-to-repository mapping, transport errors, and malformed response shapes/fields. This is deterministic failure-path test evidence, not proof of live GitHub connectivity, production provider configuration, or external execution.

A0/A1/A2/A3/A4 remain 100/30/100/0/0; actionable progress remains 77%, full-scope context 46%. These rubric indicators are not production or commercial readiness. Next: continue the source/test-backed A1 role/provider audit and choose the next bounded gap from inspected code and tests. A3/A4 remain externally gated.

---

## Current priorities — website health merged; continue A1 capability audit (2026-10-14)

1. **Continue A1 capability reality audit.** Trace remaining role operations from contract → registry/handler → provider → persistence → tests, including failure paths, tenant isolation, authorization and approval boundaries. Keep A1 at 30% until the defined broader audit threshold is met.
2. **Use PR #1135 as bounded engineering evidence.** [PR #1135](https://github.com/ijoolaie/AI-Employee/pull/1135) merged as [`dce5371656fba372b0df06f3c25a010fdbb7e747`](https://github.com/ijoolaie/AI-Employee/commit/dce5371656fba372b0df06f3c25a010fdbb7e747) from exact tested head [`cd8414eea9dc483aaa0a9fb75dbf21a49f5e5c54`](https://github.com/ijoolaie/AI-Employee/commit/cd8414eea9dc483aaa0a9fb75dbf21a49f5e5c54); all 32 exact-head check runs passed. It adds a read-only configured website health check, not live production verification or website deployment.
3. **Preserve SEO evidence boundaries.** PR #1132 proves persistence of caller-supplied keyword-research context, not external search-engine execution or SEO outcomes.
4. **Keep external gates separate.** Live provider configuration, production deployment, measured operational SLO/DR, customer acceptance and revenue remain unverified.

Progress indicators unchanged: A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable 77%; full-scope 46%. These are engineering rubric indicators, not commercial readiness.

---

## Current priorities — PR #1129 merged; W16 fixture checks green (2026-10-14)

1. **Continue A1 capability reality audit** across remaining canonical workforce operations. Keep A1 at 30% until materially more operations have source/test-backed classifications.
2. **Use the repaired W16 test as bounded governance evidence.** PR [#1129](https://github.com/ijoolaie/AI-Employee/pull/1129) merged as [ece6b805f02a28b27cb30da34e31dcf2efb132f7](https://github.com/ijoolaie/AI-Employee/commit/ece6b805f02a28b27cb30da34e31dcf2efb132f7); the exact tested head passed W16, backend/frontend CI, W21, Architecture Guard, CodeQL, DAST, HA recovery and infrastructure validation. This is test-provider evidence, not proof of a live external provider.
3. **Preserve the qualification evidence boundary.** PR #1128 scores five supplied Boolean signals only; provider_execution=not_configured remains true and no live sourcing or CRM enrichment is proven.
4. **Continue bounded capability improvements.** QA/DevOps test-plan artifacts do not mean tests ran; Website deploy/rollback are still proposals; Content QA is structural only; creative/social providers are not configured. Prioritize the smallest safe, testable increment after source review—either stronger deterministic content preflight checks or a read-only website health/preview provider—with explicit failure-path and tenant-isolation tests. Continue the remaining role audit before changing A1's score.
5. **Progress indicators unchanged:** A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable 77%; full-scope 46%. These are engineering rubric indicators, not commercial readiness.

---

## A1 audit checkpoint — Sales capability reality (2026-10-14)

A focused source trace of Sales & Lead Generation is complete, but the broader A1 audit remains in progress. Nine routine Sales operations currently route through a shared handler that persists generic tenant-scoped `sales_operation` artifacts; static inspection did not establish live lead sourcing, CRM enrichment, pipeline analytics or conversion attribution. External outreach and payment checkout have separate provider boundaries and approval controls, but their real execution is not proven by the Sales lifecycle E2E. See the latest [capability audit](../current/CAPABILITY_REALITY_AUDIT_AND_COMMERCIAL_READINESS_PLAN_2026-10-13.md).

Next: build the cross-role evidence matrix (contract → registered tool → handler → persistence/data source → approval/permission → test → provider state), then select the highest-value gap for a bounded implementation/test. Keep A1 at 30% until the audit covers materially more roles and operations.

---

# Current priorities — checkpoint after PR #1125 (2026-10-14)

## Latest verified state

- PR [#1125](https://github.com/ijoolaie/AI-Employee/pull/1125) merged as `8c9f79904241b9a5899ee38f0067719496fb4913` from tested head `92d2654ca3098a9e0f5865a3502fa0f5756c01ba`.
- All 11 required workflow groups passed on that exact tested head; W21 API startup hardening was included in the tested change.
- Canonical workforce role lifecycle coverage is now **12/12 (100%)**, including `ai_sales_lead_generation`.
- A0/A1/A2/A3/A4 = **100/30/100/0/0**; actionable progress **77%**, full-scope context **46%**. These are rubric indicators only, not commercial readiness.

## Ordered next work

1. **A1 capability reality audit:** inspect each role's declared tools against implementation, persistence, authorization, provider status, failure behavior, and evidence. Distinguish implemented, deterministic-only, provider-not-configured, and externally verified.
2. **Highest-value operation gaps:** choose the next bounded operation from the audit; add positive lifecycle evidence plus role/tenant/capability/approval denial cases where appropriate.
3. **Provider-backed integration validation:** start with the project's prescribed local model/provider path; keep paid APIs and real secrets out of CI unless policy explicitly allows them.
4. **Release and operations gates:** verify deployment-specific configuration, backups/restore with measured RPO/RTO, SLO/SLI, secrets/networking, incident response, HA/recovery, and production rollback evidence.
5. **Supervised pilot acceptance:** collect real customer/operator acceptance, usage, costs/receipts, reliability and outcome evidence before claiming commercial readiness or revenue.

Do not count a deterministic E2E fixture as live provider execution or a successful engineering CI run as production deployment.

---

# Workforce progress update — PR #1119 (2026-10-14)

## Social Media read-only analytics lifecycle proof

- PR [#1119](https://github.com/ijoolaie/AI-Employee/pull/1119) was squash-merged as [`14e401324507243a903e8655267ea26d261860c0`](https://github.com/ijoolaie/AI-Employee/commit/14e401324507243a903e8655267ea26d261860c0), from exact tested head `1208fae5ae8132baae34772d9dbea2e198b74dcd`.
- Added an E2E-only deterministic `workforce_read_analytics` fixture for `ai_social_media`, exercising WorkItem assignment → dispatch → worker → successful Run.
- The real-stack E2E verifies tool-call audit identity, active runtime binding, exactly one tenant-scoped social artifact, tenant provenance, read-only/no-external-side-effect semantics, and `provider_execution=not_configured`.
- All 11 exact-head workflow groups passed: [CI](https://github.com/ijoolaie/AI-Employee/actions/runs/38525207752), [Workforce Semantic Real-Stack E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38525207887), [Runtime Isolation/RBAC](https://github.com/ijoolaie/AI-Employee/actions/runs/38525208102), [Ephemeral DAST](https://github.com/ijoolaie/AI-Employee/actions/runs/38525207942), [Production Infrastructure](https://github.com/ijoolaie/AI-Employee/actions/runs/38525208012), [CodeQL](https://github.com/ijoolaie/AI-Employee/actions/runs/38525208038), [Architecture Guard](https://github.com/ijoolaie/AI-Employee/actions/runs/38525208013), [W21 AI Business Network E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38525208046), [HA Failure Recovery](https://github.com/ijoolaie/AI-Employee/actions/runs/38525208024), [Production Observability](https://github.com/ijoolaie/AI-Employee/actions/runs/38525207946), and [Production Rollback & Alerting](https://github.com/ijoolaie/AI-Employee/actions/runs/38525208049).
- The E2E job log reports `WORKFORCE SOCIAL_MEDIA READ_ANALYTICS FULL WORKITEM LIFECYCLE PASS`, artifact + tenant provenance PASS, `provider_execution=not_configured; no live analytics fetched`, all denial-path checks PASS, and `WORKFORCE SEMANTIC REAL-STACK E2E MATRIX PASS`.
- Evidence boundary: this proves a durable read-only analytics request artifact, not live Instagram data access, account connection, content publication, external provider execution, production deployment, or commercial readiness.

## Progress calculation

A2 measures the share of 12 canonical workforce roles with at least one successful canonical WorkItem assignment → dispatch → worker → Run path. Evidenced roles are Trader, Content Producer, Graphic Designer, Customer Success, Software Developer, SEO & Growth, QA & DevOps, and Social Media: **8/12 = 66.7%**.

- A0 — source-of-truth documentation: **100%**
- A1 — role-by-role capability reality audit: **30%**
- A2 — canonical lifecycle role coverage: **66.7%**
- A3 — commercial/pilot readiness: **0%** (external gate; excluded from actionable denominator)
- A4 — independence/reliability and outcome evidence: **0%** (external/operational gate; excluded from actionable denominator)

**Actionable progress (A0–A2):** `(100 + 30 + 66.7) / 3 = 65.6%` → **66%**.

**Full-scope progress (A0–A4):** `(100 + 30 + 66.7 + 0 + 0) / 5 = 39.3%` → **39%**.

These rubric-based phase indicators are not a claim of commercial readiness. Real provider execution, production deployment, customer acceptance, production reliability and revenue remain unproven.

## Next execution priority

Continue with one of the four unrepresented canonical roles. Select a distinct bounded workflow with a durable local artifact and explicit permission/approval boundary, then add positive lifecycle and denial-path evidence. Keep live provider and production/commercial gates explicitly unresolved.

---

# Workforce progress update — PR #1117 (2026-10-14)

## QA & DevOps lifecycle proof

- PR [#1117](https://github.com/ijoolaie/AI-Employee/pull/1117) squash-merged as [`44ab9ca323b378f712898a3ebd07c63a65e8acfd`](https://github.com/ijoolaie/AI-Employee/commit/44ab9ca323b378f712898a3ebd07c63a65e8acfd), from exact tested head `1721a6857f0185ac375583a0b75acc6a16b90907`.
- Added `workforce_qa_test_plan` under `ai_qa_devops` to the deterministic semantic E2E, covering WorkItem assignment → dispatch → worker → successful Run.
- The E2E verifies tool-call audit identity, active runtime binding, one tenant-scoped `qa_devops_artifact`, repository/commit/test-scope persistence, tenant provenance, `approval_required=false`, `external_side_effect=false`, and `provider_execution=not_configured`.
- All 11 exact-head workflow groups passed: [CI](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332325), [Workforce Semantic Real-Stack E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332305), [CodeQL](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332431), [Architecture Guard](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332301), [W21 E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332311), [HA Recovery](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332381), [Runtime Isolation/RBAC](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332316), [Production Infrastructure](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332281), [Production Observability](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332285), [Rollback & Alerting](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332338), and [Ephemeral DAST](https://github.com/ijoolaie/AI-Employee/actions/runs/38523332344).
- The E2E job log explicitly reports `WORKFORCE QA DEVOPS TEST_PLAN FULL WORKITEM LIFECYCLE PASS`, artifact/provenance PASS, `provider_execution=not_configured; tests_not_executed`, and `WORKFORCE SEMANTIC REAL-STACK E2E MATRIX PASS`.
- Evidence boundary: this proves a durable test-plan artifact, not test execution, a live CI health check, repository inspection, deployment, rollback, or production readiness. Workflow results above are exact-head pre-merge validation; no separate post-merge run was returned by the workflow query.

## Progress calculation

A2 measures the share of the 12 canonical workforce roles with at least one successful canonical WorkItem assignment → dispatch → worker → Run path. The evidenced roles are Trader, Content Producer, Graphic Designer, Customer Success, Software Developer, SEO & Growth, and QA & DevOps: **7/12 = 58.3%**.

- A0 — source-of-truth documentation: **100%**
- A1 — role-by-role capability reality audit: **30%**
- A2 — canonical lifecycle role coverage: **58.3%**
- A3 — commercial/pilot readiness: **0%** (external gate; excluded from actionable denominator)
- A4 — independence/reliability and outcome evidence: **0%** (external/operational gate; excluded from actionable denominator)

**Actionable progress (A0–A2):** `(100 + 30 + 58.3) / 3 = 62.8%` → **63%**.

**Full-scope progress (A0–A4):** `(100 + 30 + 58.3 + 0 + 0) / 5 = 37.7%` → **38%**.

These are rubric-based phase indicators, not a claim that 63% of the product is commercially ready. Real provider execution, production deployment, customer acceptance, reliability under production workloads, and revenue remain unproven.

## Next execution priority

Continue with one of the five unrepresented canonical roles, prioritizing a distinct workflow with durable local output and clear authorization boundaries. Add meaningful denial/failure-path coverage as well as positive lifecycle proof. Keep provider-backed execution and commercial/production gates explicitly unresolved.

---

# Workforce progress update — PR #1115 (2026-10-14)

## SEO & Growth lifecycle proof

- PR [#1115](https://github.com/ijoolaie/AI-Employee/pull/1115) squash-merged as [`afbb80357f6e946340798a2d07153227f7863ed8`](https://github.com/ijoolaie/AI-Employee/commit/afbb80357f6e946340798a2d07153227f7863ed8), from exact tested head `895fa3382b8329bfc21aa8ba021522db594c2608`.
- Added `workforce_keyword_research` under `ai_seo_growth_employee` to the deterministic Workforce Semantic Real-Stack E2E, covering WorkItem assignment → dispatch → worker → successful Run.
- The E2E confirms tool-call audit identity, active runtime binding, one tenant-scoped `seo_growth_artifact`, `research` status, tenant provenance, `approval_required=false`, `external_side_effect=false`, and `provider_execution=not_configured`.
- All 11 exact-head workflow groups passed: [CI](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671832), [Workforce Semantic Real-Stack E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671733), [CodeQL](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671718), [Architecture Guard](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671664), [W21 E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671802), [HA Recovery](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671796), [Runtime Isolation/RBAC](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671607), [Production Infrastructure](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671676), [Production Observability](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671900), [Rollback & Alerting](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671861), and [Ephemeral DAST](https://github.com/ijoolaie/AI-Employee/actions/runs/38522671777).
- The E2E log explicitly reports `WORKFORCE SEO GROWTH KEYWORD_RESEARCH FULL WORKITEM LIFECYCLE PASS`, SEO artifact/provenance PASS, wrong-role denial PASS, stale-capability denial PASS, approval-required denial PASS, cross-tenant denial PASS, and `WORKFORCE SEMANTIC REAL-STACK E2E MATRIX PASS`.
- Evidence boundary: deterministic local research artifact only. This does not prove actual keyword/search-provider execution, Search Console access, ranking changes, an external experiment, production operation, or commercial outcomes. The workflow results above are exact-head pre-merge results; no separate post-merge run was returned by the workflow query.

## Progress calculation

A2 measures the share of the 12 canonical workforce roles with at least one successful canonical WorkItem assignment → dispatch → worker → Run path. The evidenced roles are Trader, Content Producer, Graphic Designer, Customer Success, Software Developer, and SEO & Growth: **6/12 = 50%**.

- A0 — source-of-truth documentation: **100%**
- A1 — role-by-role capability reality audit: **30%**
- A2 — canonical lifecycle role coverage: **50%**
- A3 — commercial/pilot readiness: **0%** (external gate; excluded from actionable denominator)
- A4 — independence/reliability and outcome evidence: **0%** (external/operational gate; excluded from actionable denominator)

**Actionable progress (A0–A2):** `(100 + 30 + 50) / 3 = 60%` → **60%**.

**Full-scope progress (A0–A4):** `(100 + 30 + 50 + 0 + 0) / 5 = 36%` → **36%**.

These are rubric-based phase indicators, not a claim that 60% of the product is commercially ready. Real provider execution, deployment, customer acceptance, reliability under production workloads, and revenue remain unproven.

## Next execution priority

Continue with an unrepresented role and add denial/failure-path coverage alongside the positive lifecycle. Prioritize an operation with durable local output and a clear authorization boundary. Do not count provider-backed execution or commercial gates as completed without direct evidence.

---

# Workforce progress update — PR #1110 (2026-10-14)

## New verified role lifecycle

- PR [#1110](https://github.com/ijoolaie/AI-Employee/pull/1110) merged as [`4e89b5a6ffe7e9b561b404ec6789d2580b492bd0`](https://github.com/ijoolaie/AI-Employee/commit/4e89b5a6ffe7e9b561b404ec6789d2580b492bd0), with exact-head validation at `2ff32caf5d031aea66577339814b3fdd74cca2b9`.
- Added Software Developer `workforce_workspace_create_file` to the deterministic Workforce Semantic Real-Stack E2E: WorkItem assignment → dispatch → worker → successful Run.
- Exact-head E2E confirms tool-call audit identity, active runtime binding, one tenant-scoped workspace file, and exact path/content persistence.
- All 11 exact-head workflow groups passed: [CI](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558694), [Workforce Semantic Real-Stack E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558732), [CodeQL](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558646), [Architecture Guard](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558743), [W21 E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558786), [HA Recovery](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558824), [Runtime Isolation/RBAC](https://github.com/ijoolaie/AI-Employee/actions/runs/38429559290), [Production Infrastructure](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558547), [Production Observability](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558760), [Rollback & Alerting](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558818), and [Ephemeral DAST](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558517).
- E2E logs report `WORKFORCE SOFTWARE DEVELOPER WORKSPACE_CREATE_FILE FULL WORKITEM LIFECYCLE PASS`, tenant-scoped file persistence PASS, and `WORKFORCE SEMANTIC REAL-STACK E2E MATRIX PASS`.
- Evidence boundary: local workspace artifact only; no provider-backed tests/lint/build, Git operations, code review, deployment, or production execution is proven.

## Progress calculation

A2 remains defined as the share of 12 canonical workforce roles with at least one successful canonical WorkItem assignment → dispatch → worker → Run path. The currently evidenced roles are Trader, Content Producer, Graphic Designer, Customer Success, and Software Developer: **5/12 = 41.7%**.

- A0 — source-of-truth documentation: **100%**
- A1 — audit of actual role capabilities: **30%**
- A2 — canonical lifecycle coverage: **41.7%**
- A3 — commercial/pilot readiness: **0%** (external gate, excluded from actionable denominator)
- A4 — independence/reliability and outcomes: **0%** (external/operational gate, excluded from actionable denominator)

**Actionable progress (A0–A2):** `(100 + 30 + 41.7) / 3 = 57.2%` → **57%**.

**Full-scope progress (A0–A4):** `(100 + 30 + 41.7 + 0 + 0) / 5 = 34.3%` → **34%**.

These percentages are phase-level indicators, not a claim that 57% of the product is production-ready. Deterministic fixtures do not prove live provider integrations, production deployment, customer acceptance, or revenue.

## Next priority

Broaden lifecycle proof to a role not yet represented, then test meaningful denial and failure paths (authorization mismatch, tenant isolation, provider failure, durable audit and idempotency). Avoid inflating A2 by adding multiple operations to a role already counted.

---

# Current workforce progress update — PR #1110 (2026-10-13)

## Newly verified role lifecycle

- PR [#1110](https://github.com/ijoolaie/AI-Employee/pull/1110) squash-merged as [`4e89b5a6ffe7e9b561b404ec6789d2580b492bd0`](https://github.com/ijoolaie/AI-Employee/commit/4e89b5a6ffe7e9b561b404ec6789d2580b492bd0) from exact tested head `2ff32caf5d031aea66577339814b3fdd74cca2b9`.
- Added AI Software Developer `workforce_workspace_create_file` to the deterministic Workforce Semantic Real-Stack E2E through WorkItem assignment → dispatch → worker → successful Run.
- Exact-head evidence verifies tool-call audit identity, active runtime binding, one tenant-scoped workspace file, and exact persisted path/content (`src/semantic-e2e.txt`).
- All 11 exact-head workflow groups passed: [CI](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558694), [Workforce Semantic Real-Stack E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558732), [CodeQL](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558646), [Architecture Guard](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558743), [W21 E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558786), [HA Recovery](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558824), [Runtime Isolation/RBAC](https://github.com/ijoolaie/AI-Employee/actions/runs/38429559290), [Production Infrastructure](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558547), [Production Observability](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558760), [Rollback & Alerting](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558818), and [Ephemeral DAST](https://github.com/ijoolaie/AI-Employee/actions/runs/38429558517).
- The E2E job log explicitly reports Software Developer workspace-create-file full lifecycle PASS, persisted workspace file and tenant-scope PASS, and the complete semantic matrix PASS.

## Progress calculation

A2 is role-breadth coverage: canonical roles with at least one successful WorkItem assignment → dispatch → worker → Run path divided by the 12-role catalog. Operation count within a role already represented does not increase A2.

- A0 — source-of-truth documentation: **100%**
- A1 — role-by-role capability reality audit: **30%**
- A2 — canonical lifecycle coverage: **5 of 12 roles = 41.7%** (Trader, Content Producer, Graphic Designer, Customer Success, Software Developer)
- A3 — commercial/pilot readiness: **0%** (external gate; excluded from actionable denominator)
- A4 — independence/reliability and outcomes: **0%** (external/operational gate; excluded from actionable denominator)

**Actionable progress (A0–A2):** `(100 + 30 + 41.7) / 3 = 57.2%` → **57%**.

**Full-scope progress (A0–A4):** `(100 + 30 + 41.7 + 0 + 0) / 5 = 34.3%` → **34%**.

Evidence boundary: this is a local tenant-scoped workspace file operation. It does not prove provider-backed tests, lint/build, Git operations, code review, deployment, production execution, customer acceptance, or revenue. Post-merge workflow runs for the merge SHA were not returned; validation cited above is exact-head pre-merge evidence.

## Next action

Continue with an unrepresented role (Internal Manager, Marketing, Social Media, Sales, SEO, QA/DevOps, or Website) and add negative/failure-path evidence. Do not count the workspace file path as proof of a full software delivery lifecycle.

---

# Current workforce progress update — PR #1108 (2026-10-13)

## Newly verified role lifecycle

- PR [#1108](https://github.com/ijoolaie/AI-Employee/pull/1108) squash-merged as [`be013724b5ac598a4e97dabf6bcbdb395b38d203`](https://github.com/ijoolaie/AI-Employee/commit/be013724b5ac598a4e97dabf6bcbdb395b38d203) from exact tested head `de90ecbace8c2634873a58a4c1ba330ba5b7c9b9`.
- Added AI Customer Success `workforce_customer_context` to the deterministic Workforce Semantic Real-Stack E2E through WorkItem assignment → dispatch → worker → successful Run.
- Exact-head evidence verifies tool-call audit identity, active runtime binding, one tenant-scoped `customer_success_artifact`, `analysis` status, tenant provenance, no external side effect, and `provider_execution=not_configured`.
- All 11 exact-head workflow groups passed: [CI](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487899), [Workforce Semantic Real-Stack E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487894), [CodeQL](https://github.com/ijoolaie/AI-Employee/actions/runs/38428488006), [Architecture Guard](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487871), [W21 E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487709), [HA Recovery](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487756), [Runtime Isolation/RBAC](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487896), [Production Infrastructure](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487919), [Production Observability](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487972), [Rollback & Alerting](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487722), and [Ephemeral DAST](https://github.com/ijoolaie/AI-Employee/actions/runs/38428487881).
- The E2E job log explicitly reports Customer Success full WorkItem lifecycle PASS, persistence/provenance PASS, provider-boundary PASS, and the complete semantic matrix PASS. Existing W8 certification was direct registry execution with manually created pending Runs; this new check specifically covers the canonical WorkItem lifecycle.

## Progress calculation — clarified and updated

For consistent role-breadth accounting, A2 is measured as the share of the 12 canonical workforce roles with at least one successful canonical WorkItem assignment → dispatch → worker → Run path. This matches the prior A2 value of 25% when three roles were evidenced. Operation count within an already represented role does not increase A2.

- A0 — source-of-truth documentation: **100%**
- A1 — role-by-role capability reality audit: **30%**
- A2 — canonical lifecycle coverage: **4 of 12 roles = 33.3%** (Trader, Content Producer, Graphic Designer, Customer Success)
- A3 — commercial/pilot readiness: **0%** (external gate; excluded from actionable denominator)
- A4 — independence/reliability and outcomes: **0%** (external/operational gate; excluded from actionable denominator)

**Actionable progress (A0–A2):** `(100 + 30 + 33.3) / 3 = 54.4%` → **54%**.

**Full-scope progress (A0–A4):** `(100 + 30 + 33.3 + 0 + 0) / 5 = 32.7%` → **33%**.

Evidence boundary: these are deterministic engineering fixtures. They do not prove live CRM access, production provider execution, customer data correctness, deployment, customer acceptance, or revenue. The workflow query did not return post-merge runs for the merge SHA, so the evidence above is exact-head pre-merge validation only.

## Next action

Continue the canonical lifecycle audit with an unrepresented role (Internal Manager, Marketing, Software Developer, Social Media, Sales, SEO, QA/DevOps, or Website), and pair each positive path with the highest-value denial/failure checks. Keep external provider, production and commercial blockers visible; do not count them as locally completed.

---

## PR #1102 merged — secondary content/creative lifecycle proof (2026-10-13)

- PR [#1102](https://github.com/ijoolaie/AI-Employee/pull/1102) squash-merged as [`170a9179450435d44086b8776d43de3e456e6a42`](https://github.com/ijoolaie/AI-Employee/commit/170a9179450435d44086b8776d43de3e456e6a42), from exact tested head `02874df0cd55014f777c2e5d01d8a4e73a3a8340`.
- The Workforce Semantic Real-Stack E2E now certifies two additional operations through WorkItem assignment → dispatch → worker → successful Run: Content Producer `workforce_produce_social_caption` and Graphic Designer `workforce_revise_visual_asset`. Assertions cover tool-call audit, active runtime binding, tenant-scoped persisted artifact, operation identity and provenance.
- All 11 workflow groups passed on the exact PR head: [CI](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063580), [Workforce Semantic Real-Stack E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063345), [CodeQL](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063498), [Architecture Guard](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063209), [W21 E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063264), [HA Recovery](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063471), [Runtime Isolation/RBAC](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063411), [Production Infrastructure](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063280), [Production Observability](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063233), [Rollback & Alerting](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063276), and [Ephemeral DAST](https://github.com/ijoolaie/AI-Employee/actions/runs/38424063250).
- Scope boundary: the caption is a deterministic draft artifact; visual revision is a persisted request with `provider_execution=not_configured`. Neither test proves a production LLM, external image rendering, publishing, or end-to-end completion of every operation in either role.
- Next action: inspect the actual role capability contracts and binding/handler coverage, then target the highest-value uncovered operation with a complete lifecycle test. Keep external provider and approval-gated steps visible as blockers, not counted as locally proven.
- Progress remains A0 100%, A1 30%, A2 25%, A3 0%, A4 0%; actionable progress 52%, full-scope progress 31%. The scoring rubric has not been changed, and these two additional operation tests alone do not justify changing the phase-level A2 score. A3/A4 remain outside the actionable denominator and unresolved.

## Current priorities — reconciled after PR #1092 (2026-10-13)

1. **Continue role-by-role Tool Registry audit for all 12 catalog roles.** For each operation, trace declared contract → exact tool binding → handler/service → permission and tenant scope → persisted evidence/output → failure/recovery path. Do not equate catalog presence or CI green with complete role execution.
2. **Add focused negative tests** for tenant isolation, denied permissions, stale/mismatched approvals, replay/idempotency, and provider failures wherever the existing code paths support local/CI verification.
3. **Keep Marketing `analyze_campaign_performance` and Trader `stage_order_for_review` blocked.** PR [#1092](https://github.com/ijoolaie/AI-Employee/pull/1092) merged as [`69c1ad1`](https://github.com/ijoolaie/AI-Employee/commit/69c1ad187f8c50ae0ef79808a12d826d0e043bd2); regression coverage verifies they remain unbound and fail closed. Do not map them to approximate tools.
4. **Reconcile docs in the same checkpoint as each meaningful merge** and check whether workflow evidence is exact-head or post-merge. Do not infer post-merge success when no run exists.
5. **External blockers remain visible but excluded from agent-actionable denominator:** live provider credentials, external production/server access, customer acceptance, and realized revenue.

Progress remains 48% agent-actionable A0–A2; 29% full-scope A0–A4. No percentage increase is justified by this test-only PR.

---

## PR #1082 merged — reduced-motion-aware working employee sway (2026-10-13)

- PR: [#1082](https://github.com/ijoolaie/AI-Employee/pull/1082), squash-merged after exact-head CI/security/infra checks and fresh desktop/mobile screenshot review passed.
- Exact PR head: `9a8cb2179cb7675a773b7dd51e99251a9e2838fb`; merge commit: `f1b4f782d8753da6c5f960b50942e9a5a6f16b06`.
- Implementation: `getWorkerBodySway` adds a small deterministic body rotation only for `WORKING` employees; it returns zero for other states and when `prefers-reduced-motion: reduce` is active. Four Vitest cases cover state gating, reduced motion, amplitude/determinism and phase variation.
- Exact-head workflows passed: [CI 38378436816](https://github.com/ijoolaie/AI-Employee/actions/runs/38378436816) (backend and frontend; lint, contracts, unit tests, production build and Playwright), [CodeQL 38378436770](https://github.com/ijoolaie/AI-Employee/actions/runs/38378436770), [Ephemeral DAST 38378436804](https://github.com/ijoolaie/AI-Employee/actions/runs/38378436804), [Production Infrastructure Validation 38378436717](https://github.com/ijoolaie/AI-Employee/actions/runs/38378436717), and [HA Failure Recovery Validation 38378436814](https://github.com/ijoolaie/AI-Employee/actions/runs/38378436814).
- Desktop/mobile artifact [11802346424](https://github.com/ijoolaie/AI-Employee/actions/runs/38378436816/artifacts/11802346424) was inspected. Desktop layout is intact; on the 390×844 mobile screenshot the joystick stays bottom-left and camera controls bottom-right with no visible overlap. Static screenshots confirm layout only, not the animation over time.
- Post-merge workflows on the merge SHA: [SLO Contract Manual v2 38378936646](https://github.com/ijoolaie/AI-Employee/actions/runs/38378936646) and [Delivery Manifest Bundle 38378937055](https://github.com/ijoolaie/AI-Employee/actions/runs/38378937055) passed. At this documentation checkpoint, post-merge [CI 38378936957](https://github.com/ijoolaie/AI-Employee/actions/runs/38378936957), [Production Compose Validation 38378937006](https://github.com/ijoolaie/AI-Employee/actions/runs/38378937006), [Production Infrastructure Validation 38378937068](https://github.com/ijoolaie/AI-Employee/actions/runs/38378937068), [CodeQL 38378937201](https://github.com/ijoolaie/AI-Employee/actions/runs/38378937201), and [Ephemeral DAST 38378937394](https://github.com/ijoolaie/AI-Employee/actions/runs/38378937394) were still running; update this status after their final results.
- Scope boundary: this is an ambient presentation cue, not skeletal rigging or a walk cycle. Issue [#1044](https://github.com/ijoolaie/AI-Employee/issues/1044) remains open for the broader World redesign. No release certification, deployment, or customer-acceptance claim is implied; certified release remains `v1.4.17`.

## Next steps after PR #1082

1. Recheck the five post-merge workflows listed above and update their final outcomes; do not infer release certification from green engineering checks.
2. Continue World issue #1044 with a separate bounded slice only after inspecting the remaining acceptance criteria; prioritize role-specific employee appearance/rigging and movement/pathfinding as distinct work, with visual artifacts and reduced-motion/accessibility coverage.
3. Revalidate W8/W23 Customer Success and W9 QA/DevOps workflows on the current `main` SHA; prior successful runs on older SHAs are not current-main evidence.
4. Continue the configured provider-path run and one human-supervised lead-to-paid-delivery flow with receipts, costs and customer acceptance evidence.
5. Triage existing frontend lint warnings and plan `actions/upload-artifact@v4` Node.js 24 migration.

## PR #1081 merged — mobile World camera controls (2026-10-13)

- PR: [#1081](https://github.com/ijoolaie/AI-Employee/pull/1081), merged by squash after the exact PR-head checks and visual review passed.
- Validated PR head: `7a6b410c5bbf1b27b72a024a2b823bf19711de82`; merge commit on `main`: `71755e07660f380116f3c157f3e78e9e1c7f79d6`.
- Change: mobile camera controls are anchored to the bottom-right (`right: 12px; bottom: 16px; top: auto`) to keep them apart from the top-left HUD and bottom-left joystick. Reset/fullscreen controls have accessible labels/titles and 40px mobile targets; the Playwright overlap assertion now includes measured HUD/control boxes in failure diagnostics.
- Pre-merge exact-head evidence: CI run [38376582057](https://github.com/ijoolaie/AI-Employee/actions/runs/38376582057) passed frontend and backend jobs; CodeQL [38376581915](https://github.com/ijoolaie/AI-Employee/actions/runs/38376581915), Ephemeral DAST [38376581913](https://github.com/ijoolaie/AI-Employee/actions/runs/38376581913), Production Infrastructure Validation [38376581909](https://github.com/ijoolaie/AI-Employee/actions/runs/38376581909), and HA Failure Recovery [38376581932](https://github.com/ijoolaie/AI-Employee/actions/runs/38376581932) passed. Desktop/mobile visual-review artifact [11801004004](https://github.com/ijoolaie/AI-Employee/actions/runs/38376582057/artifacts/11801004004) was reviewed; the HUD, joystick, and camera controls do not overlap.
- Post-merge checks on `71755e07660f380116f3c157f3e78e9e1c7f79d6` all passed: [CI 38377667568](https://github.com/ijoolaie/AI-Employee/actions/runs/38377667568), [CodeQL 38377667634](https://github.com/ijoolaie/AI-Employee/actions/runs/38377667634), [Ephemeral DAST 38377667574](https://github.com/ijoolaie/AI-Employee/actions/runs/38377667574), [Production Infrastructure Validation 38377667722](https://github.com/ijoolaie/AI-Employee/actions/runs/38377667722), [Production Compose Validation 38377667804](https://github.com/ijoolaie/AI-Employee/actions/runs/38377667804), [SLO Contract Manual v2 38377667569](https://github.com/ijoolaie/AI-Employee/actions/runs/38377667569), and [Delivery Manifest Bundle 38377667751](https://github.com/ijoolaie/AI-Employee/actions/runs/38377667751).
- Release boundary: this is an engineering UI fix, not a new release certification, production deployment, or customer-acceptance claim. Latest certified release remains `v1.4.17` unless the release ledger is updated by a separate certification.

## Current priority checkpoint — 2026-10-13, CI evidence reconciled

- CI run [38371564101](https://github.com/ijoolaie/AI-Employee/actions/runs/38371564101) and Architecture Guard run [38371581649](https://github.com/ijoolaie/AI-Employee/actions/runs/38371581649) both passed on exact `main` SHA `8cd10f175df4a4f532f3e2d1ea0ac2b6486f2c3d`. CI: frontend contract 143 passed, Vitest 76 passed, Playwright 10 passed; backend 1452 passed / 1 deselected / 22 warnings. Architecture: 20 passed and final audit/baseline PASS.
- Follow-up maintenance: triage frontend hook/navigation lint warnings; verify duplicate-key log lines are expected test assertions; plan `actions/upload-artifact@v4` Node.js 24 migration. No production or release-certification claim follows from these engineering runs.

- PR #1073 is merged at `6b5963f4c8409eb75d0be50c2ebdb3b4908a48d5`; release/current-state summaries now distinguish the immutable published release from current engineering `main` and external production.
- PR #1072 is merged at `c097eedbc5674d788d72b5b3a2d334adba1737e6`. Its exact head passed CI/Playwright, CodeQL, Production Infrastructure Validation, HA Failure Recovery and Ephemeral DAST; desktop and portrait screenshots were reviewed. This accepts only the bounded glass-partition pass.
- PR #1075 exact head `f316ef147b43eccf5b82a2776dfc4bf124f4b6cf` passed CI, Documentation Truth Consistency, CodeQL, HA Failure Recovery, Production Infrastructure Validation and Ephemeral DAST. Artifact `11793314632` was reviewed; the bounded room/floor/portrait-fit slice is visually accepted. Role-specific employee art/rigging and full pathfinding remain open.
- PR [#1076](https://github.com/ijoolaie/AI-Employee/pull/1076) is merged as `fc669d9aa6ee32c099a605873cc8ffca8b95b988` from exact head `46a7f13ce9c4b8e9f94352f3862539efa14c404e`. All seven workflow groups passed on that exact head; exact-head visual artifact `11796728540` was reviewed on desktop and portrait. Nine observed post-merge workflow groups on the merge SHA also passed (CI, CodeQL, Architecture Guard, Production Infrastructure, Production Compose, Ephemeral DAST, Documentation Truth Consistency, SLO Contract, and Delivery Manifest Bundle). The project-original static employee GLB and procedural fallback are accepted for this bounded slice. Rigging/animation, role-specific art and full pathfinding remain open.
- PR #1074 is merged and its post-merge Release identity consistency check passed. It adds the release-truth workflow and static audit of all 12 canonical workforce roles. Branch protection still has no required checks, so workflow outcomes remain advisory.
- Next: (1) continue World Issue #1044 beyond the accepted room/floor/portrait-fit and static base-employee GLB slices, starting with a bounded rigging/animation or role-specific-art acceptance slice and exact desktop/mobile screenshots; keep full obstacle-aware pathfinding separately scoped; (2) verify current-main W8/W23 Customer Success and W9 QA/DevOps workflow results, then test configured provider paths—the registry bindings exist, but provider execution remains unconfigured; (3) prove one human-supervised lead-to-paid-delivery workflow with actual receipts, costs and customer acceptance; (4) triage the known frontend hook/navigation lint warnings and plan the `actions/upload-artifact@v4` Node.js 24 runtime migration. Main branch protection currently has no required checks, so passing workflows are not enforced as a merge gate.
- Canonical plan: [Capability Reality Audit & Commercial Readiness Plan](../current/CAPABILITY_REALITY_AUDIT_AND_COMMERCIAL_READINESS_PLAN_2026-10-13.md).
- Do not claim complete World redesign, autonomous sales, external production, or realized revenue until the relevant acceptance evidence exists.
---

## Historical priority checkpoint — 2026-10-12, superseded by the 2026-10-13 checkpoint above

- PR #1062 is merged at `d6e4f9297dbf7122aab22bdf8bbea467a6f8f038`; its validated source head `7dd0a54709a6b8660dc7fb3d32051160ac50fbb2` passed all five required workflow groups and the exact-head screenshots were reviewed.
- PR #1071 was accepted for its then-bounded viewport criterion. Later review of the #1071/#1072 portrait artifacts found the outer right room edge at or beyond the canvas boundary; that historical acceptance did not establish full mobile framing. The current fit evidence is the #1075 exact-head artifact linked above.
- Next priorities: (1) keep the current handoff/status aligned with future World code changes; (2) design original/licensed employee assets and verify runtime loading before claiming GLB integration; (3) implement obstacle-aware navigation beyond static collision footprints; (4) add broader collision/movement and reduced-motion acceptance.
- PR #1058 was closed as a stale documentation branch. PR #1069 was merged (#1068 closed as superseded); PR #1071 is merged after all five exact-head workflow groups passed and the viewport screenshots were reviewed. PR #1067 was the documentation reconciliation PR; its CodeQL result is historical evidence for that exact head only.
- Do not claim full game/pathfinding completion or production release certification. Latest certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

**Historical note:** Dated checkpoints below this entry preserve earlier decisions and test evidence. Their references to PR #1050/#1058/#1059/#1060 as currently open are historical snapshots; use this latest checkpoint and the current GitHub PR state for present decisions.

---

## Historical World visual direction checkpoint — 2026-10-12 (superseded by 2026-10-13 evidence)

- Canonical spec updated: [AI_COMPANY_WORLD_GAMEPLAY_SPEC.md §30](../blueprint/AI_COMPANY_WORLD_GAMEPLAY_SPEC.md#30-approved-visual-reference--office-management-tycoon-presentation-2026-10-12). The target reference is a colorful, polished isometric office-management scene with room detail, warm/cool material contrast, varied stylized employees, detailed workstations, soft shadows and a compact readable mobile HUD.
- The existing wide HQ screenshot is the before-state; the portrait game screenshot is a direction reference only. Do not copy its proprietary assets, exact HUD, characters, branding or map.
- Next implementation sequence: (1) layout, room/floor/wall/window/door composition and viewport framing; (2) authored/licensed characters and workstations with provenance; (3) obstacle-aware pathfinding and interaction regression; (4) responsive HUD, readability and accessibility; (5) actual desktop/mobile route screenshots and review.
- Keep World data a pure projection of authorized backend truth. Do not fabricate employee assignments, status, revenue, idle income, gems, energy, or game-only economy.
- PR #1050 remains Draft/unmerged until visual acceptance, navigation and regression gates are satisfied. Automated CI success alone is not sufficient.

---
## Historical priority checkpoint — 2026-10-12, World V2 visual-review candidate (superseded)

- PR #1050 remains Draft/unmerged at exact head `8a7de75a8d49b4e1489b00353615f7a1f3808f87`; all five exact-head workflows passed (CI 38213177840, CodeQL 38213177820, infrastructure 38213177945, HA recovery 38213177822, DAST 38213177856).
- Review artifact `world-visual-review-1e43f2d0cd75d04671bf8b71d9e7f54f848f15ef` contains viewport-sized desktop/mobile captures. Mobile framing and overlay overlap have been corrected.
- Before visual acceptance: replace the most visible primitive characters/furniture with properly licensed authored assets and record provenance; improve mobile label legibility; correct any clipping/overlap found in review; implement/verify obstacle-aware navigation; recapture screenshots after changes.
- Keep #1050 Draft and unmerged until the visual direction is acceptable. CI success is not visual acceptance.
- Continue separate open gates: manual support create/reload/reply/authorized-attachment QA and the customer-tenant support entry point tracked by #1043. Keep payment verification, USDT network policy and World Credit blocked until authoritative verification, replay protection and a durable ledger are present.

---



---

## Historical priority checkpoint — 2026-10-11 after PR #1041/#1042 merge and visual PR disposition (superseded)

- PR #1041 is merged at `e1633e9bf000af045e2571d930b4eeefec30883f`; its exact-head CI, CodeQL, infrastructure, HA recovery and DAST checks passed. Server-side room authorization remains fail-closed; a renewal order does not grant access.
- PR #1042 is merged at `cd1f218469d913e4e586e8a0c29b00dbb9d246ad`; all 11 exact-head workflows passed, plus backend (1452 passed, 1 deselected), local Docker build, 13 support-message tests, and a real PostgreSQL + HTTP API concurrency regression. Still required: manual support workflow and attachment-policy QA.
- PR #1045 was closed unmerged because the user rejected its local visual result. PR #1046 is the corrective combined diff against `main`; all five workflows passed on exact head `7f456bda345053e3ff2caf7697a1bc2a36199b19`, but the PR remains Draft until actual desktop/mobile runtime screenshots and visual acceptance exist.
- Visual gaps remain material: most worker/furniture geometry is primitive-built, collision-aware navigation is absent, and overflow staging is unfinished. Do not claim a finished redesign.
- PR #1040 documentation reconciliation merged at `467e6266540cd429b6e4156ac1a3f9ca00d96759`; its CodeQL passed on the final PR head before merge.
- Next: finish manual support acceptance; produce real World desktop/mobile screenshots, fix visual/layout/movement defects, and preserve room authorization/accessibility. Keep live payment verification, explicit USDT network policy and World Credit blocked until authoritative verification, replay protection and durable-ledger requirements are met.

---

## 2026-10-11 checkpoint — customer support entry gap and World visual gap

- Investigation of the running tenant dashboard confirmed that the generic sidebar exposes Unified Inbox/Conversations but no support-ticket entry. These are customer-channel conversations, not support escalations.
- The support ticket UI currently exists at `/reseller/support` under the reseller route group. `frontend/app/(reseller)/layout.tsx` explicitly redirects any tenant whose `tenant_kind` is not `reseller` to `/dashboard`; the generic tenant sidebar does not expose this route. Do not tell customer tenants to use the reseller endpoint or weaken the tenant-kind guard.
- Issue [#1043](https://github.com/ijoolaie/AI-Employee/issues/1043) tracks a correctly authorized customer-tenant support entry/workflow, distinct from Unified Inbox and preserving tenant isolation, thread persistence and attachment authorization.
- The canonical gameplay spec requires a polished isometric 2.5D tycoon-style office. The current `frontend/features/world/WorldViewport.tsx` still renders the scene from basic Three.js box primitives and simple worker geometry. PR #1041 concerns lease-renewal UX, not a material visual redesign; therefore the user's report that the graphics look unchanged is consistent with the current source.
- Issue [#1044](https://github.com/ijoolaie/AI-Employee/issues/1044) tracks the visual upgrade, with before/after desktop/mobile screenshots and preservation of room authorization/input behavior as acceptance gates.
- Manual customer support workflow acceptance and manual World visual QA remain open. Do not claim either is complete until validated in the actual local stack.

## Historical priority checkpoint — 2026-10-11 after PR #1039 and PR #1041 validation (superseded)

- PR #1039 merged at `27c44ac33a92c636e552950cdfa2f983255e40a8`; exact PR head `9febc1124b28f53b8b8b4ba5c09a8f26bb978dfa` passed CI, including isolated PostgreSQL persistence/isolation regression, frontend lint/build and Playwright.
- Support chain merged: #1031 threads, #1033 tenant-safe attachments, #1035 reseller conversation UI, #1036 sent-ticket persistence, #1039 regression coverage. PR #1042 adds safe conflict handling for concurrent attachment reuse; exact head `4bebbdcdce78dc5e43276cbaa7aac9136c5fdf4e` passed all 11 workflows, 13 support-message unit tests, and the real PostgreSQL + HTTP API concurrency regression locally (1 passed in 2.63s). Remaining support work: manual create → reload → reply/thread → authorized attachment QA; test both participants, deleted/missing files and policy limits.
- World room access/layout/employee placements/reconciliation are merged (#1016, #1018, #1019, #1021, #1023, #1025); expiry communication is merged (#1028). Current-main renewal replacement PR #1041 (`528750ce9fbac51690d3da6a660394ed6896cbb8`) passed CI, CodeQL, infrastructure, HA recovery and DAST; the backend `lease_expired` response is confirmed. It remains open/unmerged pending review and explicit merge approval. Stale PR #1029 is closed as superseded by #1041 and was not merged.
- Next: review PR #1041 and #1042; both remain unmerged pending explicit approval (#1042 remains Draft). Then manually test World Mode on desktop/mobile and finish support workflow acceptance. Keep live payment verification, explicit USDT network policy and World Credit blocked until authoritative verification, replay protection and a durable ledger exist.
- Engineering merges/green CI are not production certification. Latest certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

---

## 2026-10-10 checkpoint — reseller support tickets persist across sessions (PR #1036 merged)


- PR [#1036](https://github.com/ijoolaie/AI-Employee/pull/1036) — `fix(support): retain reseller-created tickets across sessions` — merged at `87c1719d1e2522912e8f55f8bc8d8c2956ea0eaa`; tested head `0cf6785f4e82fd33fbbbda320d42dbd57a8dc45f`.
- All 11 reported workflow runs on the exact tested head completed successfully: backend/frontend CI, CodeQL, DAST, architecture, infrastructure, rollback/alerting, observability, HA recovery, tenant isolation/RBAC, W21 network E2E and workforce real-stack E2E.
- Reseller support workspace now loads both incoming escalations and escalations created by the authenticated reseller; results are merged with ID-based deduplication, and creation invalidates the sent-ticket query. The outgoing endpoint filters by the authenticated tenant's `from_tenant_id`.
- This fixes reload persistence for the sent-ticket list; it does not certify a production release. Latest published certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

### Next support-workflow actions

1. Manually verify the reseller workflow end-to-end: create a ticket, reload the page, confirm it remains visible, reply, and verify the thread and authorized attachments.
2. Continue support attachment coverage for legitimate downloads by both participants, deleted files, attachment limits/policy, and missing storage objects; evaluate stable 409 handling for concurrent file reuse.
3. Keep manual World desktop/mobile QA, payment-provider verification, USDT network policy, durable World Credit ledger, and room lease/fulfillment integration as separate open gates.

## 2026-10-10 checkpoint — secure support message attachments merged (PR #1033)

- PR [#1033](https://github.com/ijoolaie/AI-Employee/pull/1033) merged to `main` at `f7a443f11f1c2fdab71ee7c303b6c18a0cb70cb0`.
- Exact PR head `6de18ff840d8cd5087debe5461b056ff12415883` passed all 19 reported checks, including backend/frontend, both CodeQL analyses, DAST, recovery, infrastructure, architecture, tenant hierarchy/RBAC and real-stack checks.
- Adds `support_escalation_message_attachments` (W23 migration after W22), up to five active files per message, tenant ownership validation, duplicate-ID rejection, one-message-per-file constraint, safe metadata and participant-scoped streaming downloads.
- Download requires participation in the exact escalation, attachment linkage to a message in that escalation, matching message/attachment IDs in the route, and active file status. Storage keys are never exposed; responses use `application/octet-stream`, `nosniff`, and private/no-store cache policy.
- Regression coverage includes foreign-tenant file rejection, duplicate attachment IDs, nonparticipant download denial and cross-ticket attachment denial.
- This is post-release engineering only. Latest published exact-SHA certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`; merge/green CI does not certify a new release.

### Next support-workflow actions

1. Add support frontend integration for message listing/reply and attachment upload/download using the server API; preserve the generic `/files` tenant boundary.
2. Extend tests for both legitimate ticket participants' download access, deleted-file behavior, count limit, unsupported type/oversize constraints, and storage missing-object behavior.
3. Consider translating a concurrent unique-file attachment race into a stable 409 response instead of an unhandled database error.
4. Keep manual World desktop/mobile QA, provider-specific payment verification, explicit USDT network policy, durable World Credit ledger, and room lease/fulfillment integration as separate open gates.


## Latest World room lease UX checkpoint — 2026-10-10

- PR [#1028](https://github.com/ijoolaie/AI-Employee/pull/1028) merged at `128a8ca55395ddc749fa207c99780504cb7dee81`. Exact-head `9749c56526ad033625eeec0238cb98e550f7577d` passed frontend/backend CI, CodeQL, recovery, ephemeral DAST and infrastructure checks.
- The room access panel now classifies lease expiry as unknown, expired, urgent (7 days or less), or future/normal. Copy explicitly states that an order alone does not prove payment or renew access. This is informational UI only: no entitlement, payment, order, or activation state is changed.
- Existing backend fulfillment already extends an active, unexpired paid room lease from its current expiry after the separately approved order reaches the separately controlled activation step. Expired leases restart at activation time. This is not customer self-service renewal.
- Next priorities: (1) manually validate World Mode on desktop and mobile, recording viewport/device, keyboard/touch behavior, accessibility and console errors; (2) implement support reply/thread/attachment workflow with tenant scoping and audit; (3) keep live provider verification, USDT network policy, and World Credit blocked until signed/authoritative verification and a durable replay-safe ledger are implemented.
- Do not claim scheduled/proactive expiry reminders, customer self-service renewal, live payment verification, or production certification. Latest published certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

## Latest World room layout checkpoint — 2026-10-10

- Current `main` includes the merged room-access gate (#1016), scene-config API (#1018), furniture editor (#1019), tenant-scoped employee placements (#1021), and stale-layout conflict protection (#1023).
- PR [#1016](https://github.com/ijoolaie/AI-Employee/pull/1016) merged at `c5a7dc43ca361814543ae5657a06a8469ac26c47` after exact-head CI, both CodeQL analyses, infrastructure, recovery and DAST checks passed. Room access fails closed on query errors and requires a valid future server expiry and room-instance ID; expiry is enforced at the Three.js scene boundary.
- PR [#1018](https://github.com/ijoolaie/AI-Employee/pull/1018) merged as `8c8c62e9c7b9e01f9c99d81035d6da9a557e0e2c`. The backend provides a versioned, bounded scene-config contract and tenant-scoped update endpoint; writes require matching tenant inventory, active catalogue item, active entitlement and unexpired lease.
- PR [#1019](https://github.com/ijoolaie/AI-Employee/pull/1019) merged at `cc58accefb9ec8c2c7c6d1ed579471bcc164b401` after all 14 exact-head checks passed. Main now includes the starter room furniture editor, validated saved-layout rendering and Playwright coverage. The UI supports only the starter preset and bounded built-in furniture placements.
- PR [#1021](https://github.com/ijoolaie/AI-Employee/pull/1021) merged at `40b62245d1a7fd3685546dc5ee475b8149bd1f67` after all 14 exact-head checks passed. The versioned room config now supports bounded employee placements; the API rejects inactive or cross-tenant employee IDs, and the renderer restores employees to their normal office positions when room access is denied or expires.
- Employee placement is presentation-only. It must not change work assignments, employee status, permissions, AI runs or execution state. Only active employees in the tenant's authoritative office roster may be placed; system employees remain ineligible unless explicitly exposed by that read model.
- PR [#1023](https://github.com/ijoolaie/AI-Employee/pull/1023) merged at `a722ea3fcf07ff717ae1d0127bc6d4538fc7f1c4` after all 14 exact-head checks passed. Room-layout writes now require the current `updated_at` revision and reject stale saves with HTTP 409; the editor tracks server-confirmed revisions, surfaces conflicts, and protects the latest saved layout during polling races.
- Next: audited legacy-inventory reconciliation, then renewal/expiry UX, support workflow completion, and manual desktop/mobile QA. Keep payment-provider verification and World Credit blocked until their authoritative verification and ledger requirements are satisfied.
- Payment boundary unchanged: provider-specific signed/authoritative verification, replay protection and amount/currency/order matching remain blocked. World Credit remains disabled until a durable append-only ledger and atomic replay-safe debit/credit exist.
- Release boundary unchanged: latest published exact-SHA certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`. Engineering merges and green CI do not certify a new release or enable production payments.

## Priority reconciliation — after PR #1009 (2026-10-10)

1. **Next: connect World Mode room interaction to server authorization.** PR [#1009](https://github.com/ijoolaie/AI-Employee/pull/1009) added persistent tenant-scoped room inventory and an access decision endpoint. The Three.js scene is not yet wired to it. Query `/world-commerce/room-inventory/{item_code}/access` before opening/representing a room as available; deny on missing response, expired/unreconciled lease, inactive entitlement, suspended inventory or inactive catalogue. Add Playwright coverage for active, expired, missing and API-error cases.
2. **Legacy lease reconciliation.** Existing entitlements are not automatically backfilled to inventory. Define an audited and tenant-safe reconciliation path before granting scene access to old records.
3. **Customer renewal UX and expiry communication.** Build on the existing paid-room renewal service only after scene authorization is reliable. Order creation is not payment proof or activation; preserve separate approval/activation.
4. **Provider-specific payment verification.** Still blocked pending actual fiat provider and crypto network/token policy. Require signed/authoritative verification, replay protection, amount/currency/order matching and duplicate/failure/refund tests. Keep `gateway` and `crypto` manual approval blocked until implemented.
5. **World Credit ledger.** Disabled until durable append-only accounting and atomic replay-safe debit/credit are implemented and tested.
6. **Support workflow completion** and **manual desktop/mobile QA/release certification** remain outstanding.

PR #1009 merged at `e838c2e9a99dbc01a2e777724cc7d63c5b4a0903`. All 20 reported PR-head checks and all 12 post-merge checks on exact merge SHA `e838c2e9a99dbc01a2e777724cc7d63c5b4a0903` completed successfully. Latest published certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

## Priority reconciliation — after PR #1006 (2026-10-10)

1. **Next: room entitlement → inventory/3D scene integration.** PR [#1006](https://github.com/ijoolaie/AI-Employee/pull/1006) now displays the tenant's server-backed room entitlement and expiry, but the 3D room remains visually locked/offer-only. Implement tenant-scoped server authorization and room inventory/scene lifecycle; deny access on expired, missing, legacy-unreconciled, or unavailable entitlement state. Add backend/API, real-stack, and E2E regression coverage.
2. **Customer renewal UX and expiry communication.** Build on the existing paid-room renewal service only after scene authorization is reliable. Renewal order creation is not payment proof or activation; preserve manual review/two-person activation and provider-verification guards. Define a reliable scheduler before promising expiry reminders.
3. **Provider-specific payment verification.** Still blocked on selecting the actual fiat provider and/or crypto network/token policy. Require signed webhook or authoritative status verification, replay protection, amount/currency/order matching, and duplicate/failure/refund tests before provider approval. Keep `gateway` and `crypto` manual approval blocked until implemented.
4. **World Credit ledger.** Disabled until durable append-only accounting and atomic idempotent debit/credit with replay protection are implemented and tested.
5. **Support workflow completion.** Reply threads, attachments, scoped support sessions and auditable temporary grants remain outstanding.
6. **Manual desktop/mobile QA and release certification.** Do not infer visual acceptance or a new certified release from CI.

PR #1006 merged at `ad381ed17c5f8dedd140644f975647d3ac53b925`; its pre-merge checks passed. All 9 post-merge checks on the exact merge SHA completed successfully: frontend, backend, infrastructure, DAST, both CodeQL analyses, Validate SLO contract, validate, and validate-and-package. Latest published exact-SHA certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

## Priority reconciliation — after PR #1004 (2026-10-10)

1. **Room entitlement → inventory/3D scene integration:** use server-owned active entitlement and expiry as the authority for room access; tenant-scope all inventory/scene state, fail closed on expired or unreconciled legacy leases, and add backend/API plus real-stack/E2E regression coverage.
2. **Customer renewal UX and expiry communication:** expose lease expiry and renewal eligibility to the tenant, prevent renewal UI from implying payment/activation before the existing approval and activation controls complete, and add expiry reminders only once a reliable scheduler/notification path is defined.
3. **Provider-specific payment verification:** still blocked on selecting the actual fiat provider and/or crypto network/token policy. Require signed webhook or authoritative status verification, replay protection, amount/currency/order matching, and duplicate/failure/refund tests before allowing provider approval. Keep `gateway` and `crypto` manual approval blocked until implemented.
4. **World Credit ledger:** disabled until durable append-only accounting and atomic idempotent debit/credit with replay protection are implemented and tested.
5. **Support workflow completion:** reply threads, attachments, scoped support sessions and auditable temporary grants remain outstanding.
6. **Manual desktop/mobile QA and release certification:** do not infer visual acceptance or a new certified release from CI.

PR #1004 is merged at `4e490100d31a81e93e331dfa8b3da62f23e4a883`; its 15 PR-head checks and all 10 post-merge checks passed. This is engineering evidence only. The latest published exact-SHA certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

## Priority update — 2026-10-10: fulfillment transition guard

1. **Completed:** PR #1000 merged at `aaae36a488cadd72b59ce22d00579438edd1a233`; all 11 reported checks passed on exact PR head `ac69a6240ba1aa4cc2fa09e6a03c5d38153de45c`.
2. **Completed:** regression tests protect approval-before-fulfillment and the two-person control separating payment approval from activation.
3. **Completed:** post-merge checks reviewed: PR #1000 head 11/11 success; PR #999 merge SHA `b928aca46f46d005045e48201cadb3ec8c5d1e0b` 4/4 success.
4. **Next:** implement authoritative room entitlement/lease lifecycle (grant, duration, renewal, expiry, revocation, tenant/order correlation) with durable state and tests before connecting fulfillment to the 3D scene.
5. **Still open:** provider-specific verification/webhooks and replay protection; durable wallet ledger before World Credit; room inventory and lease lifecycle; employee placement and persisted customization-to-scene integration; manual desktop/mobile World QA; support reply/thread/attachment workflows.
6. **Boundary:** green CI does not mean live payment verification, room activation, or new release certification. Latest published exact-SHA certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

## Priority update — 2026-10-10: provider approval guard

1. **Completed:** PR #998 merged at `88fe8472864f41538b7249b8d013f4f73682ed85`; all 11 pre-merge checks passed on exact PR head `cde9c78b64a977251b3c5198d56adf6fed07267e`.
2. **Verify next:** inspect all post-merge check runs on the merge SHA. Pre-merge success does not replace post-merge validation or release certification.
3. **Next implementation slice:** add provider-specific payment verification only with a real adapter/contract, signed webhook validation, replay protection, order/amount/currency matching, and duplicate/failure-event tests. Never treat a customer-submitted transaction reference as proof of payment.
4. **Hard boundary:** gateway/crypto manual approval is blocked until verification exists; manual transfer remains an audited review path. No live payment, settlement, wallet ledger, or room activation is proven. Keep World Credit disabled until durable atomic ledger/balance accounting exists.
5. **Still open:** manual desktop/mobile World QA; room entitlements, lease renewal/expiry, employee placement and customization-to-scene integration; support reply/thread/attachment workflow. Latest certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

# Current Priorities

**Reconciled:** 2026-10-10
**Current release:** `v1.4.17`
**Certified SHA:** `b403c0dcdea579e017738a6fdea138c2b1a2999c`
**AI Employee World PR #983:** merged as `f3f7ad6c169a5e31b1773b4a280af43b49c020c7`; all 17 workflows passed on its exact PR head `a0952cc44444e5c04c4c245653e59227b3a88a82` before merge. This is post-release engineering work and is **NOT release-certified**.
**Production Certification:** v1.4.17 exact-SHA Run `37625345534` / Job `112805570856` — PASS
**W10 Internal Company Dogfood:** Run `37189332690` / Job `111398049109` — PASS
**Current status:** v1.4.17 exact-SHA certified and published / external gates OPEN

## 2026-10-10 current engineering checkpoint

- PR #983 merged the AI Employee World visual slice plus commerce, vendor diagnostics and support escalation status APIs. All 17 automated workflows passed on exact PR head `a0952cc44444e5c04c4c245653e59227b3a88a82` before merge.
- Manual cross-device visual QA, live payment provider/webhook verification, wallet/ledger, room lease/fulfillment automation, persistent 3D customization and support reply threads remain outstanding. Do not infer production readiness from merge/CI.
- The published exact-SHA certified release remains `v1.4.17` at `b403c0dcdea579e017738a6fdea138c2b1a2999c`; PR #983 does not change that certification boundary.

## 2026-10-09 current engineering checkpoint

- Live `main` was resolved from Git metadata to `4492ad2c3d3d0f6c2b91189e37a7614fa5ca1259` after PR #980; this is an engineering head, not a release-certified SHA.
- AI Company World F8 is merged in PR #977 (`7adeacfeca998df9af78be157bb032a9ea0a8dd8`): employee presentation slots are deterministic by immutable employee ID and `departmentId` remains `null` because the tenant-scoped office contract has no authoritative department/team/location assignment.
- PR #978 reconciled the master hand-off after F8; PR #979 reconciled status/priority docs; PR #980 reconciled the productization roadmap. Do not infer organizational assignments from names, roles, work items, runs, or response order.
- Branch protection remains **OPEN** in [Issue #975](https://github.com/ijoolaie/AI-Employee/issues/975); the connected integration cannot apply repository admin settings. Owner/admin action and a test-PR verification are required.
- No new production certification is implied. `v1.4.17` remains certified only at `b403c0dcdea579e017738a6fdea138c2b1a2999c`.

## Immediate release-candidate priorities

1. **DONE:** W16 exact-SHA Production Certification and immutable v1.4.16 release.
2. **DONE:** W10 Internal Company Dogfood on the certified SHA.
3. **DONE:** Reconcile current documentation with the certified v1.4.17 release identity.
4. **DONE:** Exact-SHA Production Certification of v1.4.17 — Run `37625345534` / Job `112805570856` — PASS.
5. **DONE:** Create and verify Git tag `v1.4.17` at exact SHA `b403c0dcdea579e017738a6fdea138c2b1a2999c`.
6. **DONE:** Publish and verify GitHub Release `v1.4.17`.
7. **OPEN:** External production deployment, live-provider validation, security/operations evidence and customer acceptance remain separate gates.

## P0 — Published-release reconciliation

`v1.4.17` is now the latest published exact-SHA certified release.

1. **DONE:** Certified SHA = `b403c0dcdea579e017738a6fdea138c2b1a2999c`.
2. **DONE:** Product Gate failures = 0.
3. **DONE:** Certification evidence generated and uploaded; digest = `sha256:c05d9ba79e135dfb64ffd7aed89e2fd36b1ebcb53f6ef2ddfb865e516b870e3d`.
4. **DONE:** Git tag `v1.4.17` verified against the certified SHA.
5. **DONE:** GitHub Release `v1.4.17` published.
6. **DONE:** Release identity preserved as immutable.
7. **OPEN:** External production deployment and customer acceptance remain unverified.

## P1 — External production evidence



External gates remain intentionally **OPEN — PENDING EXTERNAL EXECUTION** because the project is still being executed locally. They become actionable when an approved external target exists.

1. Establish the approved real production target and capture infrastructure identity.
2. Deploy the latest approved immutable release identity only after an external target is provisioned; the current latest certified release is `v1.4.17` at exact SHA `b403c0dcdea579e017738a6fdea138c2b1a2999c`.
3. Capture deployment, image and migration identity/checksums.
4. Verify production networking, TLS, ingress/egress and secret-manager lifecycle.
5. Validate live providers, billing and integrations where applicable.
6. Establish production SLI/SLO/error-budget measurements and alerts.
7. Execute real backup/restore and measure RPO/RTO.
8. Execute Vendor → Reseller → Customer actor-matrix isolation/RBAC validation.
9. Run authenticated DAST against the deployed target.
10. Complete independent security/penetration review.
11. Rehearse HA/failure recovery and rollback.
12. Execute incident-response and staffed on-call drill.
13. Complete Vendor, then Reseller, then Customer acceptance.
14. Reconcile residual risks and execute the final commercial go-live gate.

### P2 — Governed Workforce semantic runtime evidence

The semantic runtime evidence slice is now **IMPLEMENTED / VALIDATED** by PR #832 and is no longer an open evidence gap.

1. **DONE:** canonical Run-path Workforce role/operation/tool enforcement is implemented after PR #827.
2. **DONE:** generic real-stack Agent WorkItem E2E proves the real Tenant → Agent → WorkItem → Run → Celery → audit path.
3. **DONE:** PR #832 added only E2E-local deterministic tool-call/provider infrastructure; production provider defaults remain unchanged.
4. **DONE:** local real-stack semantic matrix executed successfully through WorkItem → Run → Celery → ToolRegistry → governed market-research handler.
5. **DONE:** matrix covered allowed execution, runtime binding correlation, wrong-role denial, stale-capability denial, approval-required denial, cross-tenant assignment denial and persisted tool.call audit evidence.
6. **DONE:** evidence index reconciled against the merged PR boundary.
7. **NEXT DECISION:** only if this post-certification scope is intentionally selected for release should a new release candidate and fresh exact-SHA certification be created.

Do not add generic wrappers, reclassify unrelated tools, or alter production provider behavior solely to manufacture evidence. Unsupported workforce operations remain intentionally denied until a real tenant-safe semantic handler and explicit binding exist.
### P3 — Target verification and externally discovered engineering scope

- Data retention/lifecycle verification on the real target.
- Usage/quota/cost-control validation on the real target.
- Customer support and operational ownership validation.
- Any concrete engineering defects discovered during external validation.

## Feature-expansion rule

Broad feature expansion remains paused unless one of the following creates a concrete engineering scope:

- customer requirement
- regression
- newly discovered unsupported surface
- external-validation finding
- explicit planned implementation slice backed by current roadmap/evidence

Stage 8/9 and future workforce work should therefore proceed only when the relevant slice is explicitly selected and evidence requirements are clear; workforce role names in architecture/roadmap documents are not evidence of active production capabilities.

## Evidence rules

- CI/internal validation = engineering evidence.
- Exact-SHA certification = release evidence.
- Real deployment = target evidence.
- Provider validation = environment/provider evidence.
- Security testing = security evidence.
- DR/restore rehearsal = resilience evidence.
- Customer acceptance = independent acceptance evidence.
- No evidence transfers automatically across SHAs.
- Documentation cannot substitute for missing operational evidence.
- Never fabricate infrastructure, provider, security, DR or acceptance evidence.

## Current engineering state

Historical checkpoint text below preserves the earlier v1.4.11/v1.4.16 context and should not override the current release identity at the top of this file. The current published and exact-SHA certified release is `v1.4.17` at `b403c0dcdea579e017738a6fdea138c2b1a2999c` (Run `37625345534`, Job `112805570856`). External production evidence remains open because no external target has been verified.



## W10 live-response checkpoint — 2026-10-03

The W10 live sales engagement loop has crossed the real-provider response boundary.

1. **DONE:** governed live SMTP send/provider acceptance — Run `37103195020` / Job `111146601368`.
2. **DONE:** live IMAP mailbox observation and Message-ID correlation.
3. **DONE:** live response ingestion.
4. **DONE:** live response idempotency replay.
5. **DONE:** live attribution `sent=1 delivered=1 responded=1`.
6. **OPEN:** independently verify customer identity/status and qualify the conversation.
7. **OPEN:** execute a governed proposal/pilot/customer-outcome path.
8. **OPEN:** independently verify a payment/revenue event.

Do **not** repeat the live SMTP certification solely to reproduce evidence already captured by Run `37103195020`. Any further live side effect must be explicitly operator-triggered and tied to a new evidence question.

The W10 technical response loop is therefore **VERIFIED**; the business/revenue outcome remains **NOT VERIFIED**.

## W10 customer-outcome checkpoint — 2026-10-05

The previously open W10 items have been split into technical mechanics versus real-world business outcome:

- **DONE:** governed customer/pilot deal state and proposal boundary.
- **DONE:** exact tenant/deal/payment correlation.
- **DONE:** verified payment → BusinessOrder → `WorkforceRevenueEvent` settlement mechanics on PostgreSQL.
- **DONE:** payment-event replay idempotency.
- **OPEN:** independently verify that a real responding party is an actual customer and qualify the conversation.
- **OPEN:** execute an authorized real proposal/pilot/customer-outcome path.
- **OPEN:** independently verify a real payment/revenue event.

The W10 E2E uses deterministic `contract-test` payment evidence only. It must not be described as real customer revenue.


## 2026-10-06 roadmap/evidence reconciliation

- Current main is `b403c0dcdea579e017738a6fdea138c2b1a2999c` (PR #955 merge).
- PR #955 exact-head validation passed before merge; GitHub currently reports no post-merge workflow runs/statuses for the merge SHA, so the merge SHA is **NOT post-merge verified**.
- W17, W18, W19, W20, W21, W22 and W23 implementation/evidence gates are closed at their documented boundaries.
- W9 QA & DevOps is **already VERIFIED on the real stack**: final Run `36891616509`, Job `110468909696`, verification commit `5887c26c727fd2681cc1dd71fc17f0a475c9e80a`. Therefore W9 must not be treated as an unimplemented next slice.
- The roadmap W9→W10 sequence remains historically correct: W9 evidence is closed; W10 is the business-validation phase. W10 technical mechanics are now real-stack verified, while real customer qualification, real customer acceptance and realized external revenue remain open.
- External/live work remains intentionally deferred to the final external-validation phase.
- Immediate engineering priority: hardening/reconciliation, not duplicate W9 implementation.


## 2026-10-08 Product Experience Decision — Local-First AI Company World

The next product-design/engineering frontier is no longer additional backend feature expansion. The product must convert the existing governed platform into a clear, attractive and commercially understandable AI Company experience.

### New product direction

1. Keep Management Mode as the conventional SaaS operating surface.
2. Add World Mode as an explorable AI Company HQ over the same authoritative backend state.
3. Use the mobile isometric office/tycoon reference as a visual and interaction benchmark, not as a source-code or formula specification.
4. Make desktop and mobile first-class through one World Engine with different input adapters.
5. Tie progression to real AI Employees, WorkItems, customers, conversations, orders, revenue, usage and capabilities.
6. Do not introduce a fake game economy, fake business activity or permission bypass through game mechanics.

### Canonical specification

`docs/blueprint/AI_COMPANY_WORLD_GAMEPLAY_SPEC.md` is the canonical product/gameplay specification for this direction.

### Immediate engineering order

- World Foundation
- Real Company projections
- Business outcome loop
- Company progression/capabilities
- Living World
- Mobile parity
- Polish/performance

### Execution boundary

The project remains local-first for this work. External production is intentionally not the current execution target. Interactive World Mode is a future implementation slice and must not be represented as implemented/certified until code and evidence exist.

## P4 — AI Company World F0-F7 local product track

**Status on main:** F0-F7 are merged by PR #963 at `ceefce8f43dd2479972f3c0c1629d72ebdef74e5`. This is engineering evidence, not a new production certification.

1. **DONE:** F0 dual-mode shell and `/world` route.
2. **DONE:** F1 isometric renderer foundation, camera, desktop/mobile input, pinch zoom and camera controls.
3. **DONE:** F2 authoritative employee projection from `/customer-dashboard/office`.
4. **DONE:** F3 employee interaction and World → Employee Management bridge.
5. **DONE:** F4 recorded business outcome loop via `/analytics/roi`.
6. **DONE:** F5 authoritative HQ tier/capacity progression presentation.
7. **DONE:** F6 live state refresh and source-freshness visibility.
8. **DONE:** F7 responsive/accessibility/presentation polish and component-boundary refactor.
9. **DONE:** PR #963 passed its required CI/security/infrastructure checks before merge.
10. **OPEN:** A local real-stack validation should be rerun for any future runtime-affecting World change; it is not retroactively implied by the merge.
11. **OPEN:** PixiJS dependency integration remains a renderer-specific follow-up. It must be introduced only with a regenerated and validated lockfile, not by hand-editing dependency metadata.

Canonical implementation record: `docs/current/AI_COMPANY_WORLD_F0_F7_IMPLEMENTATION.md`.


## 2026-10-10 follow-up priorities — dependency PR and World QA

1. **P0 / BLOCKED — PR #984:** fix the unintended Tailwind v4 lockfile resolution while retaining the `source-map-js@1.2.2` security update. The inspected head `5287581895464c2942dc4ae4b3f21949e51322a7` has CodeQL PASS but CI, Production Infrastructure, HA Recovery and Ephemeral DAST FAIL. Do not merge until a corrected exact head passes required checks.
2. **P1 / OPEN — World manual QA:** exercise desktop and mobile viewport, keyboard and touch controls, room interaction, employee selection, customization panel, responsive layout and accessibility/console errors. Record device/browser, steps, expected/actual result and evidence. Automated CI is not a substitute for this.
3. **P1 / OPEN — commerce completeness:** implement and validate real provider verification/webhooks, wallet ledger and idempotency, lease expiry/renewal and fulfillment, durable customization-to-3D-scene integration, and remaining support reply/thread/attachment workflows only as separate reviewable slices.
4. **P2 / OPEN — release and external evidence:** do not claim production deployment or new release certification from PR merges or CI. Keep the exact certified release at `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c` until a new exact-SHA certification is performed.

The dependency PR's security update is desirable, but its current lockfile/build regression blocks merge. Keep the existing Tailwind v3 configuration coherent unless a separately scoped v4 migration updates package metadata, PostCSS configuration, Tailwind config/content scanning, and tests together.


## PR #984 correction update — 2026-10-10

- **FIX PUSHED / VALIDATION PENDING:** commit `de9dabe66a0916ab2b2d8644cd0ef27d3eed0890` restores a lockfile coherent with Tailwind v3 while updating only `source-map-js` to 1.2.2. Tailwind 3.4.19 and `postcss-selector-parser` 6.1.4 are retained.
- The prior failures were for `5287581895464c2942dc4ae4b3f21949e51322a7`; they are historical evidence, not the result for the corrected head.
- Next: inspect all five required workflow outcomes for `de9dabe66a0916ab2b2d8644cd0ef27d3eed0890`. Do not merge until CI, CodeQL, infrastructure, HA recovery and DAST pass on this exact SHA.


## PR #984 latest correction — 2026-10-10

- **CORRECTION PUSHED / VALIDATION PENDING:** CI showed that the earlier lockfile-only correction was insufficient because the Dependabot branch also changed `frontend/package.json` to Tailwind v4. Commit `072e0c077ad18b7cb2afea1c50b8b68aa99be857` restores the manifest to `tailwindcss: ^3.4.16` so it matches the corrected lockfile and existing v3 PostCSS/config setup.
- Current lockfile retains Tailwind 3.4.19 and `postcss-selector-parser` 6.1.4 while upgrading `source-map-js` to 1.2.2.
- Re-check CI, CodeQL, infrastructure, HA recovery and DAST on exact head `072e0c077ad18b7cb2afea1c50b8b68aa99be857`. Earlier failures apply to superseded heads; do not merge until the latest required checks are green.


## Dependency PR #984 — completed 2026-10-10

- **MERGED:** `source-map-js` 1.2.2 security update; Tailwind v3 configuration retained. PR #984: https://github.com/ijoolaie/AI-Employee/pull/984
- All five required workflows passed on corrected PR head `072e0c077ad18b7cb2afea1c50b8b68aa99be857` before merge. Merge commit: `36817a54475051ac42a7a445b56a3245845dbfe8`.
- Remaining priorities are World desktop/mobile manual QA, validating payment provider/webhook behavior, ledger/idempotency, entitlement/lease integration, support workflow completion and separate release certification.


## Priority update — 2026-10-10: World commerce UI

1. **Completed:** PR #986 merged as `c0a2b063012263114bd195b68612a423610474d3`; catalogue-backed room offer supports IRR/USD/USDT selection and only displays server-configured prices.
2. **Next implementation slice:** connect the offer to the existing tenant-scoped order-create API only after verifying its request/response contract and catalogue provider/method options. Require idempotency and rely on the server to compute the amount; do not accept client prices.
3. **Hard boundaries:** do not enable World Credit until a durable wallet ledger/replay-safe balance accounting exists. Do not present gateway/crypto as verified without provider-specific adapters, webhook/signature verification, replay protection and USDT network policy.
4. **Fulfillment:** approved entitlements still need room inventory/lease duration, renewal/expiry, employee placement and persistent customization-to-scene integration.
5. **Acceptance:** manual desktop/mobile World QA and production certification remain separate open gates.


### Catalogue configuration dependency found during follow-up review

- The World commerce migration creates the catalogue table but does not seed a paid room item, and the inspected API currently exposes catalogue reads but no catalogue create/update endpoint.
- Therefore the next safe slice is **platform-admin catalogue configuration** (server-side validation of prices and allowed provider/method combinations), or an explicitly approved seed/configuration process. Do not fabricate production prices, provider names, payment methods or a USDT network.
- Only after a real catalogue entry is configured should the customer order-creation UI be connected to `POST /world-commerce/orders` with an idempotency key; server-side amount calculation remains authoritative.


### Platform-admin catalogue configuration — merged

- PR #988: https://github.com/ijoolaie/AI-Employee/pull/988
- Squash merge commit: `e8239e563aef2904fc26fe617e3e3f470819c941`.
- Exact PR head `2c7941b14940660285e8d53098abfe4aeba7f7b2`: all 16 reported checks passed.
- Platform-admin-only catalogue list/create/replace endpoints validate item codes/types, IRR/USD/USDT options, positive decimal prices, configured provider/method choices, and free-versus-paid consistency. Mutations are audited.
- Provider names/methods remain configuration labels, not proof of live payment integration.

### Customer room order creation — merged

- PR #989: https://github.com/ijoolaie/AI-Employee/pull/989
- Squash merge commit: `74224ef253a1bb3d990347e34e41dbe31827b97d`; exact PR head `8e538976163aae3bffc5ef88067a2e08987ca673` passed all 8 reported checks.
- `WorldRoomOfferPanel` now sends item code, currency, configured payment method/provider and a stable idempotency key to `POST /world-commerce/orders`. It never submits the amount.
- Backend contract review confirms server-owned pricing and per-item/currency provider-method allowlists, plus tenant-scoped idempotency conflict protection. World Credit is rejected until a wallet ledger exists.
- Order creation is not payment, payment verification or room activation.

### Next priorities

1. **P1 / OPEN — World manual QA:** desktop and mobile viewports, keyboard/touch input, room interaction, employee selection, customization panel, responsive layout, accessibility and console errors. Record browser/device, steps and evidence.
2. **P1 / OPEN — payment trust boundary:** provider-specific gateway/crypto adapters, signed webhook validation, replay protection and explicit USDT network policy. Do not treat provider labels or manually submitted references as verified payments.
3. **P1 / OPEN — durable financial/fulfillment model:** wallet ledger and replay-safe atomic balance mutations before World Credit; entitlement-backed room inventory, lease duration/renewal/expiry, employee placement and persistent customization-to-scene integration.
4. **P2 / OPEN — support and release:** support reply/thread/attachment workflows; review post-merge CI on merge SHA `74224ef253a1bb3d990347e34e41dbe31827b97d`; keep production deployment and release certification separate from PR checks. Latest certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.


## Priority update — 2026-10-10: room offer E2E coverage

1. **Completed:** PR #992 merged at `2e8531a4495cf80ee32994d23e965c67afea6f0a`. The Playwright test covers locked-room approach, offer dialog, currency-specific catalogue pricing, and idempotent order submission with no client amount.
2. **Verify next:** wait for and inspect all post-merge checks on the merge commit; do not infer production readiness from pre-merge CI alone.
3. **Next implementation slice:** use the E2E contract as a baseline, then add provider-specific payment lifecycle tests only alongside actual adapters, signature verification, replay protection, and failure/duplicate-webhook cases.
4. **Hard boundary:** the current browser test mocks commerce APIs. No live payment, settlement, wallet ledger, or room activation is proven. Do not enable World Credit until durable atomic ledger/balance accounting exists.
5. **Manual acceptance remains open:** desktop and mobile movement/interactions, accessibility, responsiveness, and actual scene integration of room/employee entitlements.


## Priority update — 2026-10-10: order idempotency service tests

1. **Completed:** PR #994 merged at `682ee6d13173673ec4ad06dea36b6d7a6750f7a7` after all 11 pre-merge checks passed on exact head `18a3b395da634e32a4d68bb3d79ee6dfd9378a27`.
2. **Verify next:** inspect post-merge checks on the merge commit; do not infer release certification from the merge or pre-merge CI.
3. **Next implementation slice:** add provider lifecycle tests only with real provider adapters, signed webhook validation, replay protection, and duplicate/failure cases.
4. **Hard boundary:** current tests cover server pricing and idempotent order service behavior, not live payment, settlement, wallet ledger, or room activation. Do not enable World Credit until durable atomic ledger/balance accounting exists.
5. **Still open:** manual desktop/mobile World QA; room entitlements, lease renewal/expiry, employee placement and customization-to-scene integration; support reply/thread/attachment workflow; production release certification remains separate.


## World commerce payment-claim boundary — 2026-10-10 (PR #996)

- PR [#996](https://github.com/ijoolaie/AI-Employee/pull/996) merged at `f92cadcc593fea3caa464c8dd9012e78390c20e8` after all 11 reported checks passed on exact PR head `9617afab06a936cdfc47575d86e306a714305e11`.
- Added service-level tests proving that a buyer-submitted provider reference is an unverified claim: it moves the order only to `payment_submitted`, records the event, and does not approve payment or activate fulfillment. A non-buyer is forbidden from submitting a reference for the order.
- This is trust-boundary test coverage only. No live provider adapter, signed webhook, settlement proof, wallet ledger, or room activation is added or verified.
- PR #994's post-merge checks were also reviewed: all 10 reported checks passed on merge SHA `682ee6d13173673ec4ad06dea36b6d7a6750f7a7`. PR #995 reconciled the preceding checkpoint.
- Next: add provider confirmation only alongside a real provider-specific contract, signature validation, replay protection, amount/currency/order matching, and failure/duplicate-event tests. Keep World Credit disabled until durable atomic ledger accounting exists.
- Still open: manual desktop/mobile World QA; lease/entitlement expiry and fulfillment; employee placement and persistent customization-to-scene integration; support reply/thread/attachment workflows.
- Release boundary unchanged: latest published exact-SHA certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`. CI and merge evidence do not certify production readiness or activate real payments.


## Priority update — 2026-10-10: fulfillment transition guard

1. **Completed:** PR #1000 merged at `aaae36a488cadd72b59ce22d00579438edd1a233`; all 11 checks passed on exact PR head `ac69a6240ba1aa4cc2fa09e6a03c5d38153de45c` before merge.
2. **Verify next:** review all post-merge checks on the merge SHA. The initial post-merge snapshot had checks still in progress; merge is not the same as post-merge verification.
3. **Next implementation priority:** entitlement-backed room fulfillment: define room inventory and lease duration, renewal/expiry semantics, persist entitlements, and enforce activation only from an approved order. Keep transitions auditable and tenant-scoped.
4. **Still open:** live provider adapters and signed/replay-safe webhook verification; amount/currency/order matching; durable atomic wallet ledger before World Credit; employee placement and customization persistence into the 3D scene; manual desktop/mobile accessibility and interaction QA; support reply/thread/attachment workflow.
5. **Hard boundary:** PR #1000 adds tests for existing state/approver guards only. It does not implement lease/entitlement fulfillment or prove live payments. Latest published exact-SHA certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.


## Priority update — 2026-10-10: room lease expiry (PR #1002)

1. **Completed on main:** PR #1002 merged as `14bff7bebdd2568e4e16e6b0ecf141111562ca26`; exact PR head `7918b75dddb370d13d6f637008186b79e8af51f1` passed 20/20 pre-merge checks.
2. **Immediate verification:** post-merge checks on the merge SHA were 2/10 success and 8 pending/in progress at last observation; inspect again before considering post-merge validation complete.
3. **Lease behavior now implemented:** paid room catalogue entries require server-configured `lease_duration_days` (1–3650 days); fulfillment snapshots `expires_at`; expired or legacy NULL-expiry room entitlements fail closed for access; expired entitlements can be reissued through a new approved order. Configure existing paid room catalogue rows before trying to fulfill them.
4. **Next implementation priority:** close the real-payment trust boundary only with a selected provider contract, server-side signature/status verification, replay protection, and amount/currency/order matching. Keep gateway/crypto approval blocked until verification exists. Keep World Credit disabled until an append-only durable ledger and atomic replay-safe debit exist.
5. **Still open:** room inventory/employee placement; customization persistence and application to the 3D scene; automated renewal/expiry messaging and self-service renewal; support reply/thread/attachment workflow; manual desktop/mobile accessibility and interaction QA.
6. **Hard boundary:** no real payment verification, settlement, wallet ledger or production deployment is established by PR #1002. Latest published exact-SHA certified release remains `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.


## Priority update — 2026-10-10: tenant-scoped support message threads (PR #1031)

1. **Merged:** PR [#1031](https://github.com/ijoolaie/AI-Employee/pull/1031) squash-merged to `main` as `fce3bcb97ebedfa697e95a0d36e665c6af1690cf`. All 18 reported checks passed on exact PR head `160c02eb86331d620e07d4b8ab84d1d19a1d6e80`, including backend/frontend, CodeQL, DAST, architecture, recovery, infrastructure, tenant hierarchy/RBAC, and W18/W20/W21/W22 real-stack checks.
2. **Post-merge verification:** checks on merge SHA `fce3bcb97ebedfa697e95a0d36e665c6af1690cf` were still in progress at this documentation checkpoint; inspect their final outcomes before treating post-merge validation as complete.
3. **Delivered:** append-only support message storage and migration; bounded thread reads (latest 200, returned chronologically); customer/reseller/vendor reply endpoints; ticket-participant tenant isolation with 404 for foreign tickets; audit events without message bodies; replies blocked on resolved tickets; regression tests.
4. **Next implementation slice:** securely attach existing tenant-owned uploaded files to support messages. Reuse existing upload policy and storage abstractions, but add ticket-participant-authorized download access; never expose raw storage keys or public URLs. Enforce active-file ownership at attachment time, a small per-message attachment limit, and tests for cross-tenant access, deleted files, unsupported types/oversize uploads, and unauthorized downloads.
5. **Still open:** support frontend workflow, secure attachment workflow, manual desktop/mobile World QA, payment provider verification and signed/replay-safe webhooks, World Credit ledger, and durable room/employee scene integration. Release certification remains separate; latest published certified release is still `v1.4.17` / `b403c0dcdea579e017738a6fdea138c2b1a2999c`.


## Execution progress accounting — agent-actionable scope (2026-10-13)

For day-to-day execution, report **48% agent-actionable progress** across A0–A2: (A0 100% + A1 30% + A2 15%) / 3 = 48.3%, rounded to 48%. A3 commercial pilot/real customer receipts and A4 operational autonomy/reliability baselines are excluded from this actionable denominator because they require real external customers/providers/operational data not available to repository analysis alone. They remain open and are not considered passed or completed. Full-scope context remains **29%** across A0–A4. Keep both figures visible to avoid implying that exclusion means completion.

Immediate repo/CI-actionable sequence: (1) inspect exact current-main SHA and latest workflow/PR evidence; (2) validate W8 Customer Success alongside W9 QA/DevOps and W23 Customer Success scripts/fixtures, and explicitly identify assertions that still only prove fixture behavior; (3) repair/extend the smallest missing role-level positive and negative tests; (4) run available local tests and request/observe exact-SHA GitHub CI evidence; (5) update the role-by-role evidence matrix and handoff. Defer live-provider credentials, external deployment, real customer pilot, actual receipts/costs, and customer sign-off to an explicitly listed external acceptance queue.


## W8 trigger coverage follow-up — 2026-10-13

[PR #1086](https://github.com/ijoolaie/AI-Employee/pull/1086) aligns W8 Customer Success `push` and `pull_request` path filters with its actual runtime dependencies. Current exact head: `16051f3bf03a626fccd9c452484ad9c5cdd3e4f4`. GitHub currently reports W8 run [38384054138](https://github.com/ijoolaie/AI-Employee/actions/runs/38384054138) as pending with no jobs returned yet; CodeQL [38384054092](https://github.com/ijoolaie/AI-Employee/actions/runs/38384054092) is in progress. This is **not yet a pass**; do not merge until exact-head results finish and the branch is confirmed mergeable. W8/W9/W23 are fixture-backed real-stack checks and deliberately assert `provider_execution=not_configured`; external provider execution remains outside proven scope.


## W10 trigger parity — 2026-10-13

[PR #1087](https://github.com/ijoolaie/AI-Employee/pull/1087) makes the W10 dogfood workflow's `pull_request` paths exactly match its 28 `push` paths (static comparison PASS). Exact head: `3aea69f297fdd3c215f6d592ebac38ace6c7156d`; W10 real-stack [38384295412](https://github.com/ijoolaie/AI-Employee/actions/runs/38384295412) and CodeQL [38384295452](https://github.com/ijoolaie/AI-Employee/actions/runs/38384295452) are in progress. The test stack uses synthetic payment fixtures and an SMTP sink, so this does not prove real receipts or external customer delivery. Hold merge until exact-head checks finish.


## Latest W8/W10 trigger checkpoint — 2026-10-13

- W8 dependency trigger PR [#1086](https://github.com/ijoolaie/AI-Employee/pull/1086) merged as `65bf5e6ba5faa376526f168b8a66670c1050ff6a`. Exact-head W8 real-stack run [38384054138](https://github.com/ijoolaie/AI-Employee/actions/runs/38384054138) and CodeQL [38384054092](https://github.com/ijoolaie/AI-Employee/actions/runs/38384054092) passed. No post-merge run was returned for the merge SHA; do not infer post-merge success.
- W10 path-parity PR [#1087](https://github.com/ijoolaie/AI-Employee/pull/1087), head `3aea69f297fdd3c215f6d592ebac38ace6c7156d`: static path-list parity and CodeQL [38384295452](https://github.com/ijoolaie/AI-Employee/actions/runs/38384295452) passed; W10 real-stack [38384295412](https://github.com/ijoolaie/AI-Employee/actions/runs/38384295412) remains in progress. Hold merge until it completes and mergeability is confirmed.
- Neither change advances role capability acceptance by itself. Actionable progress remains 48%; full-scope progress remains 29%.


## W10 trigger PR result — 2026-10-13

[PR #1087](https://github.com/ijoolaie/AI-Employee/pull/1087) merged as `2599944c515f464747f8cd00cdbd2e865d9bce09` from exact head `3aea69f297fdd3c215f6d592ebac38ace6c7156d`. The 28 `push` and `pull_request` paths matched; exact-head W10 real-stack [38384295412](https://github.com/ijoolaie/AI-Employee/actions/runs/38384295412) and CodeQL [38384295452](https://github.com/ijoolaie/AI-Employee/actions/runs/38384295452) passed. No post-merge runs were returned for the merge SHA, so post-merge verification remains unconfirmed. Keep external delivery/real-revenue acceptance open; these checks used synthetic providers and SMTP sink fixtures.


## Trigger-parity batch complete — 2026-10-13

Merged trigger fixes: [#1086](https://github.com/ijoolaie/AI-Employee/pull/1086) W8; [#1087](https://github.com/ijoolaie/AI-Employee/pull/1087) W10 dogfood; [#1088](https://github.com/ijoolaie/AI-Employee/pull/1088) W2/W7/W18; [#1089](https://github.com/ijoolaie/AI-Employee/pull/1089) W20/W22/W10 customer outcome. All exact-head E2E and CodeQL checks listed in CURRENT_STATUS passed. Post-merge runs were not returned for the merge SHAs, so do not infer post-merge success. A static audit found W21 has no `push` trigger; inspect its intent before changing it. Next repo-actionable step: verify remaining workflow event intent and add negative governance tests for denied permission/stale approval/replay where not already covered. Progress stays 48% actionable / 29% full-scope; trigger fixes alone do not increase role acceptance.


## Workforce E2E trigger audit — checkpoint complete (2026-10-13)

[PR #1090](https://github.com/ijoolaie/AI-Employee/pull/1090) merged as `880d46cff762e57cdbda97f95c3347e6f0c071b9`; W21 real-stack [38385311942](https://github.com/ijoolaie/AI-Employee/actions/runs/38385311942) and CodeQL [38385312104](https://github.com/ijoolaie/AI-Employee/actions/runs/38385312104) passed on the exact PR head. W21 now has a `push` trigger as well as manual and PR triggers. The workflow-run connector did not return post-merge runs, so post-merge success is not asserted.

Trigger gaps fixed in this audit batch: W2, W7, W8, W10 dogfood, W10 Customer Outcome, W18, W20, W21, W22, plus the prior W9/W23 alignment. Next actionable stage is the role-level runtime/negative-test audit (permission denial, stale/mismatched approval, duplicate/replay, tenant isolation, failure/recovery). External live provider, customer pilot, actual receipt/cost, and customer-operated production checks remain excluded from actionable progress and open. Progress remains 48% actionable / 29% full-scope.


## Role-audit continuation — 2026-10-13

1. [PR #1091](https://github.com/ijoolaie/AI-Employee/pull/1091) merged as `651116bb1a19a93fd4008e93d7e437e42884c443` after exact-head CI, semantic E2E, W21, CodeQL, Architecture Guard, infrastructure, HA recovery and DAST passed. It covers exact approval arguments, changed-argument rejection and ambiguous duplicate matches. Post-merge workflow runs were not returned; do not claim post-merge validation.
2. Role audit identified intentionally unbound operations: Marketing `analyze_campaign_performance` and Trader `stage_order_for_review`. They remain blocked rather than being mapped to approximate tools. [PR #1092](https://github.com/ijoolaie/AI-Employee/pull/1092) adds explicit fail-closed regression tests; exact-head checks are pending.
3. Next after #1092: continue registry-derived audit of all 12 catalog roles and check tenant isolation, denied permissions, stale approvals, replay, provider failure and persisted outputs per role.

Progress: 48% agent-actionable A0–A2; 29% full-scope A0–A4. No increase until a defined role/workflow acceptance criterion is newly satisfied.

## Next priority after PR #1093 (2026-10-13)

1. Continue A1 with negative-path runtime tests: tenant isolation, permission-denied cases, stale/mismatched approval, replay/idempotency, provider timeout/failure and persisted audit/output inspection.
2. Continue A2 by choosing the smallest reproducible end-to-end workflow with explicit evidence of persisted output and independently verified target outcome.
3. Keep known unbound Marketing `analyze_campaign_performance` and Trader `stage_order_for_review` non-executable until their real domain/service and explicit reviewed Tool Registry binding exist.
4. Treat PR [#1093](https://github.com/ijoolaie/AI-Employee/pull/1093), merge `50fc153492a1b5fbe810eb7f25ebd7e1c042dce3`, as a catalog-to-registry consistency guard only. Its eight exact-head workflow groups passed; do not describe this as proof of all role executions or live provider behavior.
5. Keep A3/A4 external acceptance gates visible but outside the agent-actionable progress denominator.

Progress unchanged: A0 100%, A1 30%, A2 15%, A3 0%, A4 0%; actionable 48%, full-scope 29%.

## Next priority after PR #1094 (2026-10-13)

1. Add runtime governance negative-path tests for tenant/agent mismatch and permission denial; the current #1094 test only asserts tenant and agent predicates are present and that a missing tenant-scoped result is denied.
2. Cover stale/mismatched approval and replay/idempotency paths; inspect persisted audit/output evidence and provider failure behavior.
3. Build a minimal reproducible end-to-end workflow with a persisted output and an independently checked target result.
4. Keep the known unbound Marketing campaign-attribution and Trader order-staging operations non-executable.
5. PR [#1094](https://github.com/ijoolaie/AI-Employee/pull/1094) merged as `d2fbd94de07ba49aaff1b44bedac2a99abe8325b`; all eight exact-head workflow groups passed. This is a scoped unit test, not full tenant-isolation proof.

Progress unchanged: A0 100%, A1 30%, A2 15%, A3 0%, A4 0%; actionable 48%, full-scope 29%.


## PR #1095 merged — Outbox exception crosses nested savepoint (2026-10-13)

- PR [#1095](https://github.com/ijoolaie/AI-Employee/pull/1095) squash-merged as `343aeb2a963768da1d70b02c0c854d7105dc7920` from exact tested head `fd558bf9a8d5db64e9d85db8a944eee40494e416`.
- All eight exact-head workflow groups passed: [CI 38403175273](https://github.com/ijoolaie/AI-Employee/actions/runs/38403175273), [Architecture Guard 38403175276](https://github.com/ijoolaie/AI-Employee/actions/runs/38403175276), [W21 E2E 38403175220](https://github.com/ijoolaie/AI-Employee/actions/runs/38403175220), [Workforce Semantic Real-Stack E2E 38403175456](https://github.com/ijoolaie/AI-Employee/actions/runs/38403175456), [CodeQL 38403175244](https://github.com/ijoolaie/AI-Employee/actions/runs/38403175244), [Ephemeral DAST 38403175405](https://github.com/ijoolaie/AI-Employee/actions/runs/38403175405), [HA Failure Recovery 38403175395](https://github.com/ijoolaie/AI-Employee/actions/runs/38403175395), and [Production Infrastructure Validation 38403175356](https://github.com/ijoolaie/AI-Employee/actions/runs/38403175356).
- The unit test now asserts that the outbox enqueue `RuntimeError` exits the nested savepoint context exceptionally. This checks exception propagation at the context-manager boundary only; it is not database-backed proof that a persisted Run is rolled back.
- Completed by PR #1096: added a PostgreSQL-backed regression test proving the Run row is absent after outbox enqueue failure both in the active session after savepoint exit and in a fresh session after the outer transaction commits. This closes the narrow persisted-Run rollback evidence gap only; it does not prove provider behavior, the full workflow, or production/customer delivery.
- Progress unchanged: A0 100%, A1 30%, A2 15%, A3 0%, A4 0%; 48% actionable (A0–A2), 29% full-scope (A0–A4).


## PR #1096 — PostgreSQL Run rollback evidence (2026-10-13)

- PR: https://github.com/ijoolaie/AI-Employee/pull/1096 — merged by squash as `94cf861d0efc637cdb75b3fb2924bb782aed2852`.
- Exact tested head: `7afb3f84855432c27aeb3970f4fa164526e5b30e`.
- PostgreSQL regression test: `backend/tests/test_agent_execution_adapter_postgres.py`; inserts and flushes a real Run, forces `outbox_service.enqueue` to raise, then checks the Run is absent in the current session and a fresh session after commit.
- All eight exact-head workflow runs succeeded: - CI: 38406235810
- Architecture Guard: 38406236293
- W21 AI Business Network E2E: 38406235908
- Workforce Semantic Real-Stack E2E: 38406236565
- CodeQL: 38406235816
- Ephemeral DAST: 38406235714
- HA Failure Recovery: 38406235452
- Production Infrastructure Validation: 38406236606.
- Evidence boundary: this validates rollback for this Run/outbox savepoint path only. It does not prove all 12 organizational roles end-to-end, external provider integration, complete tenant isolation, production deployment, or customer delivery.
- Progress remains A0 100%, A1 30%, A2 15%, A3 0%, A4 0%; actionable progress 48% (A0–A2), full-scope progress 29% (A0–A4).


## PR #1097 — Internal Manager runtime identity guards (2026-10-13)

- PR: https://github.com/ijoolaie/AI-Employee/pull/1097 — squash merged as `c96863ed78256976fb3527863bdd6bcb9607a04c`.
- Exact tested head: `19389b1e3e6112a14b80446a2b8bd673f00f6dea`.
- Added two negative-path tests in `backend/tests/unit/test_workforce_runtime_governance.py`: a runtime tenant identity mismatch must fail before delegation is consulted, and a missing durable Run identity must fail before delegation is consulted.
- All eight exact-head workflow runs succeeded: CI [38411249309](https://github.com/ijoolaie/AI-Employee/actions/runs/38411249309), Workforce Semantic Real-Stack E2E [38411249282](https://github.com/ijoolaie/AI-Employee/actions/runs/38411249282), W21 AI Business Network E2E [38411250480](https://github.com/ijoolaie/AI-Employee/actions/runs/38411250480), Architecture Guard [38411250745](https://github.com/ijoolaie/AI-Employee/actions/runs/38411250745), CodeQL [38411249211](https://github.com/ijoolaie/AI-Employee/actions/runs/38411249211), Ephemeral DAST [38411248787](https://github.com/ijoolaie/AI-Employee/actions/runs/38411248787), HA Failure Recovery [38411249276](https://github.com/ijoolaie/AI-Employee/actions/runs/38411249276), Production Infrastructure Validation [38411250483](https://github.com/ijoolaie/AI-Employee/actions/runs/38411250483).
- Evidence boundary: these tests validate two Internal Manager rejection paths only. They do not establish complete workforce end-to-end execution, provider integration, comprehensive tenant isolation, or production/customer delivery.
- Progress remains A0 100%, A1 30%, A2 15%, A3 0%, A4 0%; actionable progress 48% (A0–A2), full-scope progress 29% (A0–A4).

## PR #1098 — Internal Manager runtime Agent identity mismatch (merged 2026-10-13)
- PR: https://github.com/ijoolaie/AI-Employee/pull/1098
- Merge commit: `48fd604807e8fe977d5f078168af94bfa514de15`; tested head: `c0fc2ab5bad778faf61b206806d22fc0f7fc5d39`.
- Added `test_internal_manager_rejects_runtime_agent_identity_mismatch`: tenant identity matches but runtime Agent ID differs; the test asserts rejection occurs before delegation is checked.
- All 8 exact-head workflows passed: [CI](https://github.com/ijoolaie/AI-Employee/actions/runs/38413426560), [Architecture Guard](https://github.com/ijoolaie/AI-Employee/actions/runs/38413425754), [W21 E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38413426260), [Workforce Semantic Real-Stack E2E](https://github.com/ijoolaie/AI-Employee/actions/runs/38413426095), [CodeQL](https://github.com/ijoolaie/AI-Employee/actions/runs/38413425255), [Ephemeral DAST](https://github.com/ijoolaie/AI-Employee/actions/runs/38413425622), [HA Failure Recovery](https://github.com/ijoolaie/AI-Employee/actions/runs/38413425313), [Production Infrastructure Validation](https://github.com/ijoolaie/AI-Employee/actions/runs/38413425286).
- Evidence boundary: this adds one negative-path governance test. It does not demonstrate all 12 roles executing end-to-end, complete tenant isolation, provider-backed work, or commercial readiness. Do not increase project progress based on this test-only PR.
- Progress unchanged: A0 100%, A1 30%, A2 15%, A3 0%, A4 0%; actionable progress 48% (A0–A2), full-scope progress 29% (A0–A4).

## PR #1099 — workforce catalog reconciliation and next execution-proof boundary (2026-10-13)
- PR: https://github.com/ijoolaie/AI-Employee/pull/1099; merge commit: `c9107517825f8ac597e7563c664701dad03c5f77`.
- Corrected `docs/blueprint/AI_WORKFORCE_IMPLEMENTATION_ROADMAP.md`: the current first-party workforce role catalog has 12 roles, not 9; SEO & Growth, Customer Success, and QA & DevOps are catalog entries, but catalog presence is not proof of end-to-end execution.
- Existing W3 real-stack script `backend/scripts/e2e_workforce_w3_content_creative_verify.py` exercises Content Producer and Graphic Designer via `AgentExecutionAdapter.execute_tool`, validates durable tenant-scoped artifacts and provider boundaries. Evidence boundary: it manually creates pending Runs and directly invokes the adapter; it does not prove the full WorkItem assignment → dispatch → queued Run worker lifecycle for Content Producer.
- Existing `backend/scripts/e2e_workforce_semantic_verify.py` proves the WorkItem → dispatch → Run worker path for market research (trader fixture) plus wrong-role/stale-capability/cross-tenant denials. Next product proof should connect that full lifecycle to Content Producer's `workforce_produce_article`, and verify persisted artifact/provenance and audit evidence from the completed Run. Avoid duplicating the existing W3 direct-adapter test.
- PR #1099 was documentation-only; CodeQL passed on its exact head before merge. No runtime capability was added by this PR.
- Progress unchanged: A0 100%, A1 30%, A2 15%, A3 0%, A4 0%; actionable progress 48%, full-scope progress 29%.


## PR #1100 — Content Producer full WorkItem lifecycle proof (2026-10-13)

- PR #1100: https://github.com/ijoolaie/AI-Employee/pull/1100 merged as `368817ee08ad684a966a3ba66ef0b3c0454d63bf`; tested exact head `97513a2b33be49f92dd5dc9e20cac72ee5a4c2ea`.
- The deterministic real-stack Workforce E2E now provisions a governed `ai_content_producer`, licenses `workforce_produce_article`, then exercises WorkItem assignment → dispatch → outbox/queued Run → Celery worker → successful Run. It verifies the tool-call audit record, active AgentRuntimeBinding, persisted tenant-scoped content draft, provenance tenant ID, `provider_execution=not_required`, and `approval_status=not_required` for draft creation.
- Exact-head checks passed: CI [38420287061](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287061), Workforce Semantic Real-Stack E2E [38420287169](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287169), CodeQL [38420287110](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287110), Architecture Guard [38420287118](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287118), W21 E2E [38420287177](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287177), HA Recovery [38420287254](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287254), Runtime Isolation/RBAC [38420287073](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287073), Production Infrastructure [38420287111](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287111), Production Observability [38420287163](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287163), Rollback & Alerting [38420287123](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287123), and Ephemeral DAST [38420287154](https://github.com/ijoolaie/AI-Employee/actions/runs/38420287154).
- One initial E2E attempt failed because the test filtered storage keys using the wrong filename prefix; the storage abstraction prepends a generated UUID. The assertion was corrected to match the actual tenant-scoped key shape, and the rerun passed.
- Scope boundary: this is a deterministic local-provider certification for one draft-generation operation. It does not prove a production LLM/provider, external publication, all Content Producer operations, or all 12 workforce roles. W3 direct-adapter evidence remains distinct from this full WorkItem lifecycle evidence.
- Next runtime target: extend the same lifecycle proof to Graphic Designer's `workforce_create_visual_asset`, while asserting provider execution stays `not_configured` rather than pretending an image provider ran.
- Progress: A0 100%, A1 30%, A2 20%, A3 0%, A4 0%; actionable progress `(100+30+20)/3 = 50%`; full-scope progress `(100+30+20+0+0)/5 = 30%`. A2 increased because a second role's full WorkItem-to-worker path is now evidenced; A1 remains 30% because the broad all-role runtime audit is still incomplete. A3/A4 remain outside the actionable denominator and open.


## PR #1101 — Graphic Designer full WorkItem lifecycle proof (2026-10-13)

- PR #1101: https://github.com/ijoolaie/AI-Employee/pull/1101 merged as `e199833ab416307a3f4fe473b92af206dc0ad58a`; tested exact head `3d22f4ca5a01dc8d73ea1381203d46c74ab5f552`.
- The deterministic real-stack Workforce E2E now provisions a governed `ai_graphic_designer`, licenses `workforce_create_visual_asset`, and exercises WorkItem assignment → dispatch → queued Run worker → successful Run. It verifies the tool-call audit record, active AgentRuntimeBinding, persisted tenant-scoped creative request, provenance tenant ID, and `provider_execution=not_configured`.
- Exact-head checks passed: CI [38422397924](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397924), Workforce Semantic Real-Stack E2E [38422397942](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397942), CodeQL [38422397774](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397774), Architecture Guard [38422397807](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397807), W21 E2E [38422397787](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397787), HA Recovery [38422397759](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397759), Runtime Isolation/RBAC [38422397766](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397766), Production Infrastructure [38422397812](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397812), Production Observability [38422397838](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397838), Rollback & Alerting [38422397887](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397887), and Ephemeral DAST [38422397810](https://github.com/ijoolaie/AI-Employee/actions/runs/38422397810).
- Scope boundary: this proves a governed creative request is persisted by the local deterministic stack; it explicitly does not claim that an image was rendered or that an external image provider ran. Other Graphic Designer operations and all-role execution coverage remain open.
- Next runtime target: audit and certify the remaining Content Producer/Graphic Designer operations, then move to the next role with the largest business-value gap. Avoid treating tool catalog presence as execution proof.
- Progress: A0 100%, A1 30%, A2 25%, A3 0%, A4 0%; actionable progress `(100+30+25)/3 = 51.67%` (report as 52%); full-scope progress `(100+30+25+0+0)/5 = 31%`. A2 increased because Graphic Designer now has a second role-specific operation proved through the complete WorkItem-to-worker path; A1 remains 30% because broad all-role runtime audit is incomplete. A3/A4 remain outside the actionable denominator and open.

## Next execution priority after PR #1104 (2026-10-13)

1. Continue the role-by-role capability reality audit from actual operation contracts, Tool Registry bindings, dispatch/worker paths, durable artifacts, audit/provenance, approval and failure behavior.
2. Prefer the next uncovered high-value operation that can be exercised through WorkItem assignment → dispatch → worker → successful/failed Run; add explicit positive and negative-path assertions rather than catalog-only coverage.
3. Extend Content QA only where acceptance is materially improved (e.g. policy/configurable checks with explicit limits); do not label structural placeholder checks as factual or brand/legal review.
4. Keep real provider credentials, external rendering/publication, production deployment, customer acceptance and commercial outcomes visible as external blockers. They are not silently treated as locally completed.
5. Keep progress at A0 100%, A1 30%, A2 25%, A3 0%, A4 0% (52% actionable / 31% full scope) until a phase-level acceptance criterion is demonstrably met.

## Next execution priority after PR #1106 (2026-10-13)

1. Continue the all-role capability reality audit. Prioritize roles/operations without full WorkItem → dispatch → worker → Run evidence, rather than adding another operation to an already represented role by default.
2. For each selected operation, verify positive execution and meaningful denial/failure paths: wrong role, cross-tenant access, permission denial, stale/mismatched approval, replay/idempotency, provider failure, durable output and audit/provenance.
3. Keep external-provider execution, rendering/publication, production deployment, customer acceptance and commercial outcomes as explicit unresolved gates.
4. Maintain A0 100%, A1 30%, A2 25%, A3 0%, A4 0% (52% actionable / 31% full scope) until a documented phase-level acceptance threshold is actually met.



## Execution update — 2026-10-14 (PR #1121)

1. Website Employee requirements planning has exact-head full WorkItem lifecycle evidence; PR #1121 merged after 11/11 workflow groups succeeded.
2. Deterministic fixture is E2E-only. No website was built or deployed; live providers and production outcomes remain unverified.
3. Progress: A0 100%, A1 30%, A2 75% (9/12 roles), A3 0%, A4 0%: 68% actionable and 41% full-scope.
4. Next: target Internal Manager for canonical lifecycle evidence, then continue role-by-role audit and negative-path coverage while keeping provider/production/customer gates explicit.


## Execution update — 2026-10-14 (PR #1123)

1. PR #1123 merged as `7a7aed9d3b7ab5c998f7b7b64b698a86e3151820` after all 11 workflow groups passed on exact tested head `a43dd63673e9db61fe9a6f77c14bd5204543669e`.
2. Internal Manager `workforce_prepare_ceo_report` now has deterministic real-stack WorkItem → dispatch → worker → successful Run evidence, audit identity, active runtime binding, and explicit time-bounded CEO delegation limited to the report operation.
3. Semantic matrix also confirms wrong-role, stale-capability, approval-required, and cross-tenant denial checks. Evidence is limited to a read-only tenant-scoped report; it does not prove autonomous workforce decisions, hiring, budget commitments, or production outcomes.
4. Role coverage: 10/12 = 83.3%. Progress: A0 100%, A1 30%, A2 83.3%, A3 0%, A4 0%; actionable 71%, full-scope 43%.
5. Next: continue the role-by-role capability audit with priority on the two roles lacking canonical lifecycle coverage, then test remaining high-value operation gaps and failure/negative paths. Keep real-provider execution, deployment, customer acceptance, revenue, and production reliability as unverified external gates.


## Execution update — 2026-10-14 (PR #1124)

1. PR #1124 merged as `42cb0024a79ddeff79d5a5ad029dc0c98baf1967`, tested on exact head `db7ad80181c56dc000aa8662dd467544c8192b31`; all 11 required workflow groups passed on that exact head.
2. `ai_marketing_advertising_manager:workforce_prepare_growth_report` passes the deterministic real-stack WorkItem → assignment → dispatch → worker → successful Run lifecycle, audit/runtime correlation, and tenant-scoped read-only report boundary. Run: https://github.com/ijoolaie/AI-Employee/actions/runs/38529979935
3. Coverage is 11/12 roles (91.7%). Remaining canonical lifecycle target: `ai_sales_lead_generation`.
4. Next priority: certify a safe, non-external sales operation through the full lifecycle, with explicit tenant isolation and negative-path tests. Do not execute external outreach, payment/checkout, or material commercial actions as part of the fixture.
5. Progress: A0 100%, A1 30%, A2 91.7%, A3 0%, A4 0%; actionable 74%, full-scope 44%. Live provider execution, production outcomes, customer acceptance, and revenue remain unproven.
## A1 audit checkpoint — SEO & Growth and Customer Success (2026-10-14)

- Traced both role contracts and their semantic handlers. Named operations currently converge on generic tenant-scoped artifact persistence; provider execution remains `not_configured`.
- No evidence from these handlers of live SEO/Search Console execution, customer-history/helpdesk integration, churn prediction, or customer-facing external action completion.
- This checkpoint was source inspection only. Test-file coverage and provider-backed paths still need direct verification; do not raise A1 from this increment alone.
- Next ordered step: finish the Software Developer contract-to-handler trace, then locate and inspect the relevant SEO/Customer Success tests. After that, select a bounded implementation with positive, tenant-isolation and denial-path evidence.
- Progress remains A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable 77%, full-scope context 46%. These are rubric indicators, not production/commercial readiness.
## A1 audit checkpoint — Software Developer (2026-10-14)

- Default engineering provider is `none` and fails closed. `contract-test` is deterministic/no-side-effect; `github-readonly` supports CI-status reads; `github` supports CI-status and potentially real branch creation under tenant-mapped repository/token configuration.
- GitHub provider support does not extend to executing tests/lint/build, PR/commit, health check, deploy or rollback. Those operations remain unconfigured; branch creation is an external side effect requiring the existing governance/approval path.
- Source inspection only: no new tests run, live provider call proven, or provider integration certified.
- Next: inspect exact test coverage for SEO & Growth, Customer Success and Software Developer; then implement one bounded improvement with positive, failure, tenant-isolation and approval/permission-denial evidence. Keep A1 at 30%.


## Next execution checkpoint — PR #1131 merged (2026-10-14)

- Customer Success `workforce_support_triage` now has deterministic full WorkItem → assignment → dispatch → worker → successful Run evidence; PR [#1131](https://github.com/ijoolaie/AI-Employee/pull/1131), merge SHA `3764e7502cb0837a74645a1fcdb88d4bf29d4289`.
- All 14 exact-head checks passed. The fixture validates runtime/audit identity, tenant-scoped artifact/provenance and the no-provider/no-external-side-effect boundary.
- This does not establish live helpdesk integration, accurate triage on real cases, external messaging, customer outcomes or commercial readiness.
- Progress remains A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable 77%, full-scope 46%. No score increase: canonical role coverage was already 12/12.
- Next ordered action: inspect operation-specific tests for SEO & Growth, Customer Success and Software Developer; select one highest-value bounded gap and add positive, failure, tenant-isolation and permission/approval-denial coverage before adding any live provider integration.

## Next bounded engineering increment — provider failure-path coverage (2026-10-14)

Operation-specific tests have been inspected: SEO & Growth has W7/W22 real-stack governance/artifact coverage; Customer Success has W23 routine/proposal coverage plus PR #1131's full support-triage lifecycle; Software Developer has provider unit tests and W2 real-stack workspace/CI-status/deploy-proposal coverage. All of these use deterministic fixtures or mocked provider responses where stated; none should be described as live customer or production evidence.

**Next action:** complete the Software Developer source/test trace across role contract → Tool Registry → semantic handler → provider adapter → persisted result and failure tests. Current evidence supports tenant-scoped workspace artifacts and approval-gated proposals, plus configured read-only CI-status and narrowly scoped Git branch provider paths; it does not establish production provider configuration, deployment, or broad external engineering execution. Preserve fail-closed behavior, tenant isolation, and approval boundaries. Progress remains A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable 77%; full-scope context 46%.


## Latest checkpoint — PR #1137 merged; next provider boundary (2026-10-14)

- PR [#1137](https://github.com/ijoolaie/AI-Employee/pull/1137) merged at `6ae34445f7eabef8dc8cf8a5926b21d7cdc3dfac` after all 18 checks passed on exact tested head `27b176b3e0020388d45ab04e13ef7f5c138bdd09`.
- GitHub branch lookup/create now validates response object SHA format and enforces returned-created-SHA == requested source SHA before reporting success. Three regression cases cover malformed lookup, malformed creation and SHA mismatch.
- No live provider operation is claimed. For malformed/mismatched responses following an HTTP write, external side-effect status is unverified rather than proven absent.
- Next: inspect and strengthen read-only GitHub CI-status provider tests for transport failure, malformed response and missing tenant-to-repository mapping. Preserve no-write behavior and fail-closed semantics; require focused and exact-head CI evidence before merge.
- Progress unchanged: A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable 77%; full-scope 46%.


## Progress-accounting checkpoint — PR #1146 — 2026-10-14

PR [#1146](https://github.com/ijoolaie/AI-Employee/pull/1146) squash-merged as 088fefd65832020476638ffef45b8bde04717410 from exact tested head 7064dbb340a10e550268ac6421f1582432251940; all 13 check runs passed on that exact head. The regression test asserts that the GitHub engineering provider does not execute git_commit_proposal: it returns not_configured and executed=False. This protects the fail-closed boundary; it does not implement Git commits or prove live GitHub integration.

### Why the headline percentage appears stuck

The current actionable score is (A0 + A1 + A2) / 3. With A0/A1/A2 = 100/30/100, the result is 76.67%, rounded to 77%. A2 is already saturated at 100%, so additional tests inside already-counted role/lifecycle scope do not raise the phase score. A1 remains 30% until the broad, source-and-test-backed all-role capability audit meets its evidence threshold. A3/A4 remain 0%; they are excluded from the actionable denominator but included in full-scope context, currently 46%.

This is a coarse phase-level metric, not a PR-count or engineering-velocity metric. The work is real but mostly hardens contracts and negative paths inside phases already counted. Do not inflate the score merely because PRs merge. Keep the headline score unchanged until exit criteria are met, while reporting each bounded increment separately.

### Next measurable work

1. Trace Software Developer approval end-to-end: role contract → Tool Registry and permissions → persisted approval request/decision → runtime governance → adapter dispatch → provider result and audit. A requires_approval flag or proposal artifact alone is not proof of approval.
2. Build an evidence matrix for every workforce role and operation, recording contract, registry/license, semantic handler, governance/approval, provider support, persisted result/audit, positive and negative tests, exact-head CI, and external validation separately.
3. Define explicit A1 exit criteria and a stable operation-level denominator before revising any score. Fix only confirmed mismatches; preserve fail-closed controls.

Metrics unchanged: A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable 77%; full-scope context 46%. No live provider write, production readiness, or commercial readiness is implied.


## 2026-10-14 checkpoint — PR #1148 approval-gated workforce resume

- PR #1148: https://github.com/ijoolaie/AI-Employee/pull/1148; merged as `0a38c57cb80f80ae6a522eac8933d0f7b4fc8ddd` from exact tested head `e7f308e2bea13dee5ad3e22da8e7b2a7210feb8b`.
- Verified 13 GitHub Actions workflow runs on that exact head; all 13 completed successfully. This includes CI, CodeQL, architecture, security/privacy, semantic real-stack E2E, W1 control-plane E2E, infrastructure, observability, rollback/alerting, and failure recovery.
- Runtime governance now permits an approval-required workforce operation only when the canonical Run resume path supplies a persisted approval matching tenant, Run, registered tool, tool-call ID, approved status, and exact arguments. Calls without approval context remain fail-closed; argument mismatch is rejected. Central Tool Registry approval enforcement remains in place as a separate boundary.
- Scope/evidence boundary: automated tests and CI only. The provider still returns `not_configured` for `git_commit_proposal`; no actual GitHub write, live provider operation, deployment, or production readiness is established. If a remote write is accepted but its response cannot be read, the external outcome may remain unverified.
- Why progress scores did not move: this fix closes one evidenced approval-resume mismatch, but does not complete provider support or the role-by-role evidence matrix. Do not infer broad A1 readiness from PR count.
- Metrics unchanged: A0/A1/A2/A3/A4 = 100/30/100/0/0; actionable progress 77%; full-scope context 46%.
- Next: build and maintain an operation-level evidence matrix across roles (role contract, Tool Registry/permissions, semantic handler, persisted approval/governance, provider support, persisted result/audit, positive/negative tests, exact-head CI, and external validation). Fix only confirmed gaps; keep A1 at 30% until its documented evidence threshold is met.

## 2026-10-14 — audit outcome semantics fixed

- PR #1162 merged as `ed3d27bc22cc3b89752e3f237aac9d68cba15f48` after all 16 checks passed on exact head `315c5a4a0e9a40d66275c4a4500519ff3b8f01b3`.
- Durable tool-call audit now records `reconciled` distinctly from `success` and `outcome_unknown`. Reconciliation is based on a read-only GET matching the requested ref/SHA; it does not attribute branch creation to the current invocation.
- Next operational boundary is still supervised external validation of the GitHub provider with explicitly configured credentials and safe test scope. Do not treat CI as proof of live writes or production readiness. Progress metrics unchanged: actionable 77%, full-scope 46%, A0/A1/A2/A3/A4 = 100/30/100/0/0.


## 2026-10-14 — next boundary after PR #1164

- PR #1164 merged as `245beb6b335a794bb0220d2d17a87f61f205e6ab`; all 17 checks passed on exact head `229a57a67ce7022403d64a980c8e06e13d18c6b9`.
- Branch lookup now validates both exact ref identity and SHA before treating the target as existing/conflicting; wrong-ref responses fail closed and do not trigger POST.
- Priority remains supervised external validation of the GitHub provider with operator-configured credentials and an explicitly safe test repository/branch. Do not infer live-write readiness from CI. Progress metrics unchanged: actionable 77%, full-scope 46%, A0/A1/A2/A3/A4 = 100/30/100/0/0.


## 2026-10-14 — PR #1166 merged: read-only provider regression coverage

- PR #1166 merged as `4de70b6389e012d9416818c837287cc900a3ed6c`; all 13 check runs passed on exact tested head `61d46b1fdfee2792db694da5fed4549b64404f6e` after rerunning the frontend job. The first frontend attempt failed in five World-mode Playwright tests; the rerun succeeded.
- Test-only coverage now explicitly exercises malformed CI-status payloads, URL transport failure, and missing tenant-to-repository mapping; no production implementation behavior changed.
- Next priority remains supervised external validation of `git_branch` with operator-configured credentials, an explicitly authorized disposable test repository/branch, and cleanup plan. Do not treat CI as live-write or production-readiness evidence. Metrics unchanged: actionable 77%; full-scope 46%; A0/A1/A2/A3/A4 = 100/30/100/0/0.

## Active step update — 2026-11-18

- Notification recipient lookup gap: CLOSED for the tenant settings predicate only (focused test 1 passed, 2 deselected). Broader notification topology acceptance remains partial.
- Next: inspect the existing entitlement expiry tests and worker admission paths for one remaining in-flight/background gap. Do not duplicate existing expired-grant or paused-subscription tests.

## Current implementation slice — commercial entitlement before external delivery

- Source-backed gap: Email and WhatsApp outbox workers check Tenant.status under a lifecycle lock but do not revalidate current paid/Demo entitlement for already-queued rows before provider I/O.
- Next narrow change: call the existing Run execution entitlement guard before irreversible SMTP/WhatsApp delivery, preserve Subscription → Tenant ordering, and dead-letter deterministic entitlement denial before provider invocation.
- No new DB schema or local PostgreSQL execution.

## Entitlement slice completion — 2026-11-18

- Outbound worker entitlement check implemented through the existing admission guard; focused helper contract passed (1 passed, 13 deselected).
- Remaining gate: authorized isolated PostgreSQL CI must validate lock ordering and provider-window serialization. No local DB test.
- Next priority: bounded Celery/async worker inventory; do not broaden to unrelated execution features.

## Next worker correction — 2026-11-18

- Test Center execute_run is row-tenant-bound but does not revalidate current tenant/commercial entitlement before QUEUED → RUNNING. Add the existing billing admission guard using TestRun.tenant_id before start_run. Add one PostgreSQL integration assertion; do not run DB tests locally.

## Worker slice result — 2026-11-18

- Test Center delayed execution now checks current entitlement before starting; one PostgreSQL integration assertion added but not run locally. Ruff and diff check passed.
- Other reviewed schedule/event/Run/Workflow/outbox task paths derive or receive tenant identity and use their existing execution/dispatch guards; full worker acceptance awaits isolated CI.
- Next: server-side cache isolation. Then address reports/exports only against remaining matrix gaps.

## Cache isolation decision — 2026-11-18

- Targeted backend scan found no tenant-scoped server response/data cache or cache decorator. Redis is used for IP rate limiting, tenant resource leases and fair scheduling, not response caching. Frontend QueryClient identity clearing is already evidenced by #1413–#1415.
- Do not build a cache subsystem or add cache tests. Mark backend cache isolation not applicable for this source baseline; retain a guard for any future server cache to include effective tenant/context and revoke/switch invalidation.
- Next: reports, privacy exports and generated artifact ownership gaps.

## Next report/export assertion — 2026-11-18

- Existing live API evidence already covers Vendor→Reseller and Reseller→Customer usage, invoices, PDF export/download, privacy export, report artifacts, Test Center verification, operations and revocation.
- One precise missing assertion: sibling Customer invoice PDF export denial under a Reseller→Customer portal context. Add only this assertion to the existing live API test; do not add another broad test.

## Latest report/export evidence — 2026-11-18

- Added one Reseller→Customer negative assertion: sibling Customer invoice PDF export must return 404. Ruff and diff check passed; PostgreSQL scenario not run locally.
- Existing portal live-API evidence already covers owned invoice PDF export/download and revoked-grant denial; the new assertion closes only the sibling export action gap.
- CI execution remains pending.

## Knowledge search/indexing source reconciliation - 2026-11-18

Existing portal live-API acceptance covers direct Customer and Vendor-to-Reseller contexts: tenant-owned indexing, sibling file rejection, search results excluding sibling/foreign tenant markers, and 403 after grant revocation. RAG search filters KnowledgeChunk, KnowledgeDocument and active FileObject by effective tenant. API supports bounded top_k (1..20), not page pagination or arbitrary filters; no result cache exists. Do not invent tests for nonexistent features. Search/index isolation is covered for the exercised contexts; the full Actor x Resource x Action matrix remains partial pending remaining hierarchy permutations and authorized CI evidence.

## Worktree status refresh - 2026-11-18

Current worktree is 80 changed paths (61 tracked, 19 untracked), with no staged changes. Four additional tracked paths were changed in the entitlement and report/export slices since the 76-path checkpoint. Preserve all existing edits. Branch remains test/knowledge-revoked-portal-context-20261108 at fed62f56a75dd0f6de09c41e14a00506593d14c5. No commit/push/merge/deploy or database mutation; local changes are not part of PR #1434.

## Next actor/resource/action gap — Reseller-managed Customer users — 2026-11-18

The tenant user lifecycle source review found a specific acceptance gap: reseller_customer_users.py exposes direct-Customer user list/invite/revoke/status operations with direct-child checks, a fixed least-privilege Customer Member role, accepted-invitation activation and audit attribution. Unit tests cover direct-child/inactive-child boundaries and the shared invitation service covers token hashing, acceptance, replay/revoke/expiry. The existing portal live-API matrix does not execute these routes with a real Reseller actor against its own Customer or a sibling Reseller's Customer.

Bounded acceptance addition: in the existing portal live-API scenario, grant the Reseller fixture only the required reseller.customer.manage action, invite a user into its direct Customer, verify a request against a sibling Reseller's Customer is denied, and revoke the owned invitation. Reuse the existing fixture and invitation service; no new service behavior or broad test suite.

## Reseller Customer user lifecycle evidence - 2026-11-18

Added a live portal acceptance scenario for Reseller-owned Customer user management: invite/revoke in its direct Customer and deny invitation into a sibling Reseller's Customer. Ruff and diff check passed; PostgreSQL scenario not run locally. Isolated CI evidence is pending.

## Scope clarification - realtime is not an Issue #1350 blocker

Issue #1350's approved scope explicitly names APIs, search, reports, files, exports, background jobs and dashboards, but does not require WebSocket/SSE. Realtime remains a separate product/architecture follow-on and must not be implemented in this continuation. It does not block Issue #1350 acceptance unless the product owner formally extends the approved scope.

## Runtime inventory correction - 2026-11-19

- A fresh `py -0p` check found Python 3.12.10 at the Windows launcher path; the earlier statement that this host had no Python 3.12 was incorrect and is superseded.
- `py -3.12 --version` succeeds, but `py -3.12 -m pytest --version` and `py -3.12 -m ruff --version` both fail because those modules are not installed. The alternate Python 3.12 path listed by the launcher is not present on disk.
- No test body ran, no dependencies were installed, and no environment was modified. The focused test group remains unexecuted; use the canonical dependency-complete exact-head CI path after its explicit authorization gate.
## Read-only source syntax review - 2026-11-19

- Parsed all 75 changed/new Python files with the installed Python 3.12.10 AST parser after UTF-8-SIG decoding: 0 syntax errors.
- Three new test files contain a UTF-8 BOM; BOM-aware parsing succeeds. No source files were modified by this syntax check.
- This is syntax validation only. Pytest/Ruff are unavailable in the local Python 3.12.10 environment, so no test cases or lint checks were executed.
## Billing and Agent governance source audit - 2026-11-19

Read-only review found tenant-scoped billing/subscription and quota checks, Subscription -> Tenant admission ordering, Run entitlement fencing, WorkItem-before-delegation locking, and governed Agent template activation boundaries. Focused unit/source-contract/PostgreSQL race tests exist but were not executed. No source defect was established and no speculative code change was made. Exact-head isolated CI evidence remains pending explicit authorization; continue the documented Issue #1350 actor/resource/action gap register.

## Confirmed next actor/resource/action gap - Reseller action-grant lifecycle - 2026-11-19

The shared action-grant service and Vendor/Reseller routes implement edition-scoped grants, but PostgreSQL live positive-path coverage currently proves only Vendor-to-direct-Customer provisioning. Add a Reseller grant -> same-tenant member direct-Customer provisioning -> revoke -> denial sequence, including rejection of a target user from a sibling Reseller. Vendor-to-Reseller symmetry remains a separate matrix item. This is a missing acceptance proof, not an established production defect; do not change production behavior absent contrary test evidence.

## Reseller action-grant live acceptance authored - 2026-11-19

- Added a PostgreSQL-backed live API scenario to `backend/tests/test_tenant_action_grants_live_api.py` for Reseller grantor -> same-tenant member grant -> direct Customer provisioning -> revoke -> subsequent 403 denial.
- The scenario also attempts to grant `reseller.customer.create` to a user in a sibling Reseller tenant and expects the service's 404 boundary.
- It verifies the created Customer's kind and direct parent Reseller. This is test code only; no production behavior changed.
- The scenario has not been executed. PostgreSQL/CI execution remains behind the explicit authorization gate. Vendor-to-Reseller action-grant symmetry remains a separate acceptance gap.

## Vendor action-grant lifecycle scenario authored - 2026-11-19

- Added a PostgreSQL-backed live API scenario for Vendor grantor -> same-tenant member `vendor.reseller.create` grant -> direct Reseller provisioning -> revoke -> subsequent 403 denial.
- The scenario verifies the created Reseller's kind and direct Vendor parent and rejects a grant target from a sibling Vendor tenant (404).
- This complements the Reseller-to-Customer scenario but remains test-definition evidence only; neither scenario has been executed. No Production code changed.

## Vendor/Reseller tenant lifecycle action audit - 2026-11-19

- Vendor can suspend/resume/deprovision direct Resellers (`vendor.reseller.manage`) and direct Customers (`vendor.customer.manage`); Reseller can manage direct Customers (`reseller.customer.manage`). API-key scopes are respectively `edition.vendor.resellers.manage`, `edition.vendor.customers.manage`, and `edition.reseller.customers.manage`.
- Every route passes its authenticated parent Tenant and expected child kind to the shared service. The service locks parent before child, validates direct-child + kind, blocks resume under a non-active parent, enforces legal transitions, blocks parent deprovision while any child is not deprovisioned, disables users on deprovision, retains tenant data, and audits under the managing parent.
- No hard-delete/archive route was found in Edition control-plane routes. Existing tests are unit/source-contract/API-key scope evidence; reviewed live API tests do not exercise the Vendor/Reseller lifecycle endpoints. This is a live acceptance-evidence gap, not a proven Production defect.
- No Production code changed. Next: author a focused PostgreSQL live-API matrix for positive transitions, invalid transitions, active-child parent deprovision rejection, and sibling/wrong-kind denial. Do not execute until explicitly authorized for isolated PostgreSQL CI.


## Lifecycle live API acceptance scenario authored - 2026-11-19

- Added `test_vendor_reseller_lifecycle_routes_enforce_direct_child_boundaries` to `backend/tests/test_edition_live_api_access.py`. It covers Vendor direct-Reseller suspend/resume/deprovision, Vendor direct-Customer suspend/resume/deprovision, Reseller direct-Customer suspend/resume/deprovision, wrong-kind and sibling-child 404 boundaries, parent deprovision blocked by a live child (409), terminal child/parent reactivation rejection (409), and user deactivation after child deprovision.
- This is a PostgreSQL-backed live API test definition only. It has not been executed; do not treat the matrix as runtime acceptance until explicitly authorized isolated PostgreSQL CI passes.


### Child tenant lifecycle API-key scope contract - 2026-11-19

- Verified all nine suspend/resume/deprovision route templates map to their intended Vendor or Reseller manage scope and that each scope is allowlisted for the correct tenant kind.
- Added parameterized contract coverage for matching-scope acceptance and wrong-scope 403 rejection across Vendor→Reseller, Vendor→Customer, and Reseller→Customer routes; added explicit Bearer-context bypass coverage.
- Test authored only; not executed. Existing PostgreSQL-backed lifecycle scenario remains authored but unexecuted. No Production code changed.

### Lifecycle negative-state coverage - 2026-11-19

- Extended the PostgreSQL-backed live API scenario to suspend a Reseller parent while its Customer child is suspended, assert child resume is rejected with 409, then resume the parent and verify child resume succeeds.
- This directly exercises the service's parent-active guard through the route; test remains authored but unexecuted. No Production code changed.

### Deprovision audit attribution evidence - 2026-11-19

- Extended the live lifecycle scenario to verify deprovision audit rows are attributed to the managing parent tenant and authenticated actor for both Reseller→Customer and Vendor→Reseller transitions, including child_tenant_id metadata.
- Expanded the same PostgreSQL-backed live scenario to cover all three deprovision edges: Reseller?Customer, Vendor?Reseller, and Vendor?direct Customer. Each edge now asserts parent-tenant audit attribution, authenticated actor, child tenant/kind, previous status, and target status. Persisted user deactivation is asserted for the Reseller admin, Reseller Customer user, and direct Customer user. Test authored only; not executed. No Production code changed.
## Action-grant and child-tenant lifecycle live acceptance - 2026-11-20

- Executed the PostgreSQL 16 live API acceptance on a disposable container with an isolated network namespace and tmpfs database storage. The complete local Alembic graph, including `w34_assignment_commands` and `w35_assignment_recovery_claims`, migrated successfully.
- `test_reseller_action_grant_enables_direct_customer_provisioning_and_revocation`, `test_vendor_action_grant_enables_reseller_provisioning_and_revocation`, and `test_vendor_reseller_lifecycle_routes_enforce_direct_child_boundaries` passed: **3 passed**. The lifecycle case covers Vendor -> direct Reseller, Vendor -> direct Customer, and Reseller -> direct Customer, including invalid transitions, parent/child guards, sibling/wrong-kind denial, audit attribution and user deactivation.
- The first execution exposed a test-fixture mismatch, not an application defect: the two new grantor fixtures used a non-canonical role name (`Action Grant Admin`), while the established edition-admin dependency requires `Admin`. Updated only those test fixtures; rerun passed. No production code changed.
- The existing Vendor -> direct Customer action-grant baseline test was not part of this filtered run. No GitHub CI was triggered. Disposable PostgreSQL container was removed; no persistent DB, Staging service, or existing container was modified.
- Remaining gates: exact-head CI evidence; unresolved product decision on Vendor parent administration of child-tenant users; audit failure-event transaction/privacy policy; legacy migration rehearsal and human UX acceptance. Issue #1350 remains OPEN.
## Vendor direct-Customer action-grant baseline execution - 2026-11-20

- Executed the previously omitted baseline `test_user_action_grant_enables_scoped_provisioning_and_revocation` independently against a fresh disposable PostgreSQL 16 container (`support_test`, isolated network namespace, tmpfs data directory).
- The full Alembic graph migrated from the initial schema through `w35_assignment_recovery_claims`; the focused test passed: **1 passed, 2 deselected**.
- Combined with the three passing live acceptance cases recorded above, Vendor -> direct Customer, Vendor -> direct Reseller, Reseller -> direct Customer grant/revoke, and the Vendor/Reseller child lifecycle matrix now all have local PostgreSQL execution evidence.
- No Production source changed. The test container was uniquely named, stopped, and auto-removed. Staging services and the persistent databases were not targeted. GitHub CI remains untriggered; Issue #1350 remains OPEN.

## Legacy Vendor permission-backfill rehearsal evidence - 2026-11-20

- Executed the existing PostgreSQL TEMP-table rehearsal `backend/tests/test_vendor_permission_backfill_postgres.py` on disposable PostgreSQL 16: **1 passed**.
- The fixture exercises two root Vendors, a shared role assigned to both a platform administrator and an ordinary user, Vendor child Reseller/Customer roles, Vendor Admin/Owner role-name variants, preservation of an existing permission description, idempotent repeated upgrade, and non-revoking downgrade behavior. The test rolls back its transaction; no persistent schema or data is changed.
- This is synthetic representative-fixture evidence, not a rehearsal against a sanitized historical production snapshot. The acceptance matrix's real legacy-snapshot review remains OPEN; no Staging/Production migration or backfill was run.
- Disposable PostgreSQL container was uniquely named, isolated, tmpfs-backed, stopped, and auto-removed. No Production source changed. Issue #1350 remains OPEN.

## Exact-head GitHub CI and remaining action-scope contracts - 2026-11-20

- Re-read GitHub PR #1434 and the complete Check Runs collection for exact head `fed62f56a75dd0f6de09c41e14a00506593d14c5`: **23/23 check runs completed successfully**, including CI backend/frontend, CodeQL (Python and JavaScript/TypeScript), security/privacy, architecture, tenant hierarchy isolation/RBAC, real-stack E2E, DAST, infrastructure, observability, recovery and rollback. This supersedes earlier handoff notes describing a queued/pending check on this same SHA.
- PR #1434 remains OPEN and unmerged. PR #1447 remains OPEN, Draft, stacked on #1434. Issue #1350 remains OPEN.
- Important evidence boundary: these GitHub checks ran against the pushed `fed62f56` tree. They do **not** include the current uncommitted worktree changes (87 changed paths), including the focused test additions and current documentation updates. No new workflow was triggered.
- Ran DB-free acceptance contracts against the repository's dependency-complete Python 3.12 container with the backend mount read-only: `test_edition_api_key_scope_contract.py` and `test_vendor_permission_backfill_migration.py` — **17 passed**. Pytest emitted only a cache warning because the source mount was intentionally read-only; test results were successful and no repository artifacts were written by the runner.
- Legacy Vendor permission backfill PostgreSQL TEMP-table rehearsal remains **1 passed** on disposable PostgreSQL 16 (synthetic fixture; not a historical snapshot rehearsal). Action-grant/lifecycle PostgreSQL cases remain as recorded above.
- No commit, push, merge, deploy, persistent database mutation, or Issue #1350 state change. Continue to preserve all local edits.


## 2026-11-20 - Vendor descendant user administration decision
- Product decision received: Vendor has full user lifecycle and access-management authority throughout its own tenant subtree (direct Resellers, direct Customers, and Customers beneath its Resellers).
- Authority is ancestry-validated server-side on every request; no sibling-Vendor or external-tenant access. User identities/roles stay tenant-local; platform-admin/superuser and platform-only permissions are never delegable.
- Required actions include list, invite, invitation revoke, activate/deactivate, and tenant-local role assignment/management under delegation ceilings, with last-admin, entitlement, API-key scope and audit controls preserved.
- Existing Reseller -> direct Customer router is insufficient. Next implementation slice is a shared hierarchy-aware service plus Vendor/Reseller route surfaces and a PostgreSQL-backed Actor x Target hierarchy matrix. No application code changed in recording this decision.
- Open gates remain: audit failure-event transaction/privacy policy, historical migration snapshot, human portal UX acceptance, exact-head CI for local dirty changes. No commit/push/merge/deploy; Issue #1350 remains OPEN.

## Implementation reconnaissance - hierarchy boundary (2026-11-20)

Source inspection confirms `edition_service.assert_can_access` is intentionally limited to Vendor -> direct Reseller/Customer and Reseller -> direct Customer. `backend/tests/test_edition_boundaries.py::test_vendor_can_access_direct_resellers_and_direct_customers_only` explicitly rejects Vendor -> Reseller -> Customer. Do not broaden this shared cross-edition helper: it is used outside user administration and changing it would expand unrelated API access.

The user-management implementation must therefore use a dedicated, database-backed target resolver that validates the complete persisted ancestry for the user-management routes only. It must support Vendor -> direct Reseller, Vendor -> direct Customer, Vendor -> Reseller -> Customer, and Reseller -> direct Customer; reject sibling Vendor and foreign ancestry; and lock/revalidate the target tenant before writes. The existing `tenant_admin` role loader is also actor-tenant-bound and rejects `vendor.*` permissions, while the Reseller router has a fixed Customer-member role and only list/invite/revoke/status operations. These cannot simply be reused unchanged for Vendor target administration.

No authorization code was changed in this reconnaissance step. The next implementation slice is the dedicated hierarchy resolver plus its unit/PostgreSQL contract tests, followed by target-tenant-aware user lifecycle and role operations with explicit API-key route scopes.
### Vendor delegated user-management resolver — implementation checkpoint (2026-11-20)
- Added `backend/app/services/tenant_user_management_service.py` with a DB-backed resolver that loads actor, target, parent, and (for nested Customer targets) grandparent from persisted `tenants` rows. It rejects inactive tenants, non-root Vendor actors, malformed Reseller ancestry, non-Customer actors, self-targeting, sibling/foreign ancestry, and unsupported hierarchy edges.
- The resolver is intentionally separate from `edition_service.assert_can_access`; no global edition access policy was widened.
- Added `backend/tests/test_tenant_user_management_service.py`; focused pure-policy tests: **8 passed**. `git diff --check` passed.
- Not yet integrated into HTTP routes; no invitation/list/revoke/status/role API behavior changed. No PostgreSQL resolver integration test has run yet.
- An attempted combined run with `test_edition_boundaries.py` had 18 passes and one environment/import failure because the local interpreter is Python 3.10 and an existing module imports `enum.StrEnum` (Python 3.11+); this is not evidence of a product regression. The first attempt also exposed an incorrect test expectation (a Reseller is allowed to manage all its own direct Customers); the test was corrected to use a Customer under a different Reseller.

### Vendor descendant user read APIs — implementation checkpoint (2026-11-20)
- Added `backend/app/api/v1/vendor_tenant_users.py` with target-tenant-scoped GET endpoints for tenant-local users and assignable roles, using the DB-backed ancestry resolver. The route only exposes users whose `User.tenant_id` matches the resolved target; role listing is limited to target-tenant roles and system roles.
- Registered the router and added a dedicated API-key scope `edition.vendor.users.read` with explicit route-template mappings for both GET routes. The API-key scope contract remains fail-closed for unmapped routes.
- Authorization requires the Vendor administrator context plus the target-kind read permission (`vendor.reseller.read` or `vendor.customer.read`). The resolver enforces active target and persisted Vendor subtree ancestry.
- Validation: Python compileall succeeded for changed runtime modules; focused resolver + API-key scope tests: **23 passed**.
- Write operations (invite/revoke/status/role assignment) are not yet exposed for Vendor; no DB-backed live API test has run for these new endpoints. No PostgreSQL or persistent database was touched.

### Validation correction (2026-11-20)
- After adding the new Vendor users read scope to the Vendor API-key allowlist, the final focused run completed with **25 passed** across `test_tenant_user_management_service.py` and `test_edition_api_key_scope_contract.py`; compileall and `git diff --check` also succeeded.

## 2026-11-20 - Vendor descendant user-write checkpoint
- Implemented Vendor-subtree invitation create/revoke and user activate/deactivate routes in `vendor_tenant_users.py`; each request resolves persisted ancestry and requires target-kind manage permission.
- Invitation creation reuses the shared hashed, expiring, single-use invitation service. User status changes retain target-tenant locking, last-active-admin protection, accepted-invitation + entitlement gate for reactivation, and auth-token-version increment. Successful writes emit target-tenant and Vendor-tenant audit rows.
- Added dedicated `edition.vendor.users.manage` API-key scope and exact route mappings; focused scope/resolver suite: 28 passed.
- Still open: tenant-local role assignment/removal policy and implementation; PostgreSQL live API acceptance for these write routes. No commit/push.

## 2026-11-20 - Vendor role delegation checkpoint
- Added target-tenant user role replacement API (`POST .../users/{user_id}/roles`) for Vendor-managed descendants. Role IDs are restricted to target-local roles or system roles; existing assignments outside the target tenant are preserved.
- Delegation reuses tenant-admin permission-ceiling validation and explicitly rejects `vendor.*`, `platform.*`, Platform Admin, and Superuser role grants. Last active target-tenant admin cannot be demoted. Success is audited in target and Vendor ledgers.
- Role-write route requires `edition.vendor.users.manage`; focused policy/resolver/API-key/invitation/admin tests: 74 passed. PostgreSQL live route acceptance remains open.

### Vendor user-management authorization revalidation - 2026-11-20
- Source review confirmed that Vendor descendant role replacement already exists in `vendor_tenant_users.py`; it is limited to target-local and NULL-tenant system roles, enforces the existing actor-permission ceiling, blocks `vendor.*`/`platform.*` and named Platform Admin/Superuser grants, preserves non-target assignments, and protects the last active target administrator.
- Found a concurrency gap in write authorization: target tenant was locked, but the Vendor actor's active status and role permissions were not reloaded under lock before mutation. Added `_refresh_vendor_actor` to reload the actor with role permissions and `populate_existing=True` under `FOR UPDATE` after acquiring the target lock; inactive/missing actors now fail closed before the write permission check.
- Validation after the change: `test_tenant_user_management_service.py` + `test_edition_api_key_scope_contract.py`: **34 passed**; `compileall` and `git diff --check` passed. Git emitted existing LF/CRLF warnings only.
- This is focused contract/unit validation, not PostgreSQL/live HTTP acceptance. No database migration, staging/production access, CI, commit, push, or deployment occurred. Existing local worktree changes were preserved.

### Vendor subtree PostgreSQL acceptance attempt and cleanup - 2026-11-20
- Created a dedicated PostgreSQL 16.15 test database on loopback port 15436, with database files on container tmpfs. The complete Alembic migration graph reached head successfully, including `w34_assignment_commands` and `w35_assignment_recovery_claims`.
- Added `backend/tests/test_vendor_tenant_users_live_postgres.py`, a strict disposable-database-only HTTP acceptance covering Vendor reads across direct/nested descendants, foreign-Vendor denial, invitation creation/revocation and hashed token persistence, accepted-invite activation, deactivation, target-local role assignment, last-admin protection, dual-tenant audit attribution, and ledger verification.
- HTTP execution under the default local Python 3.10 stopped at application import because `enum.StrEnum` requires Python 3.11+. Python 3.12 successfully ran the focused DB-free suites: **34 passed**; compileall and `git diff --check` passed. The attempted PostgreSQL HTTP pytest invocation was not completed, so this acceptance remains unverified; do not count it as a pass.
- The disposable PostgreSQL container was stopped and auto-removed; its tmpfs database vanished with it. No persistent Docker volume, staging container, staging/production database, or other container was changed. No generated test database files remain.
- GitHub publication was explicitly requested by the user. Before publishing, preserve branch/PR stacking and inspect the complete dirty worktree; do not merge or deploy. The local worktree contains pre-existing cross-cutting Agent/Outbox/AssignmentCommand changes as well as Vendor user-management work, so publication must not silently omit or discard any of these files.

### GitHub publication checkpoint - 2026-11-20
- Published the Vendor descendant user-management implementation, resolver, API-key route scopes, focused unit/contract tests, disposable-PostgreSQL HTTP acceptance test, and current acceptance/roadmap/handoff documentation in commit `d32833ec9ffe7886ab5ca9fb15d0ae8991dc6d2f` on `test/knowledge-revoked-portal-context-20261108`.
- GitHub PR #1434 remains OPEN; its head was verified as the published commit. PR #1447 remains OPEN and stacked on #1434. No PR was merged and Issue #1350 remains OPEN.
- Exact-head CI was triggered by the push. At the last check, all 23 checks were pending; rerun/refresh before treating CI as complete.
- Published scope was deliberately limited to the 13 Vendor/acceptance/documentation files. Other 81 dirty paths in this worktree belong to other in-progress Agent/Outbox/AssignmentCommand work and remain untouched locally rather than being bundled into this PR.
- PostgreSQL 16 migrations completed on the temporary tmpfs database; the Vendor HTTP acceptance test is committed but not yet verified as passed. The disposable container was removed. No persistent DB, staging service, deployment, or merge was performed.

### GitHub CI follow-up and corrective cleanup - 2026-11-20
- Exact-head CI for documentation publication commit `a43fe9e0925031ee528d61ff895d2482f4c09999` identified three actionable issues: UTF-8 BOM in the new ancestry resolver (production-completeness parser failure), nine redundant f-string prefixes in the API-key contract test (Ruff failure), and `opentelemetry-api==1.45.1` flagged by pip-audit as CVE-2026-126360 (fixed in 1.45.2).
- Corrected the resolver to UTF-8 without BOM; removed the nine redundant f-string prefixes; raised the declared minimum and direct lock pin for `opentelemetry-api` to 1.45.2. No other OpenTelemetry package versions were changed.
- Local revalidation: production completeness baseline **PASS**; focused Vendor resolver/API-key contract suite **34 passed**; targeted Ruff **all checks passed**; Python 3.12 compileall and `git diff --check` passed.
- These fixes are queued for a follow-up commit/push and a fresh exact-head CI run. The previous CI failures are not considered resolved until the new commit's GitHub checks complete successfully.

### OpenTelemetry patch alignment correction - 2026-11-20
- The first dependency-only API bump exposed an exact-version constraint: `opentelemetry-sdk==1.45.1` requires `opentelemetry-api==1.45.1`. The partial lock update therefore failed dependency installation in CI before the audit stage.
- Aligned the three version-coupled direct distributions (`opentelemetry-api`, `opentelemetry-sdk`, `opentelemetry-exporter-otlp-proto-http`) to **1.45.2** in both `requirements.txt` minimums and `requirements.lock`. Instrumentation package versions remain unchanged.
- Revalidation after alignment: full backend Ruff (`app` + `tests`) passed; focused Vendor resolver/API-key tests **34 passed**; production completeness baseline passed; `git diff --check` passed. Fresh exact-head CI is still required to verify dependency resolution and pip-audit.

### OpenTelemetry instrumentation alignment correction - 2026-11-20
- CI dependency resolution confirmed that OpenTelemetry SDK 1.45.2 requires semantic-conventions 0.66b2, while the pinned FastAPI/SQLAlchemy instrumentation 0.66b1 requires semantic-conventions 0.66b1. The mixed set cannot be installed together.
- Aligned both direct instrumentation packages to **0.66b2** in `requirements.txt` and `requirements.lock`, matching SDK 1.45.2. This follows the exact resolver error; no broad dependency refresh was performed.
- Local static/test checks remain clean. A fresh CI run is required to verify the full lock install and security audit after this final alignment.

### PostgreSQL acceptance test CI isolation correction - 2026-11-20
- The full backend CI run completed **2,033 passed, 1 deselected**, with one failure: the new Vendor PostgreSQL acceptance test raised when its dedicated `LIFECYCLE_TEST_DATABASE_URL` was absent. The test is intentionally local/disposable-database-only and CI does not provision its reserved loopback:15436 database.
- Changed the test's missing-environment behavior to `pytest.skip`; a supplied but non-matching database URL still fails closed. This keeps the live acceptance explicitly gated to the dedicated ephemeral database without failing generic CI or allowing accidental use of staging/shared DBs.
- No live PostgreSQL acceptance is claimed from this correction. Re-run full CI on the new exact head; local Ruff and focused suite are to be revalidated before publication.

### Vendor user administration exact-head CI acceptance - 2026-11-20
- GitHub exact-head CI completed successfully for commit `f0cc11e067eda256c3f238a4da5e8a4dd44a62f4` on PR #1434: **35/35 reported checks passed** (no pending or failed checks at verification time), including Backend, Architecture, Security/Privacy, Tenant Isolation/RBAC, CodeQL, DAST, Recovery, and real-stack suites.
- Backend CI summary: **2,033 passed, 1 skipped, 1 deselected**. The single skip is `test_vendor_subtree_user_lifecycle_over_http`, intentionally requiring the dedicated `LIFECYCLE_TEST_DATABASE_URL` test database on loopback port 15436. The HTTP acceptance is not considered passed; local PostgreSQL migration rehearsal succeeded, but live Vendor API acceptance remains open.
- Local validation: full Ruff `backend/app` + `backend/tests` passed; focused resolver/API-key suite **34 passed**; OpenAPI lists all six Vendor user routes; production-completeness baseline passed.
- The temporary Vendor PostgreSQL 16 container was stopped and auto-removed; its tmpfs database was destroyed. Existing Staging PostgreSQL/Redis containers remain running. An unrelated container observed on port 15436 was not touched.
- Published branch head at this checkpoint: `f0cc11e067eda256c3f238a4da5e8a4dd44a62f4`. PR #1434 and stacked PR #1447 remain OPEN; Issue #1350 remains OPEN. No merge, deploy, or persistent database mutation.

### Vendor descendant administration live PostgreSQL and exact-head CI acceptance - 2026-11-20
- The committed `test_vendor_subtree_user_lifecycle_over_http` was executed against a fresh PostgreSQL 16.15 database on loopback port 15436. Database files used container tmpfs; the container ran on a dedicated test-only Docker network. Alembic reached head through `w35_assignment_recovery_claims`.
- Live HTTP acceptance: **1 passed in 5.54s**. Verified direct descendant list, nested descendant list, foreign Vendor denial (403), invitation create/revoke, hashed token persistence, user activate/deactivate, tenant-local role assignment, admin role removal, last-active-admin protection (409), target/Vendor audit attribution, and both tenant audit-ledger verifications.
- The PostgreSQL container and dedicated network were removed after the test. No named persistent volume was created. Staging PostgreSQL/Redis remained untouched.
- GitHub exact-head CI for `0b85595034fd86a85a540d4a83717fb000ccfe87` completed with **30 workflow runs, all successful** (including full backend, security/privacy, CodeQL, architecture, tenant hierarchy isolation/RBAC, DAST, infrastructure, recovery, and real-stack E2E). The branch and PR #1434 point at this exact SHA at the time of verification.
- PR #1434 remains open; PR #1447 remains open and stacked; Issue #1350 remains open. This is not final Issue acceptance: human portal UX, sanitized historical migration snapshot, and the separately unresolved audit-policy questions remain outstanding.

### Vendor role-boundary negative coverage extension - 2026-11-20
- Extended the disposable PostgreSQL HTTP acceptance to exercise `GET .../users/roles`, reject role IDs belonging to a different tenant (**400**), and reject the global `Platform Admin` system role (**403**) while retaining successful target-tenant role assignment.
- Re-ran the full migration-to-head + HTTP lifecycle acceptance on a fresh PostgreSQL 16.15 tmpfs database: **1 passed in 5.74s**. Observed and asserted the new 400/403 denials, alongside existing subtree, invitation, activation, last-admin and audit-ledger checks.
- The dedicated temporary container and network were removed after the run. This test extension is local pending publication and fresh exact-head CI.

### Final Vendor role-boundary exact-head CI confirmation - 2026-11-20
- The role-boundary extension is published in commit `a175f107bf69d7cd3c00df9180df55305c9cb97e` on PR #1434. Fresh PostgreSQL 16.15 live acceptance passed **1/1 in 5.74s**, including global Platform Admin denial (403), foreign tenant role rejection (400), and target role-list read (200).
- PR #1434 exact-head check rollup for `a175f107bf69d7cd3c00df9180df55305c9cb97e`: **35 SUCCESS, 0 failures, 0 pending**. Includes Backend, Frontend, Security/Privacy, CodeQL (Python and JS/TS), Architecture, Runtime Isolation/RBAC, DAST, Recovery, Infrastructure, and real-stack E2E suites.
- The branch is synchronized with origin. The remaining 81 local dirty/untracked paths are unrelated ongoing Agent/Outbox/AssignmentCommand work; they have not been staged, reset, cleaned, or bundled into PR #1434.
- This confirms the current Vendor user-administration slice, not final Issue #1350 acceptance. Issue #1350 remains OPEN; human portal UX acceptance and the separately tracked historical migration/audit-policy items remain open.

## 2026-11-20 - Outbox and AssignmentCommand focused verification checkpoint

- Reconciled the active branch against GitHub: local HEAD and `origin/test/knowledge-revoked-portal-context-20261108` are both `02d150c8fb548ad331a9e3cfc52fe42a80b3f059`; PR #1434 is OPEN (not draft), and all **35/35** displayed PR checks pass on that exact head. PR #1447 remains OPEN + Draft on its separate stacked head `425d40d081c56b0b66a26727772d900062cd9868`. Issue #1350 remains OPEN.
- Preserved the 81 pre-existing modified/untracked worktree paths. No reset, clean, staging, code edit, commit, merge, deployment, or persistent database operation was performed in this verification slice.
- Source review of `outbox_service.py`, `outbox_worker.py`, `assignment_command_service.py`, `assignment_command.py`, and `assignment_command_worker.py` confirms operational state transitions and durable retry/lease/recovery behavior, but no immutable AuditLog transition writes in these paths. Do not add audit writes until the unresolved event semantics, actor attribution, failure policy, privacy, and transaction/commit coupling are approved; generic exception logging is not a substitute.
- Focused DB-free contracts passed on Python 3.12: AssignmentCommand service/worker contracts, Outbox lease/replay contracts, WorkItem locking, and workflow timeout reconciliation — **30 passed in 1.70s**. Full backend Ruff (`app` + `tests`) passed. `git diff --check` passed (only pre-existing LF/CRLF warnings).
- PostgreSQL race/recovery tests in this slice are explicitly CI-only and were not locally executed; their CI guards require `CI=true` and a dedicated loopback `support_test` database. No guard was bypassed. The only running Docker services remain the pre-existing Staging PostgreSQL/Redis containers on ports 15434/16379.
- Remaining acceptance gates are unchanged: approved immutable-audit/failure-event policy; sanitized historical Vendor permission-backfill snapshot; human visual acceptance of the distinct portals; and completion of the documented Actor x Resource x Action gaps. The Vendor descendant user-administration slice remains separately accepted by its disposable PostgreSQL live test and exact-head CI evidence; this does not close Issue #1350.
## 2026-11-20 - Notification destination tenant-predicate evidence

- Revisited the exact remaining narrow gap named by the acceptance matrix: tenant handoff notification destination lookup must read `Tenant.settings` for the conversation-owning tenant, not an actor/portal-context or caller-selected tenant.
- Executed the existing focused regression `tests/services/test_customer_handoff_notification_outbox.py`: **3 passed in 0.89s** on Python 3.12. The specific query-contract case compiles the SQL with the PostgreSQL dialect and asserts the `tenants.id` predicate and the conversation tenant UUID are bound in the statement.
- This closes the narrow query-predicate evidence gap for the inspected handoff destination lookup only. It does not complete the broader Notifications/Outbox actor × hierarchy × delivery-kind matrix. The test and related Outbox implementation remain part of the preserved local in-progress worktree; they were not included in the documentation-only GitHub commit.
- No production code was changed in this verification step, and no database was used. Continue only with the next documented uncovered notification/worker case; do not infer full matrix acceptance from this focused contract.
## 2026-11-20 - Notification and Outbox delivery-contract verification

- Continued the documented Notifications/Outbox actor × hierarchy × delivery-kind review with the existing focused delivery contracts; no production code or test definitions were changed in this verification slice.
- Python 3.12 focused run across email Outbox crash safety, worker crash safety, WhatsApp worker behavior, enqueue-race handling, tenant-scoped deduplication, approval-resume enqueue, run-creation enqueue, Outbox hardening, and tenant handoff notification destination: **36 passed in 2.04s**.
- Targeted Ruff over the inspected notification/Outbox services, workers, and test files: **All checks passed**. `git diff --check` passed; existing LF/CRLF warnings relate to preserved unrelated dirty files.
- These tests establish the listed local contracts only. They do not substitute for PostgreSQL race tests whose fixtures require CI-only `support_test`, nor do they prove the complete actor/hierarchy/delivery-kind matrix or immutable AuditLog coverage. No PostgreSQL, Staging, or Production database was accessed.
- Existing Outbox/AssignmentCommand and Agent worktree changes remain untouched and unstaged. Issue #1350 remains OPEN; unresolved audit/failure-event policy, historical migration snapshot review, human portal UX acceptance, and remaining matrix cells remain acceptance gates.
## 2026-11-20 - Entitlement and execution-fence regression verification

- Followed the roadmap after the bounded Notifications/Outbox verification and revalidated the existing commercial-entitlement and execution-fence contracts; no production code or test definitions were changed.
- Python 3.12 focused suite across `test_tenant_access_service.py`, `test_run_execution_fence.py`, `test_subscription_state_creation_fence.py`, and `test_quota_race_fencing.py`: **32 passed in 1.39s**.
- Targeted Ruff for the entitlement service, billing guard, execution fence, and four test modules: **All checks passed**. `git diff --check` passed; only existing LF/CRLF warnings from preserved worktree files remain.
- This confirms the listed DB-free contracts, including current entitlement denial, already-issued portal access expiry, paused subscription denial, run execution admission, and quota lock-order contracts. It does not replace the isolated PostgreSQL provider-window/revocation race tests or prove the complete worker matrix. No PostgreSQL, Staging, or Production database was accessed.
- Existing 81 modified/untracked Agent, Outbox, and AssignmentCommand paths remain preserved and unstaged. Continue with the next exact worker/entitlement acceptance gap from the matrix; do not add speculative audit writes while event semantics and failure policy remain unresolved. Issue #1350 remains OPEN.

## 2026-11-20 - Run and workflow worker recovery contract verification

- Continued the documented execution/worker acceptance path using the existing DB-free recovery and tenant-boundary contracts; no production code or test definitions changed.
- Python 3.12 focused run: `test_run_recovery.py`, `test_run_recovery_worker.py`, `workers/test_run_worker.py`, `test_workflow_worker_tenant_boundary.py`, `test_workflow_worker_retry_safety.py`, `test_workflow_child_execution_cancellation_boundary.py`, and `test_workflow_execution_concurrency_safety.py`: **28 passed in 4.09s**.
- Targeted Ruff over the corresponding recovery/run/workflow worker source and test files: **All checks passed**. `git diff --check` passed; pre-existing LF/CRLF warnings remain on preserved dirty files.
- This verifies the selected local contracts for stale-run recovery, tenant-scoped recovery lookup, durable failure projection, run worker tenant/authority checks, workflow tenant binding, cancellation boundary, and retry/recovery lease safety. It does not replace PostgreSQL multi-tenant recovery/lock-order tests or the CI-only provider/revocation races. No database was accessed.
- An initial command referenced a non-existent test path (`tests/test_run_worker.py`); corrected path is `tests/workers/test_run_worker.py`. A Ruff invocation likewise named a non-existent service path and was rerun against the actual worker source files; the corrected Ruff run passed. No files were changed by either unsuccessful invocation.
- Existing 81 modified/untracked paths remain preserved and unstaged. Issue #1350 remains OPEN; the audit/failure policy, sanitized historical permission-backfill snapshot, human portal UX acceptance, and remaining matrix cells are still open.

## 2026-11-20 - Exact-head GitHub acceptance verification

- Rechecked PR #1434 after the Run/Workflow recovery documentation push. Its head is exactly `70dfc96196f89e0039b3b4fdf87e349bc23ca15e`, the PR remains OPEN and non-Draft, and all **35** reported checks on that head are successful, including Backend CI, PostgreSQL real-stack suites, Recovery, Tenant hierarchy/RBAC, Security/Privacy, Architecture, DAST, CodeQL, and Documentation Truth Consistency. CI run: https://github.com/ijoolaie/AI-Employee/actions/runs/44710735331.
- PR #1447 remains a separate OPEN Draft on `425d40d081c56b0b66a26727772d900062cd9868`; it was not modified or merged.
- Reconciled the audit acceptance boundary against the current matrix: Outbox dispatch has durable tenant-bound operational state but no actor identity or immutable ledger event; AssignmentCommand stores actor/tenant/command provenance but no independent immutable ledger event. The decision to add those events, their actor semantics, failure policy, privacy bounds, and transaction coupling remains unresolved. No speculative audit writes were introduced.
- The green exact-head CI confirms the committed branch state only; it does not resolve the historical permission-backfill snapshot review, human portal UX acceptance, or remaining actor/resource/action cells. Issue #1350 remains OPEN.
- The 81 pre-existing modified/untracked Agent, Outbox, and AssignmentCommand paths remain untouched and unstaged. No local, Staging, or Production database was accessed in this verification.

## 2026-11-20 - PR #1434 exact-head CI completion

- Re-polled GitHub checks after the documentation-only exact-head commit. PR #1434 remains OPEN and non-Draft at `d45918c8e5b5b3ee35062f26b5735781b7e53c91`; all **35/35** displayed checks are `pass`, with **0 failed, 0 pending, 0 skipped** in the check list. This includes Backend, Frontend, CodeQL Python and JavaScript/TypeScript, Tenant hierarchy/RBAC, Security/Privacy, DAST, Architecture, Recovery, Semantic E2E, W4/W5/W16/W20 real-stack, and remaining listed checks.
- PR #1447 remains OPEN + Draft at `425d40d081c56b0b66a26727772d900062cd9868`. Issue #1350 remains OPEN. No merge, deployment, or database operation was performed.
- The exact-head CI result confirms the currently committed PR branch only. It does not close the remaining acceptance gates: immutable Outbox/AssignmentCommand audit event semantics and failure/privacy/transaction policy; sanitized historical Vendor permission-backfill snapshot review; human visual portal acceptance; and any remaining Actor x Resource x Action matrix cells.
- Preserved all **81** pre-existing modified/untracked worktree paths without staging, resetting, cleaning, or altering them. The next implementation step must continue from the documented acceptance matrix; do not add speculative audit writes or use a shared/persistent test database.

## 2026-11-20 - Assignment recovery and worker lock-order PostgreSQL proof

- Continued the documented worker/transaction-race acceptance path on a fresh PostgreSQL 16 disposable database. Applied the complete Alembic chain through `w35_assignment_recovery_claims` using a dedicated Docker network and tmpfs-backed data directory.
- Executed the existing PostgreSQL lock/recovery tests for approval-worker Run/Approval lock order, AssignmentCommand WorkItem/Run lock order, AssignmentCommand recovery claim/retry/release fencing, quota Subscription/Tenant lock order, and tenant invitation reissue/activation lock order: **8 passed in 5.54s**.
- The first run exposed one test-harness defect: the exact-token recovery-claim release test did not redirect the worker's `worker_db_session` to its isolated test engine. Added the same test-local session fixture pattern already used by adjacent tests; no production code was changed. The complete focused PostgreSQL set then passed.
- Targeted Ruff passed for all five PostgreSQL test modules; Python 3.12 compileall passed for the adjusted recovery test; `git diff --check` passed. Existing unrelated LF/CRLF working-copy warnings remain.
- Removed only the temporary container `ai-emp-lockproof-20261120` and its dedicated network. The tmpfs database was destroyed. Pre-existing Staging PostgreSQL and Redis containers remained untouched; no persistent, Staging, or Production database was accessed.
- All pre-existing Agent/Outbox/AssignmentCommand worktree paths remain preserved. This is bounded PostgreSQL concurrency/recovery evidence, not completion of the full actor/resource/action matrix or final Issue #1350 acceptance. Immutable Outbox/AssignmentCommand audit semantics, historical permission snapshot review, and human portal UX acceptance remain open.
## 2026-11-20 - Vendor/Reseller child lifecycle live PostgreSQL acceptance

- Executed `backend/tests/test_edition_live_api_access.py::test_vendor_reseller_lifecycle_routes_enforce_direct_child_boundaries` against a fresh PostgreSQL 16 disposable database, with a dedicated Docker network and tmpfs-backed database storage. The full Alembic graph migrated successfully through `w35_assignment_recovery_claims`.
- Live HTTP lifecycle acceptance: **1 passed in 76.13s**. The scenario covers Vendor -> direct Reseller, Vendor -> direct Customer, and Reseller -> direct Customer; suspend/resume/deprovision transitions; invalid transition and terminal-state rejection; sibling/wrong-kind denial; parent deprovision guard when children remain; persisted user deactivation; and parent-tenant/authenticated-actor audit attribution with child metadata.
- The test ran unchanged; no application or test source was modified in this slice. This supplies execution evidence for the previously authored lifecycle matrix, not proof of the entire Issue #1350 acceptance surface.
- The uniquely named container and dedicated network were removed in a `finally` cleanup. The database used tmpfs only. No persistent, Staging, or Production database/service was accessed or modified.
- Remaining acceptance gates: immutable Outbox/AssignmentCommand audit event semantics and failure/privacy/transaction policy; sanitized historical Vendor permission-backfill snapshot review; human visual portal acceptance; and any remaining Actor x Resource x Action matrix cells. Issue #1350 remains OPEN.
## 2026-11-20 - Extended Agent, Email, WhatsApp, and Assignment Outbox contract verification

- Reconciled the Outbox/AssignmentCommand actor and delivery-kind evidence against the existing worker implementations. The dispatcher validates durable tenant binding for Agent Run and AssignmentCommand messages; Email revalidates deferred Agent authority before SMTP and again at the side-effect boundary; WhatsApp requires a persisted Agent governance proof, checks exact tool/tenant/run/approval-call binding, and reauthorizes before provider delivery. Dedicated Email/WhatsApp workers own their external-side-effect uncertain boundary rather than the generic dispatcher.
- Ran the combined Python 3.12 focused suite covering Agent Outbox governance, generic dispatcher crash/retry/tenant-binding behavior, WhatsApp governance and uncertain delivery, Email crash/authorization/uncertain delivery, AssignmentCommand provenance/lease/recovery contracts, approval-resume and Run-creation enqueue contracts, and tenant-bound handoff notification destination: **56 passed in 2.02s**.
- Targeted Ruff across the corresponding production services/workers and test modules: **All checks passed**. `git diff --check` passed. No production or test source was changed in this verification slice; no database or provider was contacted.
- This extends the bounded worker/delivery evidence. It does not close the full actor x hierarchy x delivery-kind matrix, prove immutable AuditLog transition coverage, or settle the unresolved failure/error privacy and transaction-coupling policy. Do not add speculative audit writes or change error persistence until that policy is approved.
- The 81 pre-existing local worktree paths remain preserved and unstaged. Issue #1350 remains OPEN. Remaining gates include the audit/failure policy, sanitized historical Vendor permission-backfill snapshot review, human visual Portal acceptance, and remaining matrix cells.

## 2026-11-21 - Next bounded Notifications/Outbox slice

- Current branch fix/outbox-commercial-entitlement-20261121 closes the source-confirmed missing commercial-entitlement revalidation for Email and WhatsApp provider calls. It reuses the existing billing guard and preserves Subscription-before-Tenant locking.
- Focused evidence: 16 Python 3.12 tests passed; targeted Ruff and diff check passed. PostgreSQL outbound-suspension integration was not run locally (5 guarded skips); exact-head isolated CI must validate it.
- Keep the full Notifications/Outbox actor ? hierarchy ? delivery-kind matrix PARTIAL until end-to-end retry exhaustion, dead-letter ownership, revoked/stale delegated context, and provider-boundary combinations have exact evidence.
- Do not add AuditLog transitions until immutable audit event semantics, actor attribution, failure/privacy behavior, and transaction coupling are decided. Keep Issue #1350 OPEN.


## 2026-11-21 - Dispatcher ambiguous-acknowledgement race

- Next bounded Outbox correction is on fix/outbox-dispatch-ambiguous-ack-20261121: broker publish exceptions now reload the durable row under FOR UPDATE and never overwrite dispatched, dead, or uncertain states.
- Focused evidence: 27 Python 3.12 tests passed across dispatcher, retry/lease, Email and WhatsApp; targeted Ruff and diff check passed. No database/broker/provider used locally.
- Exact-head CI remains required. Keep the complete Notifications/Outbox actor ? hierarchy ? delivery-kind acceptance PARTIAL; do not alter the unresolved immutable audit policy.


### PR #1464 status

- The ambiguous-broker-acknowledgement fix is integrated in main at b4e57a048dcc22c772552039cb40a2f61bacc1b3 after 17/17 exact-head checks passed. Continue from the next concrete uncovered acceptance cell; the full notification matrix remains PARTIAL.


## 2026-11-21 - WhatsApp delegated revocation regression

- Added the missing WhatsApp counterpart to the existing Email post-uncertain-commit delegated-revocation test. The second authorization check must reject before WhatsApp provider I/O and retain uncertain/no-retry semantics.
- Focused WhatsApp worker suite: 5 passed; Ruff and diff check passed. Exact-head CI pending. Do not infer full matrix acceptance.


### PR #1467 status

- WhatsApp post-uncertain-commit delegated-revocation regression is integrated in main at b4180087c48c20dda1d4fe5d1535ea25f3bc6bdc after all exact-head checks passed. This closes one test-evidence cell; full Notifications/Outbox acceptance remains PARTIAL.


## Verified continuation - 2026-11-21 (WhatsApp channel tenant fence)

- Added `test_whatsapp_worker_rejects_channel_owned_by_another_tenant` to `backend/tests/workers/test_whatsapp_worker.py`. It verifies the worker's CustomerChannel lookup includes the effective Outbox tenant predicate, returns no channel when that tenant-scoped lookup finds no row, and fails closed before Agent/provider execution.
- Focused WhatsApp worker module: **7 passed** on Python 3.12. Ruff lint and `git diff --check` passed. Ruff format check reports pre-existing formatting drift elsewhere in this test module; no unrelated reformat was applied.
- This is one bounded ownership-fence regression, not proof of the full actor ? hierarchy ? delivery-kind/content matrix. No application code, database, broker or external provider was changed/accessed.
- Issue #1350 remains OPEN. Next: continue from the documented Notifications/Outbox matrix, avoiding already-covered ownership, entitlement, retry, revocation and broker-race cases.


## Verified continuation - 2026-11-21 (PR #1471 merged)

- PR #1471 merged at `aa597dd28d1af2417e8bc5e9cd6f90021837e7b7` after all 13 exact-head checks passed, including backend, frontend, Architecture, DAST, recovery, infrastructure, public-widget, semantic E2E, W21, CodeQL and Release identity consistency.
- Added `test_whatsapp_worker_rejects_channel_owned_by_another_tenant`: the WhatsApp worker's active CustomerChannel lookup is asserted to include the effective Outbox tenant predicate and to fail closed when no tenant-scoped channel is returned. Python 3.12 focused module: **7 passed**; Ruff lint and diff check passed.
- The Notification/Outbox actor ? hierarchy ? delivery-kind/content matrix remains PARTIAL. This test closes one ownership-fence evidence cell only; it does not establish full content isolation across all actors/topologies/delivery kinds.
- Current verified `origin/main`: `aa597dd28d1af2417e8bc5e9cd6f90021837e7b7`. Issue #1350 remains OPEN.


## Verified continuation - 2026-11-21 (WhatsApp exact approval content binding)

- Expanded `test_whatsapp_worker_rejects_approval_for_different_message` into a parameterized exact-call approval mismatch regression for all three provider-relevant approved arguments: `channel_id`, `recipient`, and `text`. Each mutated Outbox payload is rejected against the consumed approval before channel lookup, policy evaluation, or provider execution.
- Focused Python 3.12 validation: WhatsApp worker module **9 passed**; combined WhatsApp worker and generic Outbox crash-safety modules **18 passed**. Ruff lint passed for the changed worker test and production WhatsApp worker; `git diff --check` passed.
- Ruff format check still reports existing formatting drift elsewhere in the WhatsApp test module; no broad unrelated reformat was applied.
- This is bounded unit evidence for exact approval/content binding, not completion of end-to-end actor ? hierarchy ? delivery-kind content isolation. No application behavior, DB, broker, provider, Staging, or Production service was changed/accessed. Issue #1350 remains OPEN.


## Verified continuation - 2026-11-21 (WhatsApp exact approval binding merged)

- PR #1473 merged at `72ec28e6af027ed1661f8ed65c4dcffa79a1ebdb` after all **13/13** exact-head checks passed, including Backend, Frontend, Architecture, CodeQL, DAST, Recovery, Infrastructure, Public Widget, Semantic E2E, W21 real-stack, and Release identity consistency.
- WhatsApp consumed-approval regression now parameterizes tampering of `channel_id`, `recipient`, and `text`; each mismatch is rejected before channel lookup, policy evaluation, or provider execution. Python 3.12 WhatsApp worker module: **9 passed**; combined WhatsApp worker and generic Outbox crash-safety modules: **18 passed**; Ruff lint and `git diff --check` passed.
- The full Notifications/Outbox actor ? hierarchy ? delivery-kind/content matrix remains PARTIAL. This closes bounded exact-approval unit evidence only; no claim of full end-to-end content isolation.
- Current verified `origin/main`: `72ec28e6af027ed1661f8ed65c4dcffa79a1ebdb`. Issue #1350 remains OPEN.


## Verified continuation - 2026-11-21 (Email Handoff SMTP tenant-content isolation)

- Added `test_email_worker_keeps_two_tenant_handoff_content_isolated_at_smtp` to exercise two distinct durable Customer Handoff email rows through the dedicated Email worker and capture the messages at the SMTP boundary.
- For each delivered message, the test asserts the configured recipient and only that row's tenant, conversation, and channel identifiers are present; the other tenant's recipient and identifiers are absent. Both rows reach the expected dispatched state. This complements the existing producer-side minimal-content and tenant-scoped destination tests with worker/provider-boundary evidence.
- Python 3.12 focused suite (`test_email_outbox_crash_safety.py`, `test_outbox_worker_crash_safety.py`, and `test_customer_handoff_notification_outbox.py`): **24 passed**. Targeted Ruff lint and `git diff --check` passed. Ruff format check still reports pre-existing unrelated formatting drift in the module; no broad reformat was applied.
- This is bounded two-tenant Email Handoff unit evidence, not closure of all Email/WhatsApp/Agent actor ? hierarchy ? delivery-kind end-to-end combinations. No DB, broker, SMTP provider, Staging, or Production service was accessed. Issue #1350 remains OPEN.


### PR #1475 exact-head acceptance - 2026-11-21

- PR #1475 merged at `60a3421414cb70f7d4e0ed4a47ed2160292a8eed` after all **13/13** exact-head checks passed, including Backend, Frontend, Architecture, CodeQL, DAST, Recovery, Infrastructure, Public Widget, Semantic E2E, W21 real-stack, and Release identity consistency.
- The two-tenant Customer Handoff Email SMTP-boundary isolation regression is integrated. Local focused Python 3.12 suite: **24 passed**; targeted Ruff lint, documentation truth validation, and `git diff --check` passed.
- This closes bounded worker/provider-boundary Email Handoff isolation evidence only; full Notifications/Outbox actor ? hierarchy ? delivery-kind matrix remains PARTIAL. Issue #1350 remains OPEN.
- Current verified `origin/main`: `60a3421414cb70f7d4e0ed4a47ed2160292a8eed`.

## 2026-11-21 - Agent Run worker tenant-qualified lookup merged

- PR #1478 merged at `5c89221d41eec609ea00d22f731a5c3252ac0b70` after **17/17 exact-head checks passed**. The initial Agent Run worker lookup now requires both Run ID and queued tenant ID in SQL; the existing post-load tenant comparison remains defense in depth.
- Local Python 3.12 validation: **23 passed** across Run Worker, Agent Outbox governance, and Outbox dispatcher crash-safety tests; Ruff lint and `git diff --check` passed. Ruff format check still reports pre-existing unrelated formatting drift elsewhere in `run_worker.py`; no broad reformat was applied.
- This is bounded query-level tenant isolation evidence, not live PostgreSQL acceptance or closure of the broader delayed Agent/Outbox matrix. Issue #1350 remains OPEN; audit/failure policy, historical permission-backfill snapshot review, human portal UX acceptance, and remaining concrete matrix cells remain open.
- Current verified `origin/main`: `5c89221d41eec609ea00d22f731a5c3252ac0b70`.

## 2026-11-21 - Agent Run post-execution tenant-qualified refresh

- Tightened the post-runtime Run refresh in `backend/app/workers/run_worker.py` to require both the queued Run ID and the parsed queued tenant ID before updating aggregate token totals. The initial durable Run lookup already carries the same tenant predicate from PR #1478.
- Extended the worker compatibility test to assert both Run SELECTs (initial load and post-execution refresh) include `runs.tenant_id`. Python 3.12 focused Run Worker, Agent Run governance bootstrap, Agent Outbox governance, and Outbox dispatcher crash-safety suites: **27 passed**. Ruff lint and `git diff --check` passed.
- Ruff format check still reports pre-existing formatting drift elsewhere in `run_worker.py`; no broad unrelated reformat was applied. This is bounded query-level tenant-scope evidence, not full PostgreSQL/async delivery matrix acceptance. No DB, broker, provider, Staging, or Production service was accessed. Issue #1350 remains OPEN.

## 2026-11-21 - Agent Run post-execution tenant-qualified refresh merged

- PR #1480 merged at `b3207650bea0902eab2a371157bf652c94c662d1` after **17/17 exact-head checks passed**. The post-runtime Run refresh now requires both Run ID and queued tenant ID before updating aggregate token totals; the initial worker lookup already has the same tenant predicate from PR #1478.
- Local Python 3.12 validation: **27 passed** across Run Worker, Agent Run governance bootstrap, Agent Outbox governance, and Outbox dispatcher crash-safety suites. Ruff lint and `git diff --check` passed. Ruff format check continues to show pre-existing formatting drift elsewhere in `run_worker.py`; no broad reformat was applied.
- This closes one additional bounded worker query-scope evidence cell, not the full actor/topology/delivery matrix or live PostgreSQL acceptance. Issue #1350 remains OPEN; unresolved Audit Ledger policy, historical permission-backfill snapshot review, and human portal UX acceptance remain open.
- Current verified `origin/main`: `b3207650bea0902eab2a371157bf652c94c662d1`.


## 2026-11-21 - Workflow worker tenant-qualified lookup merged

- PR #1482 merged at `30f79ea009ff81c1aa43e28ab065431c167bb8ee` after all required exact-head checks completed successfully and the PR was confirmed non-draft, base-synced, and mergeable. The durable `WorkflowRun` lookup now includes both `WorkflowRun.id` and the task-provided `WorkflowRun.tenant_id` in SQL before lease acquisition or workflow execution. A mismatched or missing tenant context therefore resolves as not found at the query boundary.
- Extended `test_workflow_worker_validates_durable_tenant_before_execution` to assert the SQL tenant predicate and prove neither execution lease acquisition nor workflow execution occurs for mismatched/missing contexts. Python 3.12 focused workflow worker, parallel-branch, event, approval-expiry, and enqueue-safety suites: **10 passed**. Ruff lint and `git diff --check` passed.
- Ruff format check still reports formatting drift in the touched worker and test files; no broad formatting-only rewrite was applied. This is bounded worker query-scope evidence, not full workflow hierarchy/action matrix acceptance or live PostgreSQL acceptance. No DB, broker, Staging, or Production service was accessed.
- Issue #1350 remains OPEN. Immutable Audit Ledger policy, historical permission-backfill snapshot review, human portal UX acceptance, and remaining actor/resource/action cells remain open.
- Current verified `origin/main`: `30f79ea009ff81c1aa43e28ab065431c167bb8ee`.

## 2026-11-21 - Parallel Workflow branch tenant-qualified lookups merged

- PR #1484 merged at `4e6f76df27911f2569c3d4f2b97322d80d882c32` after all required exact-head checks passed. The parallel-branch worker path now qualifies both the branch-to-parent lookup (through a WorkflowRun join) and the parent WorkflowRun lookup by the expected tenant before acquiring the branch execution lease. The existing in-memory tenant comparison remains defense in depth.
- Extended the cross-tenant parallel-branch regression to assert both SQL statements include `workflow_runs.tenant_id` and the first lookup joins the parent WorkflowRun. Python 3.12 focused workflow worker, parallel branch, event, approval-expiry, enqueue, child cancellation, and execution-concurrency suites: **16 passed**. Ruff lint and `git diff --check` passed.
- This closes one bounded parallel-branch query-scope cell only, not the full workflow hierarchy/action matrix or live PostgreSQL acceptance. No DB, broker, Staging, or Production service was accessed. Issue #1350 remains OPEN; Audit Ledger policy, historical permission-backfill snapshot review, human portal UX acceptance, and remaining actor/resource/action cells remain open.
- Current verified `origin/main`: `4e6f76df27911f2569c3d4f2b97322d80d882c32`.


## Verified continuation - 2026-11-21 (PR #1488)

- PR #1488 merged at `5bbe21fb3bf2657244bd1463cac156aa409b8228` with 12/12 exact-head checks green. Cross-tenant WhatsApp Agent governance binding is now rejected before worker lookup; this is bounded evidence only.
- Keep Issue #1350 OPEN: Notifications/Outbox actor-by-hierarchy-by-delivery-kind matrix, async report/export combinations, unresolved Audit Ledger policy, historical permission-backfill snapshot review, human portal UX acceptance, and remaining actor/resource/action cells are not complete.
- Current verified origin/main: `5bbe21fb3bf2657244bd1463cac156aa409b8228`.


## Verified continuation - 2026-11-21 (security and Outbox evidence)

- Dependabot alert #18 (`minimatch`) is fixed on `main` after PR #1490; patched transitive version is 11.0.9 and the frontend clean install/audit reported zero vulnerabilities.
- PR #1491 adds a two-tenant WhatsApp provider-boundary content-isolation unit regression and is merged. This is one bounded evidence cell only; the full Notifications/Outbox actor x hierarchy x delivery-kind/content matrix remains PARTIAL.
- Current verified `origin/main`: `8bcf3715d6f2ca3de9adf184bc8590cec29455b1`.
- Keep Issue #1350 OPEN. Remaining gates include immutable Audit Ledger/failure policy, sanitized historical permission-backfill snapshot review, human portal UX acceptance, broader asynchronous export/report topology coverage, and remaining actor/resource/action cells. Do not perform speculative audit writes, historical Staging/Production backfills, or realtime work.


## 2026-11-21 - Direct Vendor-to-Customer Report Employee artifact acceptance

- Extended the existing PostgreSQL-backed portal live-API scenario to exercise `analyze_dataset` while a Vendor actor is operating under a direct Vendor-to-Customer portal grant. The scenario is distinct from the existing nested Reseller-to-Customer Report Employee path.
- The test asserts generated PDF/Excel/chart FileObjects are owned by the effective direct Customer tenant and attributed to the Vendor actor; generated artifacts appear in that Customer portal's file list and PDF/Excel downloads return valid file signatures. The actor's home Vendor context receives 404 for artifact metadata/download, and the same delegated PDF download returns 403 immediately after the direct grant is revoked.
- Local validation: Python 3.12 syntax compilation, targeted Ruff, and `git diff --check` passed. The PostgreSQL-backed scenario was not run locally; exact-head isolated GitHub CI is required. No application runtime behavior changed.
- This closes one direct Vendor-to-Customer report-artifact topology cell only. Broader async export/report actor/topology combinations, other export types, and full revoked-context coverage remain open; Issue #1350 stays OPEN.

# Current priorities - verified 2026-11-22 (after PR #1500)

Current main: a2ecb9c7f2f390bf3cf2427b46adf278854dce92
Only active implementation track: Multi-Vendor tenant ownership, delegated authorization and portal acceptance - Issue #1350 (OPEN).

1. P0 - Notifications/Outbox acceptance: Agent Email and WhatsApp now have bounded two-tenant direct Vendor?Customer / nested Reseller?Customer provider-boundary content-isolation tests. Revoked delegated context at retry exhaustion now fails closed to dead-letter before provider I/O for both channels. Continue only with remaining uncovered actor ? hierarchy ? delivery-kind combinations and real policy-engine integration evidence; do not duplicate these bounded cells or the existing uncertain-after-provider, broker-race, and Handoff SMTP tests.
2. P1 - Actor ? Resource ? Action: select only a concrete uncovered hierarchy/resource/action cell from the acceptance audit; do not duplicate merged Vendor descendant-user, nested Customer file lifecycle/sibling isolation, direct/nested report artifact, or WorkflowRun provenance coverage.
3. Gated - Immutable audit/failure policy: no Outbox/AssignmentCommand ledger implementation until event semantics, actor attribution, failure/privacy behavior and transaction coupling are decided.
4. Gated - Historical Vendor permission backfill: requires sanitized historical snapshot review; no staging/production rehearsal or mutation.
5. Gated - Human portal UX: requires human visual acceptance; CI is not a substitute.
6. Keep Issue #1350 OPEN until all acceptance evidence and gated decisions are complete.

Execution: start from the current handoff, status, priorities and acceptance audit; make one bounded source-backed change; run only focused checks; update documentation and Issue #1350 with verified evidence. PostgreSQL only on isolated disposable instances. No unrelated product tracks or broad repeated sweeps.
