# Vibe_vendor — Import Integrity Audit

**Audit date:** 2026-12-13  
**Repository:** https://github.com/medissaoui711/Vibe_vendor  
**Branch reviewed:** `main`  
**Scope:** Static review of the registry, source ledger, and selected MCP runtime package metadata. No source implementation was modified.

## Verified facts

- `registry.json` parses as JSON and contains 66 records.
- All 66 registry paths are unique; no duplicate destination paths were found in the registry.
- The registry sections contain 4 `skills`, 2 `agents`, and 60 `mcps` records.
- The four selected MCP runtime packages are represented: Filesystem, Memory, Git, and Fetch.
- Filesystem and Memory declare Node.js `>=24`; Git declares Python `>=3.10`; Fetch declares Python `>=3.11.5`.
- Git and Fetch include `uv.lock`; Filesystem and Memory do not include package-level `package-lock.json` files in the curated runtime tree.
- The selected runtime deliberately excludes upstream test suites, generated `dist` directories, installed dependencies, and `.git` data.

## Corrections made in this audit

- Corrected the registry license classification for:
  - `mcps/reference-servers/git/README.md`
  - `mcps/reference-servers/git/MCP_CONFIGURATION.md`
- Both are documentation-derived artifacts and are now recorded as `CC-BY-4.0 (documentation)`, consistent with the source ledger's classification of the upstream Git README documentation.
- Added an inventory-reconciliation note to `SOURCES.md`. The file contains an older 2026-12-12 ledger plus later runtime additions; it is not yet reconciled item-by-item against the 66 current registry entries. This remains an explicit documentation gap rather than an assumed resolution.
- Added reproducibility and test-scope notes to the runtime build guide. The TypeScript package installs are not locked; the Python packages retain locked dependency files.

## Open issues

| ID | Severity | Finding | Required resolution |
|---|---|---|---|
| IVA-001 | Resolved | Reconciled all tracked Git blobs against `registry.json` and the file-level `SOURCES.md` ledger. | Verified 182 actual files = 182 registry records = 182 source-ledger rows; all path set differences are empty. |
| IVA-002 | Medium | Filesystem and Memory have no package-level npm lockfiles. | Generate and review package-specific lockfiles in a controlled Node 24+ environment; then switch documented installation to `npm ci`. |
| IVA-003 | Medium | Upstream tests were excluded from the curated runtime import. | Run downstream compile/build checks and, if full upstream test confidence is required, import only the minimum test dependencies/fixtures in a separately approved scope. |
| IVA-004 | High | Runtime build and execution have not been performed in this audit environment. | Execute builds and smoke tests in an isolated environment with scoped filesystem/Git permissions and record exact tool versions/results. |

## Verification boundary

This is a static repository metadata audit. It does **not** certify successful builds, runtime behavior, security testing, or production readiness. No dependencies were installed, no server was started, and no upstream tests were run.


## IVA-001 closure — 2026-12-13

- Actual tracked Git blobs on `main`: **182**.
- `registry.json` records: **182**.
- File-level `SOURCES.md` records: **182**.
- Duplicate paths in either manifest: **0**.
- Actual-vs-registry, actual-vs-sources, and registry-vs-sources path differences: **0**.
- The tree response was complete (`truncated=false`).
- Some historical imports did not retain individual upstream source paths or pinned commit/date metadata. Such gaps are explicitly marked as unrecorded rather than guessed; they do not affect the exact destination-path inventory reconciliation.

IVA-001 is closed. IVA-002, IVA-003 and IVA-004 remain outside the scope of this change and were not executed.
