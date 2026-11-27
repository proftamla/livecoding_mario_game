# Internal documentation website

A local, read-only handbook for managers, requirements engineers and the project team. It reads the repository README and `docs/**/*.md` directly; requirements and diagrams are not copied into another content store.

## Start from the repository root

Prerequisites: Python 3.9 or newer, Node.js 18 or newer and npm for installing the website libraries. These are documentation tooling requirements, not the eventual game’s runtime requirements.

```sh
npm ci --prefix documentation
python3 documentation/serve.py
```

Open http://127.0.0.1:8765 in a browser. Stop the server with Ctrl+C in its terminal. If the port is occupied, use `python3 documentation/serve.py --port 8766` and open that port instead.

The initial dependency installation needs internet access. Once installed, the website uses local libraries and requires no external service, account or internet connection. No build step, Python package installation, or Pygame installation is needed.

## Read and review

- Start with the overview and reading guide.
- Search document contents using a phrase or requirement ID such as FR-010.
- Open requirements tables and use the section links to navigate long documents.
- Explore all nine UML diagrams with plain-language explanations, source disclosure and a 9:16 portrait viewer with fit-width, readable-size, zoom and focus controls. Escape closes the enlarged view.
- Read the six design decisions and the glossary.
- Edit Markdown in VS Code, save, then click Refresh documentation. Website files are reloaded by refreshing the browser.

Phases 1 and 2 approved; Milestones 1–4 confirmed. Milestone 5 implements platforms and solid collisions and awaits confirmation before Milestone 6. Current evidence is linked below.

## Files and dependencies

- `serve.py`: Python standard-library server, bound only to 127.0.0.1; exposes document JSON and explicitly allowed website/vendor assets. It does not expose the repository root or Git files.
- `index.html`, `style.css`, `app.js`: browser interface, navigation, search and diagram rendering.
- `package.json`, `package-lock.json`: pinned local Mermaid, Marked and DOMPurify dependencies. Marked renders Markdown; DOMPurify sanitizes it; Mermaid renders SVG diagrams in strict mode.
- `node_modules/`: generated dependencies, ignored by Git.

Reference documentation: [Mermaid usage](https://mermaid.js.org/config/usage.html), [Marked documentation](https://marked.js.org/using_advanced).

No website hosting, external authentication, analytics, or public deployment has been added. The repository’s public GitHub destination is independent of this local-only website review.

## Review verification

See [verification notes](VERIFICATION.md). The Milestone 1 screenshot shows a static Pygame window; it is not a playable game yet.

## Portrait UML review

The UML gallery begins with the use case view and provides jump links for each diagram. A dedicated Use case diagram link is also available in the navigation.

Each viewer uses a 9:16 portrait frame. Fit width shows the overall diagram; Readable size displays its natural label size; + and − adjust zoom. Large diagrams retain their full content and can be scrolled inside the frame. Focus view provides the same controls in a dialog. On narrow screens, Browse documentation expands or collapses navigation.

The complete Mermaid models remain in the original Markdown files. Portrait framing changes presentation without removing relationships from the models.

## Current milestone — 5

Milestones 1–4 confirmed. Milestone 5 implements static platforms and solid collisions, with 74 passing automated cases and ten passing native stages. Await confirmation before Milestone 6. See [Milestone 5 results](../docs/testing/milestone-5-results.md); earlier milestone sections are historical.

## Final release verification

All 12 milestones are confirmed. The viewer includes current implementation UML and a final QA report. Runtime dependencies are pinned in package.json/package-lock.json: Mermaid 12.4.0, DOMPurify 3.5.0 and Marked 15.0.12. Final npm audit reports zero advisories; use npm ci for the recorded dependency tree. The historical verification report is superseded by its final verification section.
