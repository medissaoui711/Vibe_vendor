# MCP Reference Servers — IVA-004-B GitHub Actions Test Results

**Execution status:** PARTIALLY PASSED — 1 server passed, 3 servers failed  
**Execution environment:** GitHub Actions, `ubuntu-latest`  
**Repository:** `medissaoui711/Vibe_vendor`  
**Scope authority:** `mcps/reference-servers/TEST_SCOPE.md`  
**Primary test run:** [GitHub Actions run #1](https://github.com/medissaoui711/Vibe_vendor/actions/runs/49031718165)  
**Run commit:** `87c136111cf2a89aec0789c2e8079c3b6fb4ef73`  
**Execution timestamp:** 2026-12-12 22:01 UTC (2026-12-13 01:01 UTC+03)

## 1. Executive result

The smoke workflow ran on GitHub Actions rather than the earlier local environment. The runner setup and dependency preparation completed successfully:

- `ubuntu-latest` runner provisioned.
- Node.js 24 setup succeeded.
- Python 3.12 setup succeeded.
- uv setup succeeded.
- Filesystem `npm ci` succeeded.
- Memory `npm ci` succeeded.
- Git `uv sync --locked --no-dev` succeeded.
- Fetch `uv sync --locked --no-dev` succeeded.
- The smoke harness was created and executed.

**Server outcomes:** Filesystem — FAIL; Memory — FAIL; Git — FAIL; Fetch — PASS.

The workflow job concluded **failure** because three required smoke checks did not produce a successful result. This is a real GitHub Actions execution result, not a local preflight result.

## 2. Environment and preparation

| Item | GitHub Actions result |
|---|---|
| Runner | `ubuntu-latest` |
| Node.js | 24 — setup succeeded |
| Python | 3.12 — setup succeeded |
| uv | Setup succeeded |
| Filesystem dependencies/build lifecycle | `npm ci` succeeded |
| Memory dependencies/build lifecycle | `npm ci` succeeded |
| Git Python environment | `uv sync --locked --no-dev` succeeded |
| Fetch Python environment | `uv sync --locked --no-dev` succeeded |

No upstream test suite, full test suite, performance test, or security test was run. Only the bounded checks defined in `TEST_SCOPE.md` were attempted.

## 3. Per-server results

### 3.1 Filesystem

**Result: FAIL**

- Required scope: stdio startup, MCP initialization, `tools/list`, and read-only `list_directory` against a temporary fixture.
- The server emitted the startup diagnostic: `Secure MCP Filesystem Server running on stdio`.
- The test harness recorded: `ExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)`.
- No successful MCP response snapshot was captured in the run artifact/log.
- No write, append, edit, move, copy, delete, or directory-creation tool was included or invoked by the harness.
- The temporary fixture was created for the test and cleaned up by the harness.

**Response snapshot:** startup diagnostic above; MCP tool response unavailable because the harness recorded an exception group.

### 3.2 Memory

**Result: FAIL**

- Required scope: stdio startup with temporary `MEMORY_FILE_PATH`, MCP initialization, `tools/list`, synthetic `create_entities`, read-back using `open_nodes`, and deletion of only the temporary memory file.
- The server emitted the startup diagnostic: `Knowledge Graph MCP Server running on stdio`.
- The test harness recorded: `ExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)`.
- No successful MCP response snapshot was captured in the run artifact/log.
- The test fixture uses only the synthetic entity name `iva004-actions-smoke-entity` and observation `synthetic smoke-test observation; no personal data`.
- The harness cleanup removes the temporary memory file and its temporary parent directory. No persistent memory path is configured.

**Response snapshot:** startup diagnostic above; MCP tool response unavailable because the harness recorded an exception group.

### 3.3 Git

**Result: FAIL**

- Required scope: create a temporary local Git repository; start with `--repository`; MCP initialization; `tools/list`; read-only `git_status`.
- Python 3.12 and the locked Git environment were prepared successfully.
- The test harness recorded: `ExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)`.
- No successful MCP response snapshot was captured in the run artifact/log.
- The test harness creates a disposable local repository. It does not invoke commit, merge, reset, checkout, push, or remote operations.
- The temporary repository is cleaned up after the test.

**Response snapshot:** no successful server/protocol response was captured; the harness recorded the exception group above.

### 3.4 Fetch

**Result: PASS**

- Required scope: stdio startup, MCP initialization, and `tools/list` only.
- The harness confirmed that the server advertised the expected `fetch` tool.
- The `fetch` tool was not invoked.

**Captured response snapshot:**

```json
{
  "tools": [
    "fetch"
  ]
}
```

This confirms process startup and MCP interface discovery only. It does not claim that HTTP retrieval works.

## 4. Consolidated result matrix

| Server | GitHub Actions result | Observation |
|---|---|---|
| Filesystem | FAIL | Server startup diagnostic appeared; harness raised `ExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)`; no successful response snapshot |
| Memory | FAIL | Server startup diagnostic appeared; harness raised the same exception group; no successful response snapshot |
| Git | FAIL | Harness raised the same exception group; no successful response snapshot |
| Fetch | PASS | `tools/list` returned the expected `fetch` tool; no Fetch tool invocation |

## 5. Workflow run records

### Run #1 — actual smoke execution

- URL: https://github.com/medissaoui711/Vibe_vendor/actions/runs/49031718165
- Conclusion: **failure**
- All setup/install steps completed successfully.
- The smoke harness attempted all four server cases.
- Fetch passed; Filesystem, Memory, and Git failed as recorded above.
- Structured artifact: `iva-004-mcp-smoke-results` (artifact ID `16641705194`).

### Run #2 — diagnostic workflow revision

- URL: https://github.com/medissaoui711/Vibe_vendor/actions/runs/49031813018
- The workflow revision intended to expose nested exception details was registered as a failed run, but GitHub reported no jobs for that run.
- No test was executed in run #2, so it is not counted as a server test result.
- The current workflow file retains the diagnostic exception formatting for a subsequent Actions execution.

## 6. Safety and scope compliance

- [x] Executed on GitHub Actions `ubuntu-latest`, not the previous local environment.
- [x] Used Node.js 24.
- [x] Used the existing Filesystem and Memory `package-lock.json` files with `npm ci`.
- [x] Used the pinned Python lockfiles with `uv sync --locked --no-dev`.
- [x] Filesystem coverage was limited to the read-only `list_directory` operation; no filesystem mutation tool was invoked.
- [x] Memory test data was synthetic and isolated to a temporary `MEMORY_FILE_PATH`.
- [x] Git was confined to a temporary local repository; no commit, merge, reset, checkout, or remote operation was invoked.
- [x] Fetch was limited to process startup and `tools/list`; the `fetch` tool was not invoked.
- [x] No loopback, private, link-local, or cloud-metadata IP address was used.
- [x] No credentials, tokens, or sensitive URLs were supplied to the servers or test fixtures.
- [x] No Fetch SSRF/private-address protection was weakened.
- [x] No imported runtime source file was modified.
- [x] No IVA-005 or later task was started.

## 7. Final status

IVA-004-B produced one passing server smoke check (Fetch) and three failed server smoke checks (Filesystem, Memory, Git). The current failure evidence for the three servers is the captured exception-group message; the successful MCP response snapshots were not available in run #1. The workflow has been amended to retain nested exception details for a future Actions execution, but run #2 did not create a job and therefore supplied no additional test evidence.

This report does not claim that the three failed servers are functionally broken beyond the recorded test failures. Their failure stage and underlying nested exception remain unresolved. No work outside IVA-004-B is included.
