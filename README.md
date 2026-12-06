<h1 align="center">⚡ webapp6</h1>

<p align="center">
  <b>Six web-app principles — plus an optional installable-PWA rule for iOS and Android — as one installable skill for Antigravity CLI (<code>agy</code>), Claude Code, and Codex.</b><br>
  Use it when an AI coding agent builds, changes, or reviews a web app. An optional rule set covers
  count-up numbers and scroll animations.
</p>

<div align="center">

<a href="https://github.com/Technoetic/webapp6/releases/tag/v0.3.0"><img src="docs/art/badges/release.svg" alt="Release v0.3.0"></a>
<a href="LICENSE"><img src="docs/art/badges/license.svg" alt="License MIT"></a>
<a href="https://github.com/Technoetic/webapp6/actions/workflows/ci.yml"><img src="https://github.com/Technoetic/webapp6/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
<a href="#-install"><img src="docs/art/badges/hosts.svg" alt="Hosts: agy, Claude, Codex"></a>
<br>
<a href="#-the-seven-principles"><img src="docs/art/badges/principles.svg" alt="Principles: 6 plus installable PWA and motion"></a>
<a href="#-real-app-acceptance-checks"><img src="docs/art/badges/checks.svg" alt="Real-app checks: 20"></a>
<a href="tests/test_plugin.py"><img src="docs/art/badges/tests.svg" alt="Tests: 16"></a>
<a href="#-what-the-plugin-does-and-does-not-do"><img src="docs/art/badges/payload.svg" alt="Plugin payload: 10 files"></a>

</div>

<p align="center">
  <img src="docs/art/mdviz/hero.svg" width="840" alt="webapp6 v0.3.0 banner: 7 rules, 20 real-app checks, iOS and Android PWA, 3 hosts, 16 tests, MIT.">
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/Technoetic/webapp6/main/docs/art/hero.png">
    <img src="docs/art/hero.gif" width="840" alt="Play-once count-up header showing webapp6 v0.3.0 repository metrics: 6 principles, 3 hosts, 2 PWA platforms, 20 real-app checks, 16 packaging tests, and 2 CI platforms.">
  </picture>
</p>

<div align="center">

