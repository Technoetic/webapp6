"""Static checks for instructions and scenarios. These do not run a web app."""
from pathlib import Path
import re
import unittest


SKILL_DIR = Path(__file__).resolve().parents[1] / "plugins/webapp7/skills/webapp7"
SKILL = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
GUIDE = (SKILL_DIR / "references/webapp-principles.md").read_text(encoding="utf-8")
MOTION = (SKILL_DIR / "references/motion.md").read_text(encoding="utf-8")

# Pin a distinguishing outcome to its own row, not just to the document.
OUTCOMES = {
    "JS and CSS sources": "working build output",
    "Project conventions": "without unnecessary class/framework rewrites",
    "Async errors and races": "stale responses never overwrite the newer screen",
    "Direct links and refresh": "screen, assets, and data load cleanly",
    "Back/Forward and 404": "missing assets and APIs return real 404s",
    "Fresh entry A → B": "Build B HTML and matching assets run without a hard refresh",
    "Already-open A tab": "Target URL loads automatically as a full document",
    "Startup race": "Loaded identity stays A",
    "Tab return and history restore": "Change is detected without background reload",
    "Dirty input": "the draft is protected",
    "Editing while saving or checking": "failed saves are never marked clean",
    "Rollback B → A": "Inequality check detects the rollback and loads document A.",
    "Version check failure": "drafts stay usable with no reload loop",
    "Data-only update": "without a full-document reload",
    "Asset and auth cache": "sensitive responses are never cached publicly",
    "Installability (both platforms)": "start URL open in the declared app display mode",
    "Offline shell": "B cannot see A's data or replay A's writes",
    "Deploy with service worker": "The other keeps its draft, save and A assets",
    "iOS installed context": "Guidance works without `beforeinstallprompt`",
    "Android integration": "After installation, install UI stays hidden",
}


def section(source, heading):
    """Scope checks to one level-two section, including its subheadings."""
    matches = [part for part in re.split(r"(?m)^## ", source) if part.startswith(heading)]
    if len(matches) != 1:
        raise AssertionError(f"Expected one section beginning {heading!r}, found {len(matches)}")
    return matches[0]


