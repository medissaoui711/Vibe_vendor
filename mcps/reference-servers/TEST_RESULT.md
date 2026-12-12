# MCP Reference Servers — IVA-004-C Diagnostic and Final Test Results

**Execution status:** PASS — all four bounded server smoke tests passed on the final diagnostic run.  
**Repository:** `medissaoui711/Vibe_vendor`  
**Scope authority:** `mcps/reference-servers/TEST_SCOPE.md`  
**Final GitHub Actions run:** [Run #9 — 49032688889](https://github.com/medissaoui711/Vibe_vendor/actions/runs/49032688889)  
**Final run commit:** `f03488d747a5d012df8b06023ad2151bcc5990bc`  
**Final run conclusion:** `success`  
**Workflow:** `.github/workflows/test-mcp-servers.yml`

## 1. Executive conclusion

IVA-004-C established that the three failures originally observed in run `49031718165` were caused by the smoke-test harness, not by the Filesystem, Memory, or Git server implementations.

The decisive evidence is the final run: after correcting the harness, Filesystem, Memory, Git, and Fetch all passed their defined bounded checks. The final workflow run completed with a successful conclusion.

The original diagnostic symptom, `ExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)`, was a wrapper around exceptions thrown by the test client code. The nested traceback in diagnostic run #8 identified the actual error:

```text
AttributeError: 'CallToolResult' object has no attribute 'isError'. Did you mean: 'is_error'?
```

The MCP Python SDK's `CallToolResult` exposes `is_error`, not `isError`. The harness had used the wrong attribute after receiving a tool result. The call had reached the MCP client response-handling code; this was not a server-side exception.

## 2. Workflow diagnostic changes

Only `.github/workflows/test-mcp-servers.yml` was changed for diagnostic/test-harness work. No original server source code was changed.

The workflow now:

- Prints the exact executable and argument vector for each server.
- Captures the server's stderr stream.
- Taps the MCP stdio read stream to retain stdout protocol frames without consuming or changing the protocol messages.
- Prints complete exception tracebacks, including nested `ExceptionGroup` sub-exceptions.
- Stores command, stdout, stderr, error, and response snapshot fields in the structured test artifact.
- Does not silently swallow exceptions.
- Retains the bounded safety restrictions from `TEST_SCOPE.md`.

### Diagnostic harness iterations

The following intermediate runs were used to correct the diagnostic harness itself. They are not counted as final server test results.

| Run | Run ID | Finding |
|---|---:|---|
| #6 | `49032471149` | The first stream tee did not implement the async context-manager protocol; the capture code also called `getvalue()` on a temporary file stream. Both were test-harness instrumentation defects. |
| #7 | `49032545148` | The stream tee also needed to implement async iteration. The captured nested exception exposed the MCP result-field mismatch described below. |
| #8 | `49032614266` | The complete nested traceback identified the harness's incorrect `result.isError` attribute. |
| #9 | `49032688889` | After the harness corrections, all four bounded smoke tests passed. |

## 3. Full nested exception evidence

Run #8 showed the same innermost error in Filesystem, Memory, and Git. The following is the complete innermost traceback for the Filesystem case as emitted by the diagnostic harness:

```text
Traceback (most recent call last):
  File "/home/runner/work/_temp/iva004_mcp_smoke.py", line 76, in execute_server
    snapshot["operation"] = await operation(session)
                            ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/_temp/iva004_mcp_smoke.py", line 137, in operation
    response = await call(
               ^^^^^^^^^^^
  File "/home/runner/work/_temp/iva004_mcp_smoke.py", line 24, in call
    if result.isError:
       ^^^^^^^^^^^^^^
  File "/home/runner/work/Vibe_vendor/Vibe_vendor/mcps/reference-servers/runtime/src/git/.venv/lib/python3.12/site-packages/pydantic/main.py", line 1110, in __getattr__
    raise AttributeError(f'{type(self).__name__!r} object has no attribute {item!r}')
AttributeError: 'CallToolResult' object has no attribute 'isError'. Did you mean: 'is_error'?
```

The corresponding Memory traceback reached the same `call()` line while invoking `create_entities`; the Git traceback reached the same line while invoking `git_status`. In all three cases, the innermost exception was the same test-client `AttributeError`.

**Correction applied:** changed the harness check from `result.isError` to `result.is_error`. This is a test harness compatibility correction; no server implementation was modified.

The intermediate diagnostic instrumentation failures were also test-side:
- Run #6: `TypeError: 'TeeReadStream' object does not support the asynchronous context manager protocol`; and `AttributeError: '_io.TextIOWrapper' object has no attribute 'getvalue'`.
- Run #7: `TypeError: 'async for' requires an object with __aiter__ method, got TeeReadStream`.

These errors explain why the first diagnostic attempts did not yet provide a reliable server verdict. They were corrected before the final run.

## 4. Final run #9 — execution environment

- Runner: `ubuntu-latest` (GitHub Actions reported Ubuntu 26.04.1 LTS).
- Node.js: `24.22.3`.
- Python: `3.12.16`.
- uv: `0.13.15`.
- Filesystem dependencies/build: `npm ci` — success.
- Memory dependencies/build: `npm ci` — success.
- Git dependencies: `uv sync --locked --no-dev` — success.
- Fetch dependencies: `uv sync --locked --no-dev` — success.
- Harness preparation: success.
- Bounded smoke-test step: success.
- Outcome enforcement step: success.
- Workflow run conclusion: success.

## 5. Final per-server results

| Server | Exact launch command | Required operation | Result | Internal error |
|---|---|---|---|---|
| Filesystem | `node mcps/reference-servers/runtime/src/filesystem/dist/index.js <temporary-fixture>` | `tools/list`; read-only `list_directory` | PASS | None |
| Memory | `node mcps/reference-servers/runtime/src/memory/dist/index.js` with temporary `MEMORY_FILE_PATH` | `tools/list`; synthetic `create_entities`; read-back with `open_nodes` | PASS | None |
| Git | `uv run --project mcps/reference-servers/runtime/src/git --no-sync mcp-server-git --repository <temporary-repo>` | `tools/list`; read-only `git_status` | PASS | None |
| Fetch | `uv run --project mcps/reference-servers/runtime/src/fetch --no-sync mcp-server-fetch` | `tools/list` only | PASS | None |

### 5.1 Filesystem

- Exact command recorded in Actions:
  `node /home/runner/work/Vibe_vendor/Vibe_vendor/mcps/reference-servers/runtime/src/filesystem/dist/index.js /tmp/iva004-filesystem-jacq9kqi`
- MCP initialization completed.
- `tools/list` advertised `list_directory`.
- The read-only `list_directory` call returned the sentinel:
  `[FILE] iva004-read-only-sentinel.txt`
- Server stderr diagnostic:
  `Secure MCP Filesystem Server running on stdio`
- No filesystem mutation tool was invoked.
- Result: **PASS; no internal exception.**

### 5.2 Memory

- Exact command recorded in Actions:
  `node /home/runner/work/Vibe_vendor/Vibe_vendor/mcps/reference-servers/runtime/src/memory/dist/index.js`
- `MEMORY_FILE_PATH` pointed to a file in a disposable temporary directory.
- `tools/list` advertised `create_entities` and `open_nodes`.
- Created only the synthetic entity `iva004-actions-smoke-entity` with observation `synthetic smoke-test observation; no personal data`.
- `open_nodes` returned that entity and its observation.
- Server stderr diagnostic:
  `Knowledge Graph MCP Server running on stdio`
- The temporary memory file and directory were removed by cleanup.
- Result: **PASS; no internal exception.**

### 5.3 Git

- Exact command recorded in Actions:
  `uv run --project /home/runner/work/Vibe_vendor/Vibe_vendor/mcps/reference-servers/runtime/src/git --no-sync mcp-server-git --repository /tmp/iva004-git-p__up4vc/repo`
- The server was confined to a newly initialized temporary local repository.
- `tools/list` advertised `git_status`.
- `git_status` returned:
  `Repository status: On branch master; No commits yet; nothing to commit`.
- No commit, merge, reset, checkout, push, or remote operation was invoked.
- Result: **PASS; no internal exception.**

### 5.4 Fetch

- Exact command recorded in Actions:
  `uv run --project /home/runner/work/Vibe_vendor/Vibe_vendor/mcps/reference-servers/runtime/src/fetch --no-sync mcp-server-fetch`
- `tools/list` advertised exactly the expected `fetch` tool.
- The `fetch` tool was not invoked.
- Stderr contained only environment warnings about the deprecated `tool.uv.dev-dependencies` field and the existing active Git virtual environment not matching the Fetch project environment. These did not prevent startup or tool discovery.
- Result: **PASS; no internal exception.**

## 6. Root-cause determination

**Determination: the earlier Filesystem, Memory, and Git failures were caused by the test harness.**

Evidence:
1. The nested traceback locates the innermost exception in the harness's `call()` function, at `if result.isError:`.
2. Pydantic reports that `CallToolResult` has no `isError` attribute and explicitly identifies `is_error` as the available property.
3. The exception occurred after a tool response had reached the MCP client.
4. The harness was corrected to use `result.is_error`.
5. The final run then completed all three representative operations successfully, while Fetch also passed its discovery-only scope.
6. No original server source file was changed.

The original run #1 did not preserve the inner exception, so the attribution is based on the reproduced and fully captured harness exception in run #8 together with the successful corrected run #9. This is strong direct evidence of the harness defect; it is not a claim that every possible server behavior has been exhaustively tested.

## 7. Safety and scope compliance

- [x] All test execution took place in GitHub Actions.
- [x] Node.js 24 and Python 3.12 were used.
- [x] Existing lockfiles were used for `npm ci` and `uv sync --locked --no-dev`.
- [x] Filesystem coverage remained read-only and confined to its temporary fixture.
- [x] Memory used only a temporary store and synthetic, non-personal test data.
- [x] Git used only a temporary local repository and the read-only `git_status` tool.
- [x] Fetch was limited to startup and `tools/list`; the Fetch tool was not invoked.
- [x] No private/loopback/link-local/cloud-metadata destination was supplied.
- [x] No credentials, tokens, or sensitive URLs were supplied.
- [x] No original Filesystem, Memory, Git, or Fetch server source code was modified.
- [x] No new repository file was added by IVA-004-C.
- [x] No IVA-005 work was started.

## 8. Repository inventory

No file was added or removed. The existing path inventories were rechecked against the complete GitHub tree:

| Inventory | Count |
|---|---:|
| Actual tracked Git blobs | 187 |
| `registry.json` entries | 187 |
| `SOURCES.md` path rows | 187 |

Set comparison results:
- Actual paths missing from Registry: none.
- Registry paths missing from actual tree: none.
- Actual paths missing from Sources: none.
- Sources paths missing from actual tree: none.
- Duplicate Registry paths: none.
- Duplicate Sources paths: none.

**Final count: 187 = 187 = 187.**

## 9. Final status

IVA-004-C is complete. The workflow contains the requested diagnostic behavior, the nested test-harness failure was identified and corrected, and final GitHub Actions run #9 passed all four bounded smoke tests.

No IVA-005 or later task was executed.