[한국어 README](README.ko.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · MIT License · v0.3.0

</div>

<p align="center">
  <kbd>agy</kbd> <kbd>/webapp6</kbd> &nbsp;·&nbsp; <kbd>Claude Code</kbd> <kbd>/webapp6:webapp6</kbd> &nbsp;·&nbsp; <kbd>Codex</kbd> <kbd>&#36;webapp6:webapp6</kbd> &nbsp;·&nbsp; <kbd>0 external deps</kbd> <kbd>Python stdlib art</kbd>
</p>

<p align="center">
  <img src="docs/art/mdviz/kpi.svg" width="840" alt="webapp6 v0.3.0 KPI strip: 7 rules (1 new), 20 real-app checks (+5), 3 hosts from one folder, 10 plugin files (text and icon), 16 packaging tests on 2 CI OS, 11 stdlib art assets without drift, ~40 KiB slim release, MIT license.">
</p>

## 🧭 At a glance

One lightweight plugin folder (`plugins/webapp6/`) carries a manifest for each host and a single skill.
All three hosts receive the same English canonical `SKILL.md` and two reference guides (`references/motion.md`
is read only when count-up or scroll animations are in scope).

```mermaid
%%{init: {'layout': 'dagre', 'theme': 'base', 'themeVariables': {'lineColor': '#8B93A7', 'edgeLabelBackground': '#E8ECF5', 'fontSize': '14px'}}}%%
flowchart LR
    accTitle: One plugin folder, three hosts
    accDescr: plugins/webapp6 holds manifests for Antigravity CLI, Claude Code, and Codex. All three load skills/webapp6/SKILL.md, which points to references/webapp-principles.md (rules 1-7 and 20 checks) and optionally references/motion.md.
    SRC["📁 plugins/webapp6<br/>one folder"]:::src
    SRC --> AGM["plugin.json"]:::cyan --> AG["🪐 Antigravity CLI<br/>/webapp6"]:::cyan
    SRC --> CCM[".claude-plugin/plugin.json"]:::amber --> CC["🤖 Claude Code<br/>/webapp6:webapp6"]:::amber
    SRC --> CXM[".codex-plugin/plugin.json"]:::violet --> CX["🧠 Codex<br/>$webapp6:webapp6"]:::violet
    AG & CC & CX --> SK["📘 SKILL.md"]:::lime
    SK --> GUIDE["references/webapp-principles.md<br/>rules 1-7 + 20 checks"]:::lime
    SK -. "when motion applies" .-> MOTION["references/motion.md<br/>count-up + scroll rules"]:::magenta

    classDef src fill:#131621,stroke:#94A3B8,color:#F8FAFC,stroke-width:2px
    classDef cyan fill:#062F33,stroke:#00F5D4,color:#CCFBF1,stroke-width:2px
    classDef amber fill:#3A2306,stroke:#FF9E00,color:#FEF3C7,stroke-width:2px
    classDef violet fill:#1E1650,stroke:#7B61FF,color:#EDE9FE,stroke-width:2px
    classDef lime fill:#1A2E05,stroke:#C8FF00,color:#ECFCCB,stroke-width:2px
    classDef magenta fill:#4A0D2C,stroke:#FF2E93,color:#FCE7F3,stroke-width:2px
```

> [!NOTE]
> Every badge, banner, KPI strip, bar chart, and loop animation in `docs/art/` is generated from this
> repository by Python 3 standard-library scripts — `tools/generate_art.py` for the original set and the
> [md-viz](https://github.com/Technoetic/md-viz) generators (`docs/art/mdviz/`) for the visuals added in
> v0.3.0 — and `python tools/generate_art.py --check` fails CI on any drift.

## 🧱 The seven principles

| # | Principle | Required outcome |
|---|---|---|
| 1 | Responsibility-based JS | Split entry, screens, services, and shared utilities in source. Bundled single-HTML output stays valid. |
| 2 | Layered CSS | Separate design tokens, base styles, and components in source. Preserve existing CSS systems that do this. |
| 3 | Screen/service boundaries | Use classes per responsibility in new code without conventions; keep framework hooks or composables. |
| 4 | Async loading & rendering | Use `async`/`await`; render loading, empty, success, and error states; cancel or guard stale races. |
| 5 | Single entry & screen URLs | Give screens shareable URLs; deep links, refresh, and Back/Forward work; missing assets/APIs return 404. |
| 6 | Safe deployment updates | Open tabs detect a changed build (including rollback) and full-load the target URL on clean navigation. |
| 7 | Installable PWA (optional) | When the app is installable: one manifest with a stable `id` and 192/512 icons, a versioned service worker that keeps real 404s and never hides a deploy, and working iOS *Add to Home Screen* plus Android install on real devices. |

Full canonical guide (English): [`references/webapp-principles.md`](plugins/webapp6/skills/webapp6/references/webapp-principles.md).

> [!IMPORTANT]
> Rule 7 applies only when the product ships an **installable** web app. Rules 1–6 keep governing the
> same app either way, and a plain website is not required to satisfy Rule 7.

## 🚀 Rule 6 in one picture

Rule 6 accounts for 10 of the 20 real-app acceptance checks. An already-open tab notices a changed build
without forcing a background reload, and automatically loads the target URL as a full document on the next
clean navigation.

```mermaid
%%{init: {'layout': 'dagre', 'theme': 'base', 'themeVariables': {'lineColor': '#8B93A7', 'edgeLabelBackground': '#E8ECF5', 'fontSize': '13px'}}}%%
flowchart LR
    accTitle: Rule 6 decision flow
    accDescr: On navigation, tab return, or BFCache restore, request a fresh same-origin version. On failure keep running; on equal IDs navigate normally; on different IDs recheck dirty or saving right before leaving, protecting work or loading the target URL as a full document.
    EV["🧭 Nav / Tab Return /<br/>BFCache Restore"]:::cyan --> VER{"Fresh version<br/>response?"}:::amber
    VER -- "fail / timeout" --> KEEP["Keep app &amp; drafts usable;<br/>retry later"]:::lime
    VER -- "ok" --> CMP{"serverBuild !=<br/>loadedBuild?"}:::amber
    CMP -- "equal" --> SAME["Navigate normally"]:::lime
    CMP -- "diff / rollback" --> DIRTY{"Recheck:<br/>dirty or saving?"}:::magenta
    DIRTY -- "yes" --> PROTECT["Notify &amp; protect;<br/>no background reload"]:::magenta
    DIRTY -- "no" --> FULL["🚀 Full-document load<br/>of target URL"]:::violet

    classDef cyan fill:#062F33,stroke:#00F5D4,color:#CCFBF1,stroke-width:2px
    classDef amber fill:#3A2306,stroke:#FF9E00,color:#FEF3C7,stroke-width:2px
    classDef violet fill:#1E1650,stroke:#7B61FF,color:#EDE9FE,stroke-width:2px
    classDef lime fill:#1A2E05,stroke:#C8FF00,color:#ECFCCB,stroke-width:2px
    classDef magenta fill:#4A0D2C,stroke:#FF2E93,color:#FCE7F3,stroke-width:2px
```

The transition condition for target URL `u`:

```math
\mathrm{fullLoad}(u) \Leftarrow \mathrm{id}_{\mathrm{loaded}} \neq \mathrm{id}_{\mathrm{fresh}} \;\land\; \lnot\,\mathrm{dirty} \;\land\; \lnot\,\mathrm{saving}
```

> [!WARNING]
> A manual reload banner, an accept-update button, or telling users to press F5 do **not** satisfy Rule 6.
> The next clean navigation must load the target URL as a full document automatically.

> [!CAUTION]
> Never force a background reload. Recheck both dirty input and saves in flight immediately before leaving,
> and protect work until saved, cancelled, or explicitly discarded.

<p align="center">
  <img src="docs/art/rule6-sequence.svg" width="840" alt="Sequence diagram of Rule 6 showing open tab build A checking a fresh same-origin version endpoint after build B deploys, with three branches: clean full-document reload, dirty/saving protection, and graceful network failure fallback.">
</p>

## 📲 Rule 7 in practice: installable web app (iOS and Android PWA)

- **Manifest:** `name`, `short_name`, `start_url`, `scope`, `display`, `theme_color`, `background_color`, 192 and 512 PNG icons, and a stable `id` — a changing `id` duplicates installed apps.
- **Service worker:** installation needs HTTPS. Cache the app shell for offline use without **hiding a deploy**: return HTML for screen routes only and send missing assets and APIs to the network so they stay real 404s.
- **Deployment updates:** the service worker updates first, the page follows. Apply Rule 6's build-ID comparison to the installed app, and never call `skipWaiting` + `clients.claim` while drafts or saves are in flight.
- **iOS:** installation is *Add to Home Screen* only, with no `beforeinstallprompt`. The installed app has its own **data store**, separate from Safari tabs, so handle cold starts and tab returns; check safe-area insets (`viewport-fit=cover`, `env(safe-area-inset-*)`) and `100vh` assumptions.
- **Android:** capture `beforeinstallprompt` and show it on request; verify the back gesture follows Rule 5's history semantics and that resuming the installed app shows no stale data.
- **Storage disclosure:** tell users when data is stored only on the device; keep saves idempotent so retries after reconnect are safe, and never mark a save complete before the server (or chosen offline store) confirms it.

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/art/mdviz/loop.png">
    <img src="docs/art/mdviz/loop.gif" width="840" alt="Loop animation: read, apply, then verify — the loop the skill asks an agent to follow.">
  </picture>
</p>

<details open>
<summary><strong>📊 Visual gallery (stdlib-generated, no external packages)</strong></summary>

| 🏷️ Rules and checks | 🎬 Delivery loop | 🚀 Rule 6 |
|:---:|:---:|:---:|
| ![Check mix](docs/art/mdviz/checks.svg) | ![Delivery loop](docs/art/mdviz/loop.gif) | ![Rule 6 sequence](docs/art/rule6-sequence.svg) |

</details>

## 🧪 Real-app acceptance checks

Run the rows matching your change scope in a real app environment and record observed results separately
from `untested` or `unsupported` rows.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'xyChart': {'backgroundColor': '#131621', 'titleColor': '#E8ECF5', 'xAxisLabelColor': '#E8ECF5', 'yAxisLabelColor': '#E8ECF5', 'xAxisTitleColor': '#A7B0C4', 'yAxisTitleColor': '#A7B0C4', 'xAxisLineColor': '#8B93A7', 'yAxisLineColor': '#8B93A7', 'xAxisTickColor': '#8B93A7', 'yAxisTickColor': '#8B93A7', 'plotColorPalette': '#3D8BFF'}}}}%%
xychart-beta
    title "20 real-app acceptance checks by rule section"
    x-axis ["Rules 1-3 structure", "Rule 4 async", "Rule 5 routing", "Rule 6 updates", "Rule 7 install"]
    y-axis "checks" 0 --> 10
    bar [2, 1, 2, 10, 5]
