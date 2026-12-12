<!-- Source repository: https://github.com/Graphify-Labs/graphify | Source file: README.md | Pinned commit: 464e551a0dea57f821965c5b2085ab0aa99dfc53 (2026-12-12) | License: Apache-2.0 (repository; legacy portions may remain MIT) -->

# Graphify setup and configuration reference

The upstream README identifies the official PyPI package as `graphifyy` (two trailing y characters); the CLI command remains `graphify`.

```bash
uv tool install graphifyy
# or
pipx install graphifyy
```

The official configuration reference (environment variables and tuning) is maintained at https://docs.graphify.com/reference/configuration. The upstream README documents platform-specific integrations, including `graphify install` and `graphify <platform> install`. Choose only the platform integration required by the target agent. No installation command is run during vendoring.
