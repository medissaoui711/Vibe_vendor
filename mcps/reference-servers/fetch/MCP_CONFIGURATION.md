<!-- Source repository: https://github.com/modelcontextprotocol/servers | Source file: src/fetch/README.md | Pinned commit: 172e0d52ae4add9ce7bbade3bfa842fce34157ce (2026-12-11) | License: MIT -->

# MCP Fetch server launch configuration

The official README uses `uvx` to run the published Python package. Keep private-IP protections enabled; do not add `--allow-private-ips` without an explicit security review.

```json
{
  "mcpServers": {
    "fetch": {
      "command": "uvx",
      "args": ["mcp-server-fetch"]
    }
  }
}
```

This invokes the official published package; the vendored folder contains upstream documentation and launch configuration, not a local copy of runtime source.


## Local vendored runtime

The production source is also included at `mcps/reference-servers/runtime/src/fetch`. With Python 3.11.5+ and uv, run:

```bash
uv sync --locked --no-dev
uv run mcp-server-fetch
```

Keep upstream private-address, SSRF, URL/host allowlist and resource-limit protections enabled.