class InstructionContracts(unittest.TestCase):
    def assertOrdered(self, text, *phrases):
        # Allow wrapping and emphasis changes without accepting reversed steps.
        rest = " ".join(text.replace("**", "").split())
        for phrase in phrases:
            _, match, rest = rest.partition(phrase)
            self.assertTrue(match, f"Missing or out of order: {phrase!r}")

    def matrix(self):
        body = section(GUIDE, "Real-app acceptance matrix")
        lines = body.splitlines()
        indexes = [i for i, line in enumerate(lines) if line.lstrip().startswith("|")]
        self.assertEqual(len(indexes), 22, "Expected header, separator and 20 data rows")
        self.assertEqual(indexes[-1] - indexes[0] + 1, len(indexes), "Table is interrupted")
        cells = []
        for i in indexes:
            line = lines[i].strip()
            self.assertTrue(line.endswith("|"), line)
            columns = [part.strip() for part in re.split(r"(?<!\\)\|", line[1:-1])]
            self.assertEqual(len(columns), 3, line)
            self.assertTrue(all(columns), f"Empty cell: {line}")
            cells.append(columns)
        self.assertEqual(cells[0], ["Check", "Scenario and action", "Expected outcome"])
        for cell in cells[1]:
            self.assertRegex(cell, r"^:?-{3,}:?$")
        rows = {}
        for title, action, outcome in cells[2:]:
            self.assertNotIn(title, rows, f"Duplicate scenario: {title}")
            rows[title] = (action, outcome)
        self.assertCountEqual(rows, OUTCOMES)
        return rows

    def test_matrix_has_twenty_unique_scenarios_and_specific_outcomes(self):
        for title, (action, outcome) in self.matrix().items():
            with self.subTest(title=title):
                self.assertNotEqual(action, outcome)
                self.assertIn(OUTCOMES[title], outcome)

    def test_bilingual_scope_and_review_boundaries(self):
        description = next(line for line in SKILL.splitlines() if line.startswith("description:"))
        english, korean = re.split(r"(?=[가-힣])", description, maxsplit=1)
        for language in (english, korean):
            for term in ("iOS", "Android", "PWA"):
                self.assertIn(term, language)
        self.assertIn("service worker", english)
        self.assertIn("서비스 워커", korean)
        self.assertOrdered(SKILL, "six core rules", "optional Rule 7",
                           "A review request is read-only", "Deploy only to the platform the user names",
                           "Do not create an app.", "do not start app work.")

    def test_build_detection_and_clean_navigation(self):
        updates = section(GUIDE, "6. ")
        self.assertOrdered(updates, "Embed the build ID in the loaded HTML",
                           "Never initialize the loaded build ID from a startup fetch",
                           "Query a fresh same-origin version endpoint",
                           "must automatically load the user's intended target URL as a full document",
                           "never force a background reload",
                           "Never reload the entire document merely because data changed")

    def test_failed_saves_and_late_edits_remain_protected(self):
        self.assertOrdered(section(GUIDE, "6. "), "Immediately before committing the transition",
                           "recheck both dirty input state and saves in flight",
                           "only after the save succeeds", "Never treat a failed save as clean.")
        action, outcome = self.matrix()["Editing while saving or checking"]
        self.assertIn("typing during a pending version check", action)
        self.assertIn("State is rechecked right before transition", outcome)

    def test_rollback_reloads_the_previous_build(self):
        self.assertIn("serverBuild !== loadedBuild", section(GUIDE, "6. "))
        action, outcome = self.matrix()["Rollback B → A"]
        self.assertOrdered(action, "Keep tab B open", "roll server back to A", "navigate cleanly")
        self.assertEqual(outcome, OUTCOMES["Rollback B → A"])

    def test_android_prompt_precedes_install_and_standalone_launch(self):
        self.assertOrdered(section(GUIDE, "7. "), "Before installation on Android",
                           "dispatches `beforeinstallprompt`", "Enable the install button only then",
                           "Call `prompt()` once from a user gesture", "respect dismissal",
                           "If no event arrives, keep the button hidden", "install menu where available",
                           "After installation", "Clear pending prompts on `appinstalled`",
                           "Suppress install UI when installation is known or the app is running standalone")
        action, outcome = self.matrix()["Android integration"]
        self.assertOrdered(action, "Before installation", "`beforeinstallprompt` dismissal",
                           "no event", "then install", "Launch from the icon", "system Back and resume")
        self.assertOrdered(outcome, "A user gesture opens a deferred prompt once",
                           "With no event, only supported menu guidance appears",
                           "After installation, install UI stays hidden")

    def test_offline_data_and_writes_are_account_bound(self):
        self.assertOrdered(section(GUIDE, "7. "), "Allowlist public resources for Cache Storage",
                           "Exclude personalized HTML, authenticated API responses and credentials",
                           "On sign-out or account switch, clear private views across tabs",
                           "Verify the active account before restoring drafts or replaying writes",
                           "Retry idempotently on reconnect under the original account")
        action, _ = self.matrix()["Offline shell"]
        self.assertOrdered(action, "account A", "deep link offline", "switch to account B", "repeat offline")

    def test_worker_updates_protect_other_clients_and_assets(self):
        self.assertOrdered(section(GUIDE, "7. "), "fallback only for known screen navigations",
                           "Defer `skipWaiting` and `clients.claim` if any client has edits",
                           "a save in flight or unknown state", "Keep prior-build assets available",
                           "Never reload every tab on a worker event")
        action, outcome = self.matrix()["Deploy with service worker"]
        self.assertOrdered(action, "two clients", "draft or save in flight", "Deploy B", "lazy A asset")
        self.assertIn("The clean client gets B automatically", outcome)

    def test_motion_preserves_keyboard_access_and_final_values(self):
        self.assertOrdered(section(MOTION, "Common"), "immediately on `:focus-within` with no delay",
                           "never use `0` as a loading placeholder",
                           "skip motion and show the final state immediately")
        self.assertOrdered(section(MOTION, "Count-up"), '`aria-hidden="true"`',
                           "provide the final value in visually hidden accessible text",
                           "never attach `aria-live` to rapidly ticking numbers")
        self.assertIn("Use Tab and Shift+Tab through unrevealed sections", section(MOTION, "Verification"))

    def test_print_settles_pending_motion_and_reveals_offscreen_sections(self):
        self.assertOrdered(section(MOTION, "Common"), "`@media print`, reveal all sections at full opacity",
                           "Also handle `beforeprint` by cancelling active frames",
                           "setting every ready count-up to its exact formatted final value",
                           "Prevent pending observers from restarting it")
        self.assertOrdered(section(MOTION, "Verification"), "Open Print Preview mid-count",
                           "All sections and final values must print once")
