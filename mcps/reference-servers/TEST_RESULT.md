# MCP Reference Servers — IVA-004 Test Results

**Execution status:** BLOCKED — tests were not executed  
**Repository:** `medissaoui711/Vibe_vendor`  
**Scope authority:** `mcps/reference-servers/TEST_SCOPE.md`  
**Execution date:** 2026-12-13  
**Repository snapshot inspected:** `main`, tree SHA `266bee55540632c7d8c7178120ab4dff6916ad65`

## 1. Executive result

IVA-004 was started as an execution attempt, but the isolated runtime could not be prepared. The repository could not be cloned into the execution container because DNS resolution for the public GitHub host failed. The available Node.js runtime is also below the documented minimum for both TypeScript servers.

No MCP server process was started, no MCP initialization or `tools/list` request was sent, and no server tool was invoked. Therefore, all four server outcomes are **BLOCKED / NOT EXECUTED**, not passed and not functional failures. No MCP response snapshots exist; the absence is recorded explicitly rather than fabricating output.

## 2. Environment evidence

| Item | Observed value | Required / consequence |
|---|---|---|
| Node.js | `v22.16.0` | Filesystem and Memory require Node.js 24+; prerequisite not met |
| npm | `10.9.2` | Present; does not resolve the Node.js version mismatch |
| Python | `3.13.5` | Meets Git (3.10+) and Fetch (3.11.5+) minimums |
| uv | `0.10.0` | Present |
| Git | `2.47.3` | Present |
| Repository checkout | Not available in container | `git clone --depth 1 https://github.com/medissaoui711/Vibe_vendor.git /tmp/Vibe_vendor_iva004` failed: `Could not resolve host: github.com` |

The GitHub-connected read-only inspection was able to retrieve the authoritative scope, runtime guide, manifests, registry, sources ledger, and repository tree. That read-only inspection did not stage a local source checkout and is not a substitute for running the servers in the isolated container.

## 3. Per-server results

### 3.1 Filesystem

**Result: BLOCKED — NOT EXECUTED**

- Scope-required checks: stdio startup; MCP initialization; `tools/list`; read-only `list_directory` against a temporary fixture.
- Blocking evidence: Node.js `v22.16.0` is below the documented Node.js 24+ requirement. The repository checkout was also unavailable because GitHub DNS resolution failed.
- Error: `Node.js 24+ required; available v22.16.0`. Repository staging error: `Could not resolve host: github.com`.
- MCP response snapshot: **None — server was not started; no protocol response was received.**
- Safety: no Filesystem tool was invoked; no file or directory was created, written, moved, or deleted by the server.

### 3.2 Memory

**Result: BLOCKED — NOT EXECUTED**

- Scope-required checks: stdio startup with a temporary `MEMORY_FILE_PATH`; MCP initialization; `tools/list`; create one synthetic entity; read it back; remove only the temporary memory file.
- Blocking evidence: Node.js `v22.16.0` is below the documented Node.js 24+ requirement. The repository checkout was also unavailable because GitHub DNS resolution failed.
- Error: `Node.js 24+ required; available v22.16.0`. Repository staging error: `Could not resolve host: github.com`.
- MCP response snapshot: **None — server was not started; no protocol response was received.**
- Safety: no Memory tool was invoked; no real or synthetic memory data was written; no memory file was created or deleted.

### 3.3 Git

**Result: BLOCKED — NOT EXECUTED**

- Scope-required checks: create a temporary local Git repository; start with `--repository`; MCP initialization; `tools/list`; read-only `git_status`.
- Runtime versions: Python `3.13.5`, uv `0.10.0`, and Git `2.47.3` are present and meet the documented version minimums.
- Blocking evidence: the repository source and its locked Python environment could not be staged in the isolated container because GitHub DNS resolution failed. No dependency synchronization was attempted without the source checkout.
- Error: `Could not resolve host: github.com`.
- MCP response snapshot: **None — server was not started; no protocol response was received.**
- Safety: no Git MCP tool was invoked; no commit, merge, reset, checkout, branch mutation, or remote operation was performed. No temporary repository was created.

### 3.4 Fetch

**Result: BLOCKED — NOT EXECUTED**

- Scope-required checks: stdio startup; MCP initialization; `tools/list` only. Calling the `fetch` tool is expressly excluded.
- Runtime versions: Python `3.13.5` and uv `0.10.0` meet the documented version minimums.
- Blocking evidence: the repository source and its locked Python environment could not be staged in the isolated container because GitHub DNS resolution failed. No dependency synchronization was attempted without the source checkout.
- Error: `Could not resolve host: github.com`.
- MCP response snapshot: **None — server was not started; no protocol response was received.**
- Safety: the Fetch MCP tool was not invoked. No live page was requested; no loopback, private, link-local, or metadata IP address was used; no private-IP protection was changed.

## 4. Consolidated result matrix

| Server | Result | Observation |
|---|---|---|
| Filesystem | BLOCKED — NOT EXECUTED | Node.js 24+ unavailable (v22.16.0); repository checkout blocked by GitHub DNS failure; no MCP response |
| Memory | BLOCKED — NOT EXECUTED | Node.js 24+ unavailable (v22.16.0); repository checkout blocked by GitHub DNS failure; no MCP response |
| Git | BLOCKED — NOT EXECUTED | Python/uv/Git versions meet minimums, but source checkout could not be staged; no MCP response |
| Fetch | BLOCKED — NOT EXECUTED | Python/uv versions meet minimums, but source checkout could not be staged; Fetch tool was not invoked |

## 5. Safety and scope compliance

- [x] Used `TEST_SCOPE.md` as the sole test-scope authority.
- [x] Did not invoke any Filesystem write, append, edit, move, copy, delete, or directory-creation operation.
- [x] Did not use real data in Memory; no Memory data was written.
- [x] Did not commit, merge, reset, checkout, or mutate a Git repository.
- [x] Did not invoke the Fetch `fetch` tool or request a live page.
- [x] Did not use loopback, private, link-local, or cloud-metadata IP addresses.
- [x] Did not provide credentials, tokens, or sensitive URLs.
- [x] Did not weaken Fetch SSRF/private-address protections.
- [x] Did not run builds, tests, or dependency installation after the environment preflight failed.
- [x] Did not modify imported runtime source files.
- [x] Did not start any of IVA-005 or later work.

## 6. Cleanup

No test fixture, temporary Memory file, or temporary Git repository was created because no server test reached the fixture-creation stage. The failed clone did not produce a usable repository checkout. No persistent repository data was changed by the test attempt.

## 7. Inventory reconciliation

One project-authored result document was added:

- `mcps/reference-servers/TEST_RESULT.md`

The machine-readable registry and source ledger were updated to include this document. Final inventory verification is recorded in the completion response; the expected repository inventory is 186 tracked files.

## 8. Final status

IVA-004 is **documented but not functionally verified**. The four required smoke tests remain unexecuted. A future retry requires an isolated environment with Node.js 24+, the repository source available locally, and the pinned dependencies available for installation. This report makes no claim that any server starts or responds successfully.
