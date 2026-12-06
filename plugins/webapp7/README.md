# webapp7 plugin

One skill, `webapp7`, that tells an agent to apply six web-app principles when it builds,
changes, or reviews a web app, plus an optional installable-PWA rule for iOS and Android and
optional count-up and scroll-animation rules.

- Skill: [`skills/webapp7/SKILL.md`](skills/webapp7/SKILL.md)
- Six principles, the installable-PWA rule, and the real-app acceptance matrix (English canonical): [`skills/webapp7/references/webapp-principles.md`](skills/webapp7/references/webapp-principles.md)
- Optional motion rules (English canonical): [`skills/webapp7/references/motion.md`](skills/webapp7/references/motion.md)

The same folder installs on Antigravity CLI (`plugin.json`), Claude Code (`.claude-plugin/plugin.json`),
and Codex (`.codex-plugin/plugin.json`). Apart from its PNG icon it is text only: no scripts, hooks,
MCP servers, or network calls. MIT licensed.

## Install

Claude Code 2.1.275 or later, in one step inside a session:

```text
/plugin install webapp7 --marketplace Technoetic/webapp7
```

Other hosts and versions:

```sh
claude plugin marketplace add Technoetic/webapp7 && claude plugin install webapp7@technoetic-webapp7
agy plugin install https://github.com/Technoetic/webapp7/tree/v0.4.0/plugins/webapp7
codex plugin marketplace add Technoetic/webapp7 && codex plugin add webapp7@technoetic-webapp7
```

## Use

- Claude Code: `/webapp7:webapp7 <request>`
- Codex: `$webapp7:webapp7 <request>`
- Antigravity CLI: `/webapp7 <request>` (per the Antigravity docs)

More in the [repository README](https://github.com/Technoetic/webapp7) ([Korean README](https://github.com/Technoetic/webapp7/blob/main/README.ko.md)).
