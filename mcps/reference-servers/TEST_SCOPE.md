<!-- Maintained in Vibe_vendor. Scope only; no tests or builds were executed while authoring this document. -->

# MCP Reference Servers — IVA-003 Test Scope

**Status:** Scope defined; execution deferred.  
**Repository area:** `mcps/reference-servers/`  
**Servers covered:** Filesystem, Memory, Git, Fetch.  
**Next execution boundary:** IVA-004 only, after explicit authorization.

## 1. Purpose and boundary

This document defines the smallest safe smoke-test set that can demonstrate that each vendored MCP server starts, speaks MCP over stdio, and responds to a representative request where that can be done without external services or real user data.

IVA-003 is documentation and test-scope definition only. It does not install dependencies, compile TypeScript, synchronize Python environments, start a server, invoke an MCP tool, or run a test suite.

The runtime source tree intentionally omits upstream test suites, fixtures, `node_modules`, and generated `dist` output. A smoke test defined here is not a substitute for the upstream unit/integration suite or a security audit.

## 2. Shared smoke-test contract

For each server, the eventual smoke-test harness should:

1. Use an isolated temporary directory created for that test run. Do not point any server at a home directory, production checkout, customer workspace, or persistent user-data directory.
2. Start the server as a child process over **stdio** using the runtime package's documented entry point.
3. Connect an MCP client and complete the supported protocol's initial discovery/initialization exchange.
4. Call `tools/list` and assert that the expected tool is advertised.
5. Invoke only the single low-risk tool call listed for that server, except Fetch where the safe baseline stops at `tools/list`.
6. Assert a successful protocol result and a small, deterministic expected result. Capture stdout as protocol transport only; diagnostic output belongs on stderr.
7. Close the client and stop the child process in a `finally`/cleanup path. Remove only the test-created temporary fixture.

**Pass condition:** the process remains alive through the request, the MCP exchange completes without a protocol error, the expected tool is listed, and the representative response matches the fixture expectation.

**Fail condition:** startup exits unexpectedly, the handshake or `tools/list` fails, the expected tool is absent, the representative call returns an error, or the fixture assertion fails.

Use the exact dependency installation/build procedure documented in `runtime/BUILD_AND_LAUNCH.md` before a later execution. Those preparation steps are not part of IVA-003 and were not run here.

## 3. Per-server minimum tests and exclusions

### 3.1 Filesystem

**Runtime:** `runtime/src/filesystem`  
**Runtime requirements:** Node.js 24+, npm.  
**Launch shape (for a later run):**

```bash
node dist/index.js /absolute/path/to/temporary-fixture
```

The fixture path must be the only allowed directory supplied to the server.

**Minimum test to include**

- Start the stdio server with one temporary fixture directory containing a known sentinel file.
- Complete MCP initialization/discovery and call `tools/list`.
- Assert that `list_directory` is advertised.
- Call `list_directory` with the fixture directory as `path`.
- Assert that the sentinel filename appears in the result.
- Stop the server and delete the temporary fixture.

This demonstrates startup, MCP tool discovery, and one read-only filesystem operation without modifying existing files.

**Do not include in this smoke test**

- `write_file`, `append_file`, `edit_file`, `move_file`, `copy_file`, delete, or directory-creation calls: they are not needed to establish the minimal read path and create unnecessary mutation risk.
- Path traversal, symlink races, junction swaps, invalid UTF-8 names, Windows reserved names, and cross-platform permission edge cases: these are security/platform regression tests, not the one-call startup smoke test.
- Large-file, recursive-tree, concurrency, or performance tests: these require separate resource and benchmark criteria.
- Access to real project, home, or system directories: the test must stay inside its disposable fixture.

### 3.2 Memory

**Runtime:** `runtime/src/memory`  
**Runtime requirements:** Node.js 24+, npm.  
**Launch shape (for a later run):**

```bash
MEMORY_FILE_PATH=/absolute/path/to/temporary/memory.jsonl node dist/index.js
```

Set `MEMORY_FILE_PATH` to a file inside a disposable temporary directory. Do not use the default or any existing persistent memory file.

**Minimum test to include**

- Start the stdio server with the isolated `MEMORY_FILE_PATH`.
- Complete MCP initialization/discovery and call `tools/list`.
- Assert that `create_entities` and `open_nodes` are advertised.
- Call `create_entities` with one uniquely named test entity, a test entity type, and one non-sensitive test observation.
- Call `open_nodes` for that exact entity name and assert that the entity and observation are returned.
- Stop the server; remove the temporary memory file and its temporary parent directory.

This verifies a minimal write/read round trip against a disposable store. The test must not use real memories, customer facts, credentials, or personal data.

**Do not include in this smoke test**

- Calls to `delete_entities`, `delete_observations`, or `delete_relations` against any pre-existing data: destructive behavior is not needed for the smoke test.
- Migration, corruption recovery, locking contention, concurrent writers, crash consistency, large-graph behavior, or long-running persistence tests: these need dedicated fixtures and acceptance criteria.
- Reuse of a real `MEMORY_FILE_PATH` or an existing knowledge graph: the smoke test must be fully disposable.
- Assertions about semantic quality of generated memories: this server stores caller-supplied graph data; semantic evaluation is outside this technical smoke scope.

### 3.3 Git

**Runtime:** `runtime/src/git`  
**Runtime requirements:** Python 3.10+, uv.  
**Launch shape (for a later run):**

