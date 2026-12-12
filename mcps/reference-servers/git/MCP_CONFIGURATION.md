<!-- Source repository: https://github.com/modelcontextprotocol/servers | Source file: src/git/README.md | Pinned commit: 172e0d52ae4add9ce7bbade3bfa842fce34157ce (2026-12-11) | License: MIT -->

# MCP Git server launch configuration

Always set `--repository`. Without it, the server can access any Git repository reachable by its process.

```json
{
  "mcpServers": {
    "git": {
      "command": "uvx",
      "args": ["mcp-server-git", "--repository", "/absolute/path/to/repository"]
    }
  }
}
```

This invokes the official published package; the vendored folder contains upstream documentation and launch configuration, not a local copy of runtime source.


## Local vendored runtime

The production source is also included at `mcps/reference-servers/runtime/src/git`. With Python 3.10+ and uv, run:

```bash
uv sync --locked --no-dev
uv run mcp-server-git --repository /absolute/path/to/approved/repository
```

Always set `--repository` to confine operations to the authorized repository.
