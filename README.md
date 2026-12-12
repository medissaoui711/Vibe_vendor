# Vibe Vendor

Vibe Vendor هو مستودع تجميعي Curated Registry، يجمع ويخزّن أفضل الملفات الجاهزة في مكان واحد.

## Source and license integrity

- This repository stores selected reusable files, not complete mirrors or GitHub Forks.
- Upstream file bodies are retained; provenance headers or format-safe metadata fields are added where required.
- Original source licenses are retained under `licenses/<source-id>/LICENSE`.
- Source repository URLs, original paths, destination paths, and license notes are recorded in [SOURCES.md](SOURCES.md).
- Review each source repository and its license before redistributing or adapting an individual asset.
- Some files are reference material or partial components and may require dependencies from their original project.
- The four selected MCP reference servers (Filesystem, Git, Fetch and Memory) include a curated production-source runtime under `mcps/reference-servers/runtime/`; build and launch instructions are in `BUILD_AND_LAUNCH.md`.

See [registry.json](registry.json) for the import batch metadata.
