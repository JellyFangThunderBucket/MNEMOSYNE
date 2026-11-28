# MNEMOSYNE

I kept forgetting to get the confirmation email from OpenAI to export my conversations in ChatGPT, and it got annoying, so this is my solution to that problem for myself

## Features

- Catalog discovery, selective acquisition and forgiving local search.
- Expandable message inspector, raw JSON, branch comparisons and code vault.
- ATLAS: interactive graph of word co-occurrence, with dates, physics and evidence links.
- Local notes, tags, favorites and optional encrypted backups.
- Light, dark and system appearance; compact mobile workspace.

## Install (private testing)

Download the extension-only ZIP from the prepared release assets. In Orion, enable third-party extensions, open Extensions, tap + and choose file-based installation. Select the ZIP without extracting it. On Chromium desktop browsers, extract it and load the directory containing `manifest.json` as an unpacked extension. Back up existing data before updates. A signed-in ChatGPT web tab is needed for live retrieval; local archive functions work offline.

## Important limitations

This is an independent experimental project, not affiliated with OpenAI or Orion. Live retrieval uses undocumented ChatGPT endpoints and requires a review of applicable terms and authorization before public distribution. Compatibility and completeness are not guaranteed. Do not bypass access restrictions or rate limits. No automatic conversation-body download or catalog scan on startup. Asset references are not media backups. Local IndexedDB is unencrypted; encrypted backup files are optional. Read [PRIVACY.md](PRIVACY.md) and [SECURITY.md](SECURITY.md).

## Development

Runtime source is in `extension/`; no npm dependencies. Run `node --test tests/*.test.cjs` with Node 22 or newer. Run `node --check` for each extension JavaScript file. Browser tests use Python Playwright and Chromium at `/usr/bin/chromium`; most use synthetic data and mocked storage. Live Orion and full backup restoration need separate verification.

Run `python3 scripts/package.py` to build a root-layout installable ZIP and SHA-256 checksum in `dist/`. See [CHANGELOG.md](CHANGELOG.md) for release history. A public release and software license remain pending owner approval and security/terms review.
