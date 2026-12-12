<!-- Source repository: https://github.com/upstash/context7 | Source file: plugins/agent-plugins/context7/mcp.json | Pinned commit: bd79dd99ee929d0dacd0265d69255c8955529b11 (2026-12-11) | License: MIT -->

# Context7 MCP configuration

The pinned upstream plugin uses the remote Streamable HTTP endpoint with OAuth 2.1. No API key or secret is embedded.

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
  "mcpServers": {
    "context7": {
      "type": "streamable-http",
      "url": "https://mcp.context7.com/mcp/oauth"
    }
  }
}
```