```bash
uv run mcp-server-git --repository /absolute/path/to/temporary-git-repository
```

Prepare a new local Git repository inside a temporary directory before launching the server. Always pass `--repository` so tool access is confined to that repository.

**Minimum test to include**

- Create a disposable local repository with `git init`; no remote is required.
- Start the stdio server with `--repository` set to that repository root.
- Complete MCP initialization/discovery and call `tools/list`.
- Assert that `git_status` is advertised.
- Call `git_status` with `repo_path` equal to the exact temporary repository path.
- Assert that a valid repository-status response is returned.
- Stop the server and remove the temporary repository.

This verifies startup, tool discovery, repository opening, and a read-only Git operation without committing, checking out, merging, or contacting a remote.

**Do not include in this smoke test**

- `git_add`, `git_commit`, `git_reset`, `git_checkout`, `git_merge`, or branch creation: these mutate repository state and are unnecessary for the minimum proof.
- Remote fetch/push, authenticated remotes, GitHub credentials, signing, hooks, submodules, LFS, or partial-clone behavior: these introduce external dependencies, secrets, or repository-specific execution.
- Untrusted repositories, hostile Git configuration, hooks, filters, and merge drivers: the upstream server follows Git's own trust model; adversarial repository testing requires a separately designed security environment.
- Tests against the Vibe_vendor checkout itself or any customer repository: only a newly created temporary repository is permitted.

### 3.4 Fetch

**Runtime:** `runtime/src/fetch`  
**Runtime requirements:** Python 3.11.5+, uv.  
**Launch shape (for a later run):**

```bash
uv run mcp-server-fetch
```

**Minimum safe smoke test to include now in the test plan**

- Start the stdio server.
- Complete MCP initialization/discovery and call `tools/list`.
- Assert that the `fetch` tool is advertised with its URL input.
- Close the client and stop the server without invoking `fetch`.

This proves that the process starts and exposes the expected MCP interface. **It does not prove that an HTTP fetch succeeds.** The server exposes a fetch operation that can reach arbitrary internet hosts, and its request path includes DNS, redirects, robots.txt, response parsing, and SSRF protections.

**Do not include in this smoke test**

- A request to a live public URL: it depends on external DNS, network availability, remote server behavior, robots.txt policy, and mutable content.
- A request to localhost, loopback, private, link-local, or cloud-metadata addresses: the server refuses these by default as an SSRF protection. Do not pass `--allow-private-ips` or weaken that protection to make a smoke test pass.
- Authenticated URLs, cookies, API tokens, proxy credentials, or URLs containing secrets: no credentials or sensitive data belong in test fixtures or logs.
- Redirect-chain, DNS-rebinding, oversized-body, decompression-bomb, timeout, encoding, robots.txt, and concurrency scenarios: these are dedicated security/reliability tests and need controlled fixtures.
- An improvised network mock that bypasses the server's normal safeguards: any future deterministic fetch-function test must use an explicit, reviewed test seam and preserve the production SSRF checks.

**Deferred functional coverage:** a later, separately approved test design may use a deterministic in-process HTTP transport/mock at the fetch-client boundary to verify HTML/Markdown extraction without contacting the public internet. This is not part of the current smoke baseline and must not disable or bypass production destination validation.

## 4. Cross-server exclusions

The following are intentionally outside this minimum scope for all four servers:

- Full upstream unit, integration, end-to-end, or conformance suites. The vendored runtime tree does not contain the upstream test suites and fixtures.
- Full build, packaging, distribution, container-image, deployment, or production-readiness validation.
- Performance, load, soak, stress, memory-leak, and concurrency benchmarks.
- Comprehensive protocol-version compatibility testing across all historical and current clients.
- Security penetration testing, fuzzing, race-condition testing, and platform-specific filesystem/Git edge-case matrices.
- External service availability, live websites, remote Git servers, and authenticated integrations.
- Any use of production files, user workspaces, customer information, secrets, or persistent Memory stores.

These exclusions are deliberate: IVA-003 defines a bounded and safe minimum, not a substitute for the separate build/test execution phase or a complete assurance program.

## 5. Planned smoke-test matrix

| Server | Process startup | MCP `tools/list` | One representative operation | External network |
|---|---|---|---|---|
| Filesystem | Required | Required | `list_directory` on a temporary fixture | Not required |
| Memory | Required | Required | `create_entities` then `open_nodes` on a temporary store | Not required |
| Git | Required | Required | `git_status` on a temporary local repository | Not required |
| Fetch | Required | Required | None in the safe baseline; `fetch` invocation deferred | Not permitted in this smoke test |

## 6. Handoff and execution gate

IVA-003 is complete when this scope is committed and the repository inventories are reconciled. No test result is implied by this document.

Before any later execution, the operator must:

1. Obtain explicit authorization for IVA-004.
2. Prepare dependencies and build artifacts using the pinned lockfiles and the runtime build guide.
3. Use disposable fixtures exactly as specified above.
4. Preserve Fetch's default private-address/SSRF protections.
5. Record each test's command, environment/runtime versions, expected result, actual result, exit status, and cleanup outcome.
6. Report skipped tests separately; never report a skipped or unrun test as passed.

**IVA-004 has not been started. No build, installation, server startup, MCP tool call, or test was executed while defining this scope.**
