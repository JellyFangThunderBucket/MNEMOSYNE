# Release history

## 0.5.5

- Wider command palette button.
- Scrollable commands without a search input.
- Root-level manifest in installation ZIP.

# MNEMOSYNE 0.5.4 — Recursive disclosure

Expand loaded opens message nodes, conversation fields, content, metadata, message fields and nested disclosure nodes. Collapse loaded closes all levels. Expansion opens up to 250 closed sections per click for mobile responsiveness; repeat to continue. Existing Show more message, field and source pagination remains manual. No new permissions, database or network changes. Back up before updating.

# MNEMOSYNE 0.5.3 — Streamlined

Install the extension ZIP from Orion’s file-based extension installer. Back up before upgrading. Keep an authenticated ChatGPT tab open for live search and retrieval; automatic connection remains on by default. No automatic scans or conversation body downloads are introduced.

## Changes since 0.5.2
- Single header connection/reconnect control and manifest-derived version. Removed redundant footer and decorative headings.
- Pause appears only during cancellable catalog/retrieval work; progress appears during retrieval. Empty queues and single-page pagination do not occupy space.
- Batch limit lives next to the selection actions. Download button carries the count; a separate warning appears only when over limit. Offline and ineligible selection controls are hidden.
- No-effect capture, archived, language, snapshot and branch controls are hidden where applicable. Graph source/scope choices reflect available data.
- Markdown export lives in Source; JSON export lives in JSON. Literal JSON is disclosed on demand. Message tools only appear on Elements; Diff appears when alternate leaves exist.
- Backups/import grouped under Tools. All formats and diagnostics retained.
- Live actions cannot silently switch a selected offline archive to a connected account.
- Same database schema, permissions, capture logic, theme and graph engine as 0.5.2.

Tests: 40 Node tests; seven network-free Chromium DOM suites (including four automatic-connection scenarios). Live Orion and full persistent-storage integration not revalidated.

## Prior ATLAS documentation (historical; some labels have moved)
# MNEMOSYNE 0.5.0 — ATLAS

Install the extension-only ZIP in Orion, preferably as an in-place update after exporting a backup. Open Vault → Graph (or Command Palette → Knowledge graph). No database schema, permissions, account endpoints or acquisition behavior changed.

## Graph workspace
- The graph uses all eligible catalog records in the current archive, not only the current page. Default source is catalog title words; optional sources are title + local tags, tags only, or saved text keywords. Saved text mode uses saved records only: title, tags and up to 12 repeated words drawn from the first 40,000 characters of the existing local search text. The term and graph display bounds are intentional. No downloads, external requests or AI model are needed to build the graph.
- Select a node to see counts and exact contributing conversations. Select a connection to see the shared records. The edge weight represents the number of distinct records containing both words. Colors distinguish nodes, not inferred topic clusters. This is co-occurrence analysis, not semantic similarity, causality or a complete map of your account.
- Explore neighborhood narrows the graph to the selected concept and its linked concepts; Overview restores the overview. Record links open the original chat for non-import archives; saved entries can open the local inspector. A title search shortcut returns to the main workspace. Evidence is paged 30 records at a time.
- Filter by subject (title/tag phrase), source, saved/favorite status, node count (20/40/70/100), shared-record threshold, or inclusive UTC creation date range. Timeline & physics includes a cumulative month slider (records created through selected month); date filters exclude undated records. Filters rebuild the graph, resetting zoom and the current selection.
- Drag nodes to fix their position; drag empty graph space to pan. Use +/− to zoom, Fit to reset view, Re-layout to release fixed nodes and reset positions. Adjust repulsion, link attraction and center gravity under Timeline & physics. Pause/Play controls bounded animation. Animation stops when settled budget expires or when leaving the workspace. Reduced-motion preference starts paused. The graph shows at most 100 nodes and the 400 strongest qualifying edges; counts reflect eligible distinct records, not simply visible nodes. Tap or keyboard-activate a node/edge for evidence. Touch zoom uses buttons, not pinch.
- Graph colors and surfaces respect Light, Dark and System appearance. Tools closes when clicking/tapping outside, when a menu action button is clicked, or on Escape. A tap on another visible control also performs its normal action; tapping inside the menu does not close it unless an action button is clicked.

## Verification
40 Node tests pass (five new Atlas tests, including a synthetic 7,000-record graph and bounded physics). Six real Chromium DOM suites pass, including touch selection, direct edge inspection, date/timeline filtering, zoom, drag, layout and outside-menu dismissal. JS syntax and ZIP integrity checked. These are local synthetic tests, not live Orion/iOS or account integration tests. Native extension storage and actual phone performance are not verified. Graph session settings reset when leaving the graph. No semantic embeddings or asset binary retrieval added.

