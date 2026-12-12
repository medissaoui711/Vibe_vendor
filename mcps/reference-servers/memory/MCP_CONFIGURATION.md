<!-- Source repository: https://github.com/modelcontextprotocol/servers | Source file: src/memory/README.md | Pinned commit: 172e0d52ae4add9ce7bbade3bfa842fce34157ce (2026-12-11) | License: CC-BY-4.0 (documentation) -->

# MCP Memory server launch configuration

Set `MEMORY_FILE_PATH` to an absolute, durable path outside the npx cache or `node_modules`. The directory must already exist.

```json
{
  "mcpServers": {
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"],
      "env": {
        "MEMORY_FILE_PATH": "/absolute/path/to/persistent/memory.jsonl"
      }
    }
  }
}
```

This invokes the official published package; the vendored folder contains upstream documentation and launch configuration, not a local copy of runtime source.
