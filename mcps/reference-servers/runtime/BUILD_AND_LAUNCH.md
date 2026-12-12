<!-- Maintained in Vibe_vendor. Runtime source pinned to https://github.com/modelcontextprotocol/servers/tree/172e0d52ae4add9ce7bbade3bfa842fce34157ce (2026-12-11). File-specific license notices are present in each vendored file. -->

# MCP Reference Servers — Local Runtime

This directory contains the selected production runtime files for Filesystem, Memory, Git and Fetch. It intentionally excludes upstream tests, `node_modules`, `dist`, `.git`, CI workflows and unrelated servers.

## Layout

- `src/filesystem`: TypeScript Filesystem server package.
- `src/memory`: TypeScript Memory server package.
- `src/git`: Python Git server package.
- `src/fetch`: Python Fetch server package.
- `tsconfig.json`: shared TypeScript compiler settings.

## Requirements

- Filesystem and Memory: Node.js 24 or newer, npm.
- Git: Python 3.10 or newer, uv.
- Fetch: Python 3.11.5 or newer, uv.

## Build and run

### Filesystem

Run from `runtime/src/filesystem`:

```bash
npm install
npm run build
node dist/index.js /absolute/path/to/approved/workspace
```

Pass only explicitly approved directories. Add read-only flags for any path that must not be modified. Do not grant the agent an unrestricted home or root directory.

### Memory

Run from `runtime/src/memory`:

```bash
npm install
npm run build
MEMORY_FILE_PATH=/absolute/path/to/persistent/memory.jsonl node dist/index.js
```

Create the parent directory first and protect the memory file as persistent user/project data.

### Git

Run from `runtime/src/git`:

```bash
uv sync --locked --no-dev
uv run mcp-server-git --repository /absolute/path/to/approved/repository
```

Always provide `--repository` to confine Git operations to the intended repository.

### Fetch

Run from `runtime/src/fetch`:

```bash
uv sync --locked --no-dev
uv run mcp-server-fetch
```

Retain upstream private-address and SSRF protections. Do not enable private-IP access or weaken URL/host validation without a separate security review.

## Integration notes

The parent directories `filesystem`, `git`, `fetch` and `memory` also retain the upstream documentation and client launch examples. The files in this `runtime` tree are the vendored source package inputs; generated `dist` output and installed dependencies are deliberately not committed.

No build or runtime execution was performed during this source transfer. The instructions above describe the commands for the downstream builder/operator to execute and verify.

## Reproducibility and test-scope notes

- The vendored Filesystem and Memory package directories do not include an upstream `package-lock.json`. Until a reviewed lockfile is generated and committed for each package, `npm install` resolves dependency ranges at install time and is not equivalent to a locked, repeatable install. A downstream integration should generate and review package lockfiles, then use `npm ci` for reproducible builds.
- The imported runtime intentionally excludes upstream test suites and fixtures. The package manifests may expose test scripts, but the selected vendored tree does not contain the upstream tests needed to execute the full upstream test suite. Do not interpret a successful compile as a passing upstream test suite.
- Python Git and Fetch retain their upstream `uv.lock` files; use `uv sync --locked` as shown above.
