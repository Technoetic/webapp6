# Contributing to webapp7

Contributions that sharpen the seven principles, tighten the real-app acceptance checks, or improve
three-host plugin packaging are welcome.

## Development workflow

1. Fork the repository and create a topic branch from `main`.
2. Keep `plugins/webapp7/` text-only apart from `assets/icon.png` (no runtime scripts, hooks, MCP
   servers, or network calls).
3. Keep all three host manifests (`plugin.json`, `.claude-plugin/plugin.json`,
   `.codex-plugin/plugin.json`) and `.claude-plugin/marketplace.json` synchronized.
4. When version numbers, checks, or test counts change, regenerate the README assets with Python 3.12
   (standard library only):

   ```sh
   python tools/generate_art.py
   ```

5. Verify everything before opening a pull request:

   ```sh
   python -m unittest discover -s tests -v
   python tools/generate_art.py --check
   python tools/build_release_zip.py --check-temp
   ```

6. Before a release, run `python tools/verify_hosts.py` with trusted, installed CLI binaries.
   This uses local catalogs and temporary profiles. Pass e.g. `--claude --codex` to run a subset
   or `--agy /path/to/agy` to choose a binary. Missing requested CLIs fail the check.
   Report CLI versions, registration and file matches separately from live agent or device tests.
7. Check that both READMEs point to the new release and that the release notes preserve the
   literal `$webapp7:webapp7` prompt. Pass a UTF-8 notes file to the release tool to avoid shell
   expansion. Compare the published ZIP and checksum with the tag build.

## Style and hygiene

- Use UTF-8 with LF line endings and a trailing newline on all text files (enforced by tests).
- Never include local machine paths, credentials, or personal contact details.
- Keep `README.md` (English) and `README.ko.md` (Korean) aligned in structure and facts.
- Follow the [Code of Conduct](CODE_OF_CONDUCT.md).