## Previous releases

# MNEMOSYNE 0.4.1 — Mineral / Graphite

- Appearance selector in the top toolbar: System (default), Dark, Light. System follows the browser/OS color scheme, including changes while the app is open. An explicit theme is saved locally with localStorage where supported, independent of archive data. If the browser blocks local storage the theme still works for the session.
- Neutral graphite dark mode and soft mineral-gray light mode; shared functional color accents, syntax highlighting, native controls, diff colors and graph colors. Recessed inputs, shallow depth and compact split workspace preserved. No archive data, API, database schema, permissions or acquisition logic changed.
- Install the extension ZIP in Orion after exporting a backup; refresh the ChatGPT tab and reconnect if needed. Theme changes do not trigger any network requests. Theme preferences are not included in archive exports.
- Verification: 35 Node tests and five real Chromium DOM suites passed. The new theme test checks all modes, OS media changes, simulated preference reinitialization with a storage shim, mobile width, and contrast of source syntax, text, primary buttons and diffs. Native extension-origin storage persistence and live Orion rendering still require field verification; browser navigation to the synthetic test origin was blocked by environment policy.

## Previous release

# MNEMOSYNE 0.4.0 — Instrument

Install the extension-only ZIP in Orion using the same file installation workflow. Back up your current archive before upgrading; refresh the signed-in ChatGPT web tab afterwards and reconnect. This release preserves the manifest name, permissions and IndexedDB schema. No automatic conversation-body downloads. An in-place extension update should retain the catalog and existing records; if Orion creates a new identity, restore the backup and scan titles again as necessary.

