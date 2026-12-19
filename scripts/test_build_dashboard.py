#!/usr/bin/env python3
"""Tests for the fit-score logic in build_dashboard.py.

Stdlib only, matching the script.  Run:  python3 scripts/test_build_dashboard.py
"""
import unittest

import build_dashboard as bd


def app(file="applications/x.md", status="not-submitted", **fit):
    a = {"_file": file, "status": status, "company": file, "role": "R"}
    a.update({k: str(v) for k, v in fit.items()})
    return a


FULL = dict(fit_role=8, fit_stack=7, fit_gates=9, fit_path=5)


class ParseFit(unittest.TestCase):
    def test_full_score_sums(self):
        fit, warn = bd.parse_fit(app(**FULL))
        self.assertIsNone(warn)
        self.assertEqual(fit[0], 29)
        self.assertFalse(fit[2])

    def test_unscored_is_silent(self):
        # Most historical files have no score; that must not spam warnings.
        self.assertEqual(bd.parse_fit(app()), (None, None))

    def test_partial_score_warns_and_is_ignored(self):
        fit, warn = bd.parse_fit(app(fit_role=8, fit_stack=7))
        self.assertIsNone(fit)
        self.assertIn("fit_gates", warn)

    def test_out_of_range_warns(self):
        fit, warn = bd.parse_fit(app(**{**FULL, "fit_path": 11}))
        self.assertIsNone(fit)
        self.assertIn("outside", warn)

    def test_non_integer_warns(self):
        fit, warn = bd.parse_fit(app(**{**FULL, "fit_stack": "high"}))
        self.assertIsNone(fit)
        self.assertIn("not an integer", warn)

    def test_inline_comment_is_stripped(self):
        a = app(**FULL)
        a["fit_role"] = "8   # Tier 1"
        fit, warn = bd.parse_fit(a)
        self.assertIsNone(warn)
        self.assertEqual(fit[1]["fit_role"], 8)

    def test_zero_gates_marks_gated(self):
        fit, _ = bd.parse_fit(app(fit_role=10, fit_stack=10, fit_gates=0, fit_path=10))
        self.assertTrue(fit[2])


class Queue(unittest.TestCase):
    def build(self, apps):
        for a in apps:
            a["_fit"], _ = bd.parse_fit(a)
        return "\n".join(bd.build_queue(apps))

    def test_gated_never_ranked_above_viable(self):
        text = self.build([
            app("applications/gated.md", fit_role=10, fit_stack=10, fit_gates=0, fit_path=10),
            app("applications/ok.md", fit_role=3, fit_stack=3, fit_gates=3, fit_path=3),
        ])
        ranked, gated_block = text.split("**Gated out")
        self.assertIn("ok.md", ranked)
        self.assertNotIn("gated.md", ranked)
        self.assertIn("gated.md", gated_block)

    def test_tie_breaks_on_path(self):
        text = self.build([
            app("applications/cold.md", fit_role=9, fit_stack=9, fit_gates=9, fit_path=3),
            app("applications/warm.md", fit_role=7, fit_stack=7, fit_gates=9, fit_path=7),
        ])
        self.assertLess(text.index("warm.md"), text.index("cold.md"))

    def test_submitted_roles_excluded(self):
        text = self.build([app("applications/done.md", status="submitted", **FULL)])
        self.assertEqual(text, "")

    def test_unscored_listed(self):
        text = self.build([app("applications/new.md")])
        self.assertIn("Unscored (1)", text)

    def test_closed_posting_leaves_the_ranking(self):
        # A role whose posting closed cannot be submitted; ranking it would hide
        # the live roles below it.
        closed = app("applications/closed.md", fit_role=10, fit_stack=10, fit_gates=10, fit_path=10)
        closed["_closed"] = True
        text = self.build([closed, app("applications/live.md", **FULL)])
        ranked, closed_block = text.split("**Posting closed")
        self.assertIn("live.md", ranked)
        self.assertNotIn("closed.md", ranked)
        self.assertIn("closed.md", closed_block)
        self.assertIn("1. **29**", ranked)


class ClosedNote(unittest.TestCase):
    def test_dated_closed_notes_match(self):
        for body in ("2026-10-05 - Posting closed: Greenhouse API returns 404",
                     "2026-10-05 - Posting no longer live: careers.sap.com lists ..."):
            self.assertTrue(bd.posting_closed(body), body)

    def test_hedged_or_unrelated_text_does_not_match(self):
        for body in ("Not on the Lever board - very likely closed", "The posting is live.",
                     "2026-10-06 - Was the posting closed? No - verified live again.",
                     "It was reopened after Posting closed on 2026-09-01; live now."):
            self.assertFalse(bd.posting_closed(body), body)

    def test_frontmatter_alone_does_not_count(self):
        text = "---\nfit_note: Posting closed 2026-10-05 per a mirror\n---\n\n## Notes\n2026-10-05 - Found.\n"
        self.assertFalse(bd.posting_closed(text))
        self.assertTrue(bd.posting_closed(text + "2026-10-06 - Posting closed: board 404.\n"))


class Coordination(unittest.TestCase):
    def _file(self, text):
        import tempfile, pathlib
        d = tempfile.mkdtemp()
        p = pathlib.Path(d) / "f.md"
        p.write_text(text, encoding="utf-8")
        return p

    def test_activity_newest_first_in_file_order(self):
        p = self._file("# x\n## Claims\n- 2026-12-19 18:00 | a | claim\n## Log\n"
                       "- 2026-12-19 10:00 | a | first\n- 2026-12-19 09:00 | b | second\n")
        lines = bd.activity_lines(p, limit=5)
        # append order is time order, even when a later entry carries an earlier clock
        self.assertEqual(lines[0], "- 2026-12-19 09:00 | b | second")
        self.assertEqual(len(lines), 2)  # the claim is not log history

    def test_open_questions_only_unchecked(self):
        p = self._file("- [ ] open one\n- [x] done one\n- [ ] open two\n")
        self.assertEqual(bd.open_questions(p), ["open one", "open two"])

    def test_missing_files_are_empty(self):
        import pathlib
        self.assertEqual(bd.activity_lines(pathlib.Path("/nonexistent/a.md")), [])
        self.assertEqual(bd.open_questions(pathlib.Path("/nonexistent/q.md")), [])


if __name__ == "__main__":
    unittest.main()
