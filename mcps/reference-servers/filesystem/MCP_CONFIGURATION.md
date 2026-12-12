<!-- Source repository: https://github.com/modelcontextprotocol/servers | Source file: src/filesystem/README.md | Pinned commit: 172e0d52ae4add9ce7bbade3bfa842fce34157ce (2026-12-11) | License: CC-BY-4.0 (documentation) -->

# MCP Filesystem server launch configuration

Pass only directories the agent is authorized to access. Avoid broad home or root paths.

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/absolute/path/to/allowed/directory"]
    }
  }
}
```

This invokes the official published package; the vendored folder contains upstream documentation and launch configuration, not a local copy of runtime source.


## Local vendored runtime

The production source is also included at `mcps/reference-servers/runtime/src/filesystem` in this repository. With Node.js 24+, run from that directory:

```bash
npm install
npm run build
node dist/index.js /absolute/path/to/approved/workspace
```

Pass only approved directories; use read-only options where appropriate. Do not grant broad home/root access.