## New workspace
- Layered slate/olive surfaces, cyan navigation, brass actions, green saved-state indicators, violet and copper syntax accents, restrained bevels and inset shadows. Existing independent scrolling panes and mobile inspector remain.
- **Account search**: explicitly send the typed phrase to the signed-in ChatGPT account using the undocumented GET /backend-api/conversations/search?query=… endpoint. Based on publicly documented community implementations (https://gist.github.com/ericboehs/78b60498946666599c02dddd672d362c). No calls on typing, no automatic pagination, no conversation bodies downloaded, only snippets and metadata. Returned new IDs/titles are added to the catalog; snippets are session-only. More requests the next page if supplied. Local filters still apply. If unsupported, use ChatGPT's native search. Never bypass access errors or rate limits. Actual live endpoint compatibility is unverified.
- Direct original-conversation links for live catalog entries. Imported records are not assumed to belong to the connected account.
- Advanced local search: `title:"gods need"`, `role:user grace`, `has:code`, `has:image`, `has:asset`, `has:link`, `lang:python`, `after:2026-07-10`, `before:2026-09-04`, `is:saved`, `is:archived`, `is:favorite`, `tag:faith`. `is:pinned` only matches known pinned metadata, not every pinned conversation. Uppercase AND/OR/NOT; AND is implicit, OR separates groups. No nested groups. Date operators use created date (updated fallback), inclusive UTC. Content-dependent operators rely on saved data only; negative content filters can include unknown unsaved records. Ordinary search stays forgiving; optional fuzzy matching uses bounded edit distance for title words only. Restricted regex supports literal patterns, dots, anchors and character classes; no quantifiers, alternation, groups or escapes; searches up to 250k characters per record. Code mode retains literal search. Saved query dropdown and basic browser datalist suggestions; no full query editor.
- Inspector tabs: Elements (default), Source (numbered assembled branch text), JSON (literal raw preview, expandable tree and copy property path), Branches (indented tree with leaf selection), Diff (bounded line comparison of branches), Assets (references), Stats and Notes. Source and JSON previews are capped at 40k characters; original raw JSON export is complete. Tree display limited to 1,000 nodes. No captured scripts executed. Branch comparisons capped at 250k line pairs. Existing raw data remains unchanged.
- Vault: searchable code blocks with source, language, message and conversation provenance; export matching code JSON, copy full block, open saved record. Asset vault indexes saved attachment references and textual URLs, does not retrieve binaries. Favorites, local tags and notes attached to saved conversations. Catalog analytics from creation dates; graph uses top twelve title-word co-occurrences, not semantic embeddings. Console displays current session diagnostics. Command palette via top-bar ⌘ or Ctrl/Cmd+K, including saved-match JSON/Markdown exports. Saved-match exports use local records and ask confirmation.
- Standard/encrypted MNEMOSYNE backups now include catalog metadata and annotations alongside records and snapshots. Import restores them under a separate archive identity. Compatible conversations.json remains transcript-only. Saved queries are local settings, not exported. Existing backup files remain readable. Local IndexedDB is not encrypted; encrypted backup is optional.

## Verification and limits
35 Node tests and four real Chromium DOM test suites passed, using synthetic fixtures, including a mocked account-side search. The full persistent-storage/download/import integration test is still blocked by browser navigation policy in this environment (ERR_BLOCKED_BY_ADMINISTRATOR); backup restoration, actual extension installation, real account search and iOS keyboard behavior need field testing. No live account was used. No semantic model, media binary downloads, message-level bookmarking, full regex, code ZIP/deduplication, or complete pinned coverage are implemented. The archive is not a guarantee of account completeness. Current unofficial endpoint behavior may change.

## Earlier releases

# MNEMOSYNE 0.3.3 — Precision Search & Selection

- The results footer permanently exposes **Select first N**, **Deselect all**, a global selection count and **Download selected**. Select first N replaces the previous selection with up to the configured limit of eligible matching conversations across pages. Deselect all clears the complete unsent selection, even across pages and filters. It does not cancel previously approved downloads; use Tools > Clear pending for those. No saved record or account data is deleted. Lowering the batch limit does not silently change the selection: the count warns when it exceeds the limit, and download remains blocked until corrected.
- Under More filters, choose Created or Last updated, then type From and Through dates as M/D/YYYY or YYYY-MM-DD. Both endpoints are inclusive, using UTC calendar dates. Blank means unbounded; missing date metadata is excluded when filtering. Invalid or reversed dates show a validation message. Clear dates resets both fields. For July 10 through September 4, 2026, enter 7/10/2026 and 9/4/2026.
- Search in > Code blocks only searches explicitly fenced blocks and structured code messages from saved records across available branches. A language selector is populated from the local code index. Code matching is case-insensitive literal substring matching (punctuation, operators, and internal whitespace are significant; quote and minus search operators are not interpreted). An empty code query finds conversations with code in the selected language. The result excerpts display language and literal code. Inline code, unfenced code and ordinary presentation markup are not automatically classified as code. Markdown fences with no language are labeled plain. No external code or network requests are involved. Older saved records are indexed from their local raw records on demand during refresh, cached for the current archive session. New saved/imported summaries include the code index. No new database schema or permissions.
- Collection and archive selectors are hidden if there is no meaningful alternative. Capture type remains available under More filters because it distinguishes saved tree and transcript captures.
- Install in place where supported, after backing up the saved archive. Catalog-only entries may need a fresh scan if Orion creates a new extension identity. All previous inspector, storage, download approval and read-only network behaviors are retained.
- Verification: 30 Node tests passed. Three real Chromium DOM tests passed, including 248 selected across multiple pages, clearing the whole selection, selection replacement, date validation, the exact inclusive range, legacy local code indexing, and literal code search. Browser tests use synthetic local archive fixtures. Live Orion/iOS behavior is not verified for this release.

## Previous release

# MNEMOSYNE 0.3.2 — Split Workspace

- Search is pinned at the top of the left pane; results update while typing in the independently scrolling right pane. The result count, download-selected button and pagination remain visible. Other filters scroll below search.
- On narrow screens, selecting a saved conversation opens the full-width source inspector. Back to results keeps the query, filters and selection. On wider screens all three panes appear side by side.
- The top bar keeps Connect and Scan visible. Tools contains backup/import, resume, pause, clear queue, current chat and sync report. A short mobile viewport reduces header/status height and follows the visual viewport at normal zoom, intended to keep results visible while the keyboard is open.
- Same extension name, database schema, network operations and permissions as 0.3.1. No new automatic downloads. Export a backup before upgrading in place; if installed under a new identity, import saved records and rescan the catalog.
- Verification: 24 existing Node tests and two real Chromium DOM tests passed. Layout test exercises a 390px phone viewport, independently scrolling panes, forgiving live search, inspector/back navigation, a 350px short viewport and desktop three-pane layout. The layout test uses mocked archive storage; real iOS keyboard behavior and live Orion integration are not verified in this environment.

## Previous release

# MNEMOSYNE 0.3.1 — Forgiving Search

- Catalog search ignores capitalization, accents, straight and curly apostrophes, and ordinary punctuation. Other punctuation becomes a word separator. Quoted phrases and exclusion operators remain supported. Stored titles and message text are never changed.
- Connecting and scanning also collect conversation link titles from the web sidebar navigation, supplementing the API catalog without retrieving conversation bodies. Existing catalog titles and metadata take precedence. Expand pinned chats in the web sidebar before connecting. This does not guarantee coverage of hidden or unmounted pinned chats, and actual Orion sidebar markup has not been verified.
- Upgrade in place if possible; export a backup first, keep the existing extension until verified, and reload the ChatGPT web tab after installation. Existing manifest name, permissions and database schema are unchanged. Search scope remains titles/collections plus saved message bodies only. No typo-distance or semantic search is introduced.
- 24 automated Node tests passed, including the exact reported search, punctuation variants, excerpts and sidebar discovery. Syntax checks passed. Live Orion verification is outstanding.

## Previous release

# MNEMOSYNE 0.3.0 — Source Inspector

This release replaces the conversation reader with a developer-tools-inspired source inspector. Existing catalog, download approval, archive storage, branch selection, snapshots and exports are unchanged. Back up saved conversations before installing. The standard JSON backup does not include all catalog-only entries; rescan if the browser assigns a new extension identity.

## Inspector
- Select a saved conversation. Expand a message to reveal its source, exact text parts, captured content object, metadata and other message fields. The source is literal text: markup, scripts and asset references are not executed or loaded.
- Expand or collapse loaded message nodes. Search within the current branch's text parts and optionally filter by user/assistant role. Use the existing branch and snapshot selectors to inspect another capture.
- Color highlighting is a lightweight lexical aid, not a complete parser for every language. Long text and large object lists load in chunks. The complete saved record remains available through Raw JSON. The ordinary view includes visible user and assistant messages only, not every raw record. It cannot reconstruct missing messages or media.
- The extension uses the same manifest name, permissions and database schema as 0.2.0. No new network endpoints or permissions are introduced.

## Verification
20 Node tests passed. A network-free real Chromium DOM test passed (literal source, safe non-execution, disclosure, long source and branch filtering). The full synthetic account/IndexedDB browser smoke test was blocked by the environment's local HTTP navigation policy. Live Orion compatibility for this new release is not yet verified.

## Previous documentation (0.2.0)

# MNEMOSYNE / 0.2.0

A local-first, read-only conversation preservation system for desktop Chromium browsers (Vivaldi, Chrome, Edge). Unofficial, independent project. No npm, Python, cloud service, API key or build required to install the extension.

## Install
1. Unzip this distribution into a permanent folder on your computer. Do not delete or move the folder after loading it.
2. In Vivaldi open `vivaldi://extensions` (Chrome: `chrome://extensions`; Edge: `edge://extensions`). Enable Developer mode, choose **Load unpacked**, and select the **extension** folder, not the outer folder.
3. Open https://chatgpt.com in a normal browser tab and sign into your own personal account. Reload that page after installing the extension. Expand the Projects sidebar (including More) if you want project discovery.
4. Click the MNEMOSYNE toolbar icon (pin it from the extensions menu if necessary). Click **Connect to ChatGPT**. It selects the ChatGPT tab you launched from if available.
5. Open a saved conversation in the connected tab, then try **Save current chat**. Confirm its title, contents, and raw JSON. Then use **Scan titles only**. Leave both tabs open. This scans metadata only and never requests conversation bodies.
6. Search the catalog, choose individual checkboxes or **Select first matches**, then press **Download selected** and confirm the batch. Default limit 25, maximum 250 per batch. If interrupted, reconnect and choose **Resume selected** (only previously approved IDs). If discovery is interrupted, scan titles again. If rate-limited, wait until permitted. Never share session tokens or cookies.
7. **Export JSON** makes a portable archive containing current records plus stored revisions. **Encrypted backup** uses AES-256-GCM with a PBKDF2-SHA256 (600,000 iterations) passphrase-derived key. Keep a separate backup; browser extension storage is not a substitute for one. **Import JSON** also accepts an encrypted `.mnemo` file, a conversation-array JSON file, or an object with a `conversations` array. Imports go into separate local collections.

## Upgrade from 0.1.0 on Orion
Export JSON from the old extension and verify the file exists in Files before doing anything else. Install the new extension ZIP as an update if Orion permits; do not uninstall the old extension first. IndexedDB schema version 2 adds a catalog store without removing existing stores. Previous queue rows are unapproved and cannot be resumed unless explicitly selected. If Orion installs a separate extension identity, storage will be separate: import the backup to view saved conversations in an imported collection, then connect and scan the live catalog. Backups contain saved records and versions, not the catalog or queue. Keep the old extension and backup until you have confirmed the new one works. If both releases coexist, use only the new version for scanning/downloads.

## Search and selective acquisition
Search is accent- and case-insensitive, ranked by title, collection and saved message matches. Multiple words are ANDed; double quotes match a phrase; prefix a term or quoted phrase with minus to exclude it. Saved message text is indexed across available branches. Metadata-only results search titles and collections only (exclusions likewise cannot check unsaved bodies). Filters cover availability, update date, collection, archived status and saved format. Sort by relevance, update time or title. Results display saved/unsaved status and excerpts from matching saved text. Selection survives paging and filters; clear it before changing topics if desired. The confirmation lists the first eight titles and the full selection count. Scan results persist page by page; a fresh scan restarts discovery but does not download bodies. Clear pending retains saved records and titles. No deletion or modification of ChatGPT account data.

## Architecture
- `bridge.js`: tightly scoped GET-only requests to chatgpt.com from the signed-in tab; credentials never forwarded to the archive page or saved. It checks account identity before requests. No external network destinations, analytics, dependencies, or account mutations. The extension requests tab access to locate the source and archive tabs, chatgpt.com host access, and unlimitedStorage for large archives.
- `archive.js`: orchestrates paginated regular/archived listings, visible project discovery, a persistent download queue, single-request pacing, pause/resume, reports, local exports/imports, and a browser archive reader.
- `core.js`: legacy mapping-tree handling, alternative branch selection, newer selected-transcript page assembly, full-message keyword matching, Markdown conversion.
- `db.js`: IndexedDB stores current raw records, searchable summaries, prior captures, pending IDs, and account metadata. Record/summary/queue commits are atomic. Revisions are retained if raw payload changes. Browser storage is not encrypted by this application; encrypted exports are separate files.

## What the first release does and does not promise
This is an early release, not a replacement for OpenAI's official complete account export. Private, undocumented conversation endpoints may change or be inaccessible. Coverage depends on the currently authenticated personal account and server responses. Projects are discovered from the sidebar, so hidden or undiscovered projects may be missed. The extension reports scope and record errors instead of claiming an exhaustive export. When the old tree is unavailable, the selected transcript can be saved through the newer paginated endpoint; alternate branches cannot be reconstructed from that response. Asset references and attachment metadata are preserved in raw data, not actual image/audio/file bytes. Deleted chats, temporary chats, memory, account settings, shared links and custom GPT definitions are not supported. The viewer renders conversation text safely as plain text, including raw Markdown syntax; it does not render HTML or fetch remote images. Search is case-insensitive keyword search over saved user/assistant text across available branches, not semantic search; it loads searchable summaries into memory. Search results can match an alternate branch rather than the currently displayed branch. Very large archives may require substantial memory for search and JSON export. The compatibility export is conversation-array JSON and not a byte-for-byte official export. Saved raw records can contain sensitive metadata; do not publish backups or reports.

For now use a normal desktop browser profile. Version 0.1.0 was observed working for conversation retrieval on Orion iOS; version 0.2.0 has not yet been tested live on Orion or with enterprise/workspace accounts. No AWS server or automatic scheduling is included. For eventual remote viewing, use a private VPN or SSH tunnel, not a public web server; do not upload authentication credentials.

## Test status
`node --test tests/*.test.cjs` — 15 tests passed (including six new search/selection tests) in the build environment: branch traversal, alternate search, Markdown, flat pagination/deduplication, incomplete transcript rejection, listing pagination, and asset metadata/visibility. All extension scripts passed `node --check`. The two browser integration harnesses are included for reproduction; the available Chromium environment prevented the unpacked extension service worker from starting and blocked the localhost UI harness. Browser integration, encryption roundtrip and live endpoint compatibility are not verified. Run `python tests/browser_smoke.py` with Playwright, Chromium and a graphical session on a machine permitting unpacked extensions; or `python tests/ui_smoke.py` with a local HTTP server permitted. Adjust the Chromium executable path in the scripts for your OS. These tests use synthetic responses, never your actual credentials.

## Endpoint research
The implementation is original JavaScript based on observed endpoint formats documented by independent projects:
- https://github.com/ThierryAbalea/chatgpt-conversation-export/blob/main/docs/format.md
- https://github.com/vincze-tamas/chatgpt-exporter
- https://github.com/thekester/chatgpt-export
Official export: https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data