```

<details>
<summary><b>View all 20 acceptance checks</b> (Rules 1–3: 2 · Rule 4: 1 · Rule 5: 2 · Rule 6: 10 · Rule 7: 5)</summary>

| Section | Checks |
|---|---|
| 1–3 structure | JS and CSS sources · Project conventions |
| 4 async | Async errors and races |
| 5 routing | Direct links and refresh · Back/Forward and 404 |
| 6 deployment updates | Fresh entry A → B · Already-open A tab · Startup race · Tab return and history restore · Dirty input · Editing while saving or checking · Rollback B → A · Version check failure · Data-only update · Asset and auth cache |
| 7 installable | Installability · Offline shell · Deploy with service worker · iOS installed context · Android integration |

</details>

## ✨ Optional: count-up and scroll animations

Apply **only** for landing, portfolio, and introduction pages, KPI summaries, or on explicit request.
See [`references/motion.md`](plugins/webapp6/skills/webapp6/references/motion.md).

> [!IMPORTANT]
> Never add motion to data-entry screens, tables, or live operational values. If any motion rule conflicts
> with the seven principles, the principles win.

- **Content first:** Final numbers and text live in HTML; initial states apply only via a script-added class.
- **Accessibility & print:** Respect `prefers-reduced-motion: reduce`; mark moving digits `aria-hidden="true"` with `.sr-only` final text (no `aria-live`); override hidden states in `@media print` or `beforeprint`.
- **Compositor & lifecycle:** Animate `transform` and `opacity` only; clean up `requestAnimationFrame`/observers on unmount and restore cleanly across BFCache (`pagehide`/`pageshow`).
- **Formatting & API metrics:** Use `Intl.NumberFormat` (keep non-CLDR units such as Korean `건·명·개` outside `style: 'unit'`); never show `0` as a loading placeholder for API-fed values.
- **Scroll:** Subtle reveals and `@supports (animation-timeline: scroll())` progress indicators only; no scroll hijacking.

Illustrative ease-out curve matching the rule (`1 s <= T <= 2 s`, landing exactly on `V`):

$$
v(t) = V\left(1-\left(1-\frac{t}{T}\right)^{3}\right), \qquad 1\text{ s} \le T \le 2\text{ s}, \qquad v(T) = V
$$

<p align="center">
  <img src="docs/art/motion-curve.svg" width="840" alt="Two-panel vector diagram showing the cubic ease-out count-up curve over 1.2 seconds compared with a linear reference on the left, and six staggered play-once tile timelines on the right.">
</p>

## 🔌 Install

### 🪐 Antigravity CLI (`agy`)

```sh
agy plugin install https://github.com/Technoetic/webapp6/tree/main/plugins/webapp6
```

> [!TIP]
> Pin to this immutable release: `https://github.com/Technoetic/webapp6/tree/v0.3.0/plugins/webapp6`
> (a deterministic slim plugin ZIP + `SHA256SUMS.txt` are also attached to [Release v0.3.0](https://github.com/Technoetic/webapp6/releases/tag/v0.3.0)).

### 🤖 Claude Code

```sh
claude plugin marketplace add Technoetic/webapp6
claude plugin install webapp6@technoetic-webapp6
```

On Claude Code 2.1.275 or later, you can also install in one step inside a session:
`/plugin install webapp6 --marketplace Technoetic/webapp6`

### 🧠 Codex

```sh
codex plugin marketplace add Technoetic/webapp6
codex plugin add webapp6@technoetic-webapp6
```

## 🎯 Use

| Host | Invocation |
|---|---|
| Claude Code | `/webapp6:webapp6 review the checkout page` (or let it trigger on web-app work) |
| Codex | `$webapp6:webapp6 review the checkout page` |
| Antigravity CLI | `/webapp6 review the checkout page` (or let it trigger on web-app work) |

With no target, the skill applies the rules to the web-app work in the current conversation; if there is
none, it explains the rules and invocation without creating an app.

## 🔒 What the plugin does and does not do

- **Text + icon only:** Apart from `assets/icon.png` (`1024×1024`), `plugins/webapp6/` ships only text
  (`SKILL.md`, two English canonical reference docs, `agents/openai.yaml`, three host manifests, `README.md`,
  and `LICENSE`). Zero scripts, hooks, MCP servers, or network calls.
- **Respects host approvals:** The skill instructs agents not to install, deploy, or change host settings
  without explicit user direction; your host's permissions always apply.
- **Honest verification boundaries:** The skill requires reporting verified vs untested items separately.
  Skill discovery proves delivery, not guaranteed agent compliance.

> [!CAUTION]
> The plugin folder is the only thing an install receives: adding scripts, hooks, or a second skill folder
> turns a ten-file text plugin into something the three hosts may load differently. Add files deliberately
> and keep `tests/test_plugin.py` green.

## 📁 Repository layout

<!-- md-viz:start:repo-tree -->
```text
webapp6/                           <- Repository root
|-- .agents/                       <- Codex marketplace catalog
|   `-- plugins/                   <- Codex marketplace catalog
|       `-- marketplace.json       <- JSON file
|-- .claude-plugin/                <- Claude Code marketplace catalog
|   `-- marketplace.json           <- JSON file
|-- .github/                       <- Issues, PR template & CI
|   |-- ISSUE_TEMPLATE/            <- ISSUE_TEMPLATE directory
|   |   |-- bug_report.md          <- MD file
|   |   `-- rule_proposal.md       <- MD file
|   |-- workflows/                 <- Test + art drift + ZIP determinism CI
|   |   `-- ci.yml                 <- Ubuntu & Windows checks
|   `-- pull_request_template.md   <- MD file
|-- docs/                          <- Generated README visuals
|   `-- art/                       <- Reproducible badges, play-once hero, 2 vector SVGs
|       |-- badges/                <- Seven generated SVG badges
|       |-- mdviz/                 <- md-viz stdlib SVGs + play-once loop GIF
|       |-- hero.gif               <- GIF file
|       |-- hero.png               <- PNG file
|       |-- motion-curve.svg       <- SVG file
|       `-- rule6-sequence.svg     <- SVG file
|-- plugins/                       <- Installable plugin folder
|   `-- webapp6/                   <- Single folder installed by all three hosts
|       |-- .claude-plugin/        <- .claude-plugin directory
|       |-- .codex-plugin/         <- .codex-plugin directory
|       |-- assets/                <- Plugin icon only
|       |-- skills/                <- The one skill
|       |-- LICENSE                <- Open-source license
|       |-- plugin.json            <- Plugin manifest
|       `-- README.md              <- Primary repository guide
|-- tests/                         <- Packaging, link, anchor, hygiene, art & ZIP tests
|   `-- test_plugin.py             <- 16 packaging tests
|-- tools/                         <- Stdlib generators
|   |-- build_release_zip.py       <- Deterministic ZIP + SHA256SUMS
|   `-- generate_art.py            <- docs/art generator & --check
|-- .gitattributes                 <- Project file
|-- .gitignore                     <- Project file
|-- CHANGELOG.md                   <- Release history
|-- CODE_OF_CONDUCT.md             <- Community standard
|-- CONTRIBUTING.md                <- Workflow & verification commands
|-- LICENSE                        <- MIT license
|-- README.ko.md                   <- Korean guide, structure-parity
|-- README.md                      <- English guide (primary)
`-- SECURITY.md                    <- Security boundaries
```
<!-- md-viz:end:repo-tree -->

## 🧬 Origin & License

The six principles are adapted from `docs/webapp-principles.md` in
[Technoetic/agentic-vault](https://github.com/Technoetic/agentic-vault) (`v0.56.0`, MIT) for standalone
installation. Rule 7 (installable web app on iOS and Android) was added in v0.3.0. Visuals are generated by
[md-viz](https://github.com/Technoetic/md-viz) (MIT) and this repository's own stdlib scripts. Released under
the [MIT License](LICENSE).
