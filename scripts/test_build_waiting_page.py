#!/usr/bin/env python3
"""Tests for build_waiting_page.py.

Stdlib only, matching the script.  Run:  python3 scripts/test_build_waiting_page.py
"""
import unittest
from datetime import date

import build_waiting_page as wp


def app(file="applications/x.md", status="submitted", **fields):
    a = {"_file": file, "status": status, "company": "Acme Ltd.", "role": "Student"}
    a.update(fields)
    return a


def collect(apps, leads=(), bodies=None):
    bodies = bodies or {}
    return wp.collect(list(apps), list(leads), lambda f: bodies.get(f, ""))


class CvKey(unittest.TestCase):
    def test_file_name_from_cv_version(self):
        self.assertEqual(wp.cv_key(app(cv_version="Roy_Carmelli_CV_Google.pdf")), "Roy_Carmelli_CV_Google")
        self.assertEqual(wp.cv_key(app(cv_version="Roy_Carmelli_CV_ChargeAfter.pdf (+ English transcript)")),
                         "Roy_Carmelli_CV_ChargeAfter")
        self.assertEqual(wp.cv_key(app(cv_version="Roy_Carmelli_CV_Apple")), "Roy_Carmelli_CV_Apple")

    def test_general_shorthand(self):
        self.assertEqual(wp.cv_key(app(cv_version="General")), "Roy_Carmelli_CV_General")

    def test_no_file_name_falls_back_to_role(self):
        self.assertEqual(wp.cv_key(app("applications/acme-dev.md", cv_version="גרסת Low-Level")), "role-acme-dev")
        self.assertEqual(wp.cv_key(app("applications/acme-dev.md")), "role-acme-dev")

    def test_key_is_a_valid_db_segment(self):
        import re
        for value in ("Roy_Carmelli_CV_IAI_CSharp_147023_HE.pdf", "", "Full-Stack / Frontend (TBD)"):
            self.assertRegex(wp.cv_key(app(cv_version=value)), r"^[A-Za-z0-9_-]{1,200}$")

    def test_exported_on_both_lists(self):
        self.assertEqual(collect([app(cv_version="Roy_Carmelli_CV_F5.pdf")])[0]["cv"], "Roy_Carmelli_CV_F5")
        todo = wp.collect_todo([app(status="not-submitted", found="2026-11-01", fit_gates="5",
                                    cv_version="Roy_Carmelli_CV_Earnix.pdf")],
                               lambda f: "", date(2026, 11, 2))
        self.assertEqual(todo[0]["cv"], "Roy_Carmelli_CV_Earnix")


class Collect(unittest.TestCase):
    def test_only_waiting_statuses(self):
        apps = [app(f"applications/{s}.md", s) for s in
                ("submitted", "in-review", "interview", "offer",
                 "not-submitted", "rejected", "dropped")]
        got = {e["status"] for e in collect(apps)}
        self.assertEqual(got, {"submitted", "in-review", "interview", "offer"})

    def test_private_fields_never_exported(self):
        entry = collect([app(contact="a@b.com", gmail="secret", fit_role="9")])[0]
        for key in ("contact", "gmail", "fit_role", "_file"):
            self.assertNotIn(key, entry)

    def test_role_id_is_db_safe_file_stem(self):
        e = collect([app(file="applications/acme-ai dev+intern.md")])[0]
        self.assertEqual(e["id"], "acme-ai-dev-intern")
        self.assertRegex(e["id"], r"^[A-Za-z0-9_-]+$")

    def test_follow_up_exported_as_iso_only(self):
        self.assertEqual(collect([app(follow_up="2026-12-15")])[0]["follow_up"], "2026-12-15")
        self.assertEqual(collect([app(follow_up="soon")])[0]["follow_up"], "")

    def test_prep_link_only_for_existing_kit(self):
        got = collect([app(file="applications/a.md"), app(file="applications/b.md")],
                      bodies={"applications/a.md": "kit: prep/mypas-ai-developer/x.md",
                              "applications/b.md": "see prep/no-such-kit/"})
        self.assertEqual(got[0]["prep"], wp.REPO_TREE + "mypas-ai-developer")
        self.assertEqual(got[1]["prep"], "")

    def test_blurb_passed_through_and_optional(self):
        self.assertEqual(collect([app(blurb="  פיתוח backend  ")])[0]["blurb"], "פיתוח backend")
        self.assertEqual(collect([app()])[0]["blurb"], "")

    def test_private_text_not_leaked_via_other_fields(self):
        entry = collect([app(contact="dana@x.com", gmail="gmail-secret",
                             fit_note="note-secret", fit_gates="0", blurb="public")],
                        bodies={"applications/x.md": "body-secret"})[0]
        blob = repr(entry)
        for secret in ("dana@x.com", "gmail-secret", "note-secret", "body-secret"):
            self.assertNotIn(secret, blob)
        for key in ("fit_note", "fit_gates", "fit_stack", "fit_path"):
            self.assertNotIn(key, entry)

    def test_company_suffix_stripped(self):
        self.assertEqual(collect([app()])[0]["company"], "Acme")

    def test_placeholder_link_dropped(self):
        self.assertEqual(collect([app(jd_link="לינק למשרה")])[0]["link"], "")
        self.assertEqual(collect([app(jd_link="https://x.io/j")])[0]["link"], "https://x.io/j")

    def test_bad_date_becomes_empty(self):
        self.assertEqual(collect([app(applied="soon")])[0]["applied"], "")
        self.assertEqual(collect([app(applied="2026-08-09")])[0]["applied"], "2026-08-09")

    def test_referral_from_lead_or_contact(self):
        lead = {"status": "referred", "linked_application": "applications/a.md"}
        got = collect([app("applications/a.md"), app("applications/b.md"),
                       app("applications/c.md", contact="referral via Dana")], [lead])
        self.assertEqual([e["referral"] for e in got], [True, False, True])

    def test_contacted_lead_is_not_a_referral(self):
        lead = {"status": "contacted", "linked_application": "applications/a.md"}
        self.assertFalse(collect([app("applications/a.md")], [lead])[0]["referral"])

    def test_closed_posting_excluded_from_page(self):
        bodies = {"applications/a.md": "2026-10-01 - Posting closed as of today.",
                  "applications/c.md": "Posting no longer live."}
        got = collect([app("applications/a.md"), app("applications/b.md", role="Open"),
                       app("applications/c.md")], bodies=bodies)
        self.assertEqual([e["role"] for e in got], ["Open"])

    def test_company_with_only_closed_roles_disappears(self):
        bodies = {"applications/a.md": "Posting closed."}
        got = collect([app("applications/a.md", company="Gone"),
                       app("applications/b.md", company="Here")], bodies=bodies)
        self.assertEqual({e["company"] for e in got}, {"Here"})


class CollectTodo(unittest.TestCase):
    TODAY = date(2026, 10, 4)

    def todo(self, apps, bodies=None):
        bodies = bodies or {}
        return wp.collect_todo(list(apps), lambda f: bodies.get(f, ""), self.TODAY)

    def fresh(self, file="applications/t.md", **fields):
        base = dict(status="not-submitted", found="2026-10-01", fit_gates="7")
        base.update(fields)
        return app(file, **base)

    def test_recent_open_role_included(self):
        self.assertEqual(len(self.todo([self.fresh()])), 1)

    def test_window_boundaries(self):
        got = self.todo([self.fresh("applications/a.md", found="2026-09-27"),
                         self.fresh("applications/b.md", found="2026-09-26"),
                         self.fresh("applications/c.md", found="2026-10-04"),
                         self.fresh("applications/d.md", found="2026-10-05")])
        self.assertEqual({e["found"] for e in got}, {"2026-09-27", "2026-10-04"})

    def test_older_than_a_week_excluded(self):
        self.assertEqual(self.todo([self.fresh(found="2026-08-05")]), [])

    def test_missing_or_bad_found_excluded(self):
        self.assertEqual(self.todo([self.fresh(found=""), self.fresh(found="yesterday")]), [])
        self.assertEqual(self.todo([app(status="not-submitted", fit_gates="7")]), [])

    def test_gated_out_excluded(self):
        self.assertEqual(self.todo([self.fresh(fit_gates="0")]), [])
        self.assertEqual(self.todo([self.fresh(fit_gates="")]), [])
        self.assertEqual(self.todo([self.fresh(fit_gates="n/a")]), [])

    def test_closed_posting_excluded(self):
        bodies = {"applications/t.md": "2026-10-02 - Posting closed."}
        self.assertEqual(self.todo([self.fresh()], bodies), [])

    def test_other_statuses_excluded(self):
        got = self.todo([self.fresh(f"applications/{s}.md", status=s) for s in
                         ("submitted", "in-review", "interview", "offer", "rejected", "dropped")])
        self.assertEqual(got, [])

    def test_newest_first(self):
        got = self.todo([self.fresh("applications/a.md", role="Old", found="2026-09-30"),
                         self.fresh("applications/b.md", role="New", found="2026-10-03")])
        self.assertEqual([e["role"] for e in got], ["New", "Old"])

    def test_verdict_orders_and_unknown_dropped(self):
        got = self.todo([self.fresh("applications/a.md", role="Side", verdict="side"),
                         self.fresh("applications/b.md", role="Strong", verdict="strong"),
                         self.fresh("applications/c.md", role="None"),
                         self.fresh("applications/d.md", role="Odd", verdict="maybe-later")])
        self.assertEqual([e["role"] for e in got][:2], ["Strong", "Side"])
        self.assertEqual({e["role"]: e["verdict"] for e in got}["Odd"], "")

    def test_pitch_and_salary_passed_through(self):
        e = self.todo([self.fresh(pitch="why apply", salary_est="60 per hour")])[0]
        self.assertEqual((e["pitch"], e["salary"]), ("why apply", "60 per hour"))

    def test_only_public_fields_exported(self):
        entry = self.todo([self.fresh(
            contact="Dana referral", gmail="gmail-secret", fit_role="9", fit_stack="8",
            fit_path="7", fit_note="Omer referral note", blurb="public blurb",
            location="Haifa", jd_link="https://x.io/j")],
            {"applications/t.md": "Omer Barda body-secret"})[0]
        self.assertEqual(set(entry), {"id", "company", "role", "location", "blurb", "link", "found",
                                      "cv", "pitch", "salary", "verdict"})
        blob = repr(entry)
        for secret in ("Dana", "gmail-secret", "Omer", "body-secret"):
            self.assertNotIn(secret, blob)

    def test_render_embeds_todo_and_hides_nothing_secret(self):
        html = wp.render([], "2026-10-04", [{"company": "A", "role": "</script>x", "found": "2026-10-04"}])
        self.assertNotIn("__TODO__", html)
        self.assertNotIn("__RECENT_DAYS__", html)
        self.assertNotIn("</script>x", html)
        self.assertIn(f"var RECENT_DAYS = {wp.RECENT_DAYS};", html)


class CompanyKey(unittest.TestCase):
    def test_latin_name_slugged(self):
        self.assertEqual(wp.company_key("Check Point"), "check-point")
        self.assertEqual(wp.company_key("IAI (Israel Aerospace Industries)"),
                         "iai-israel-aerospace-industries")

    def test_hebrew_name_gets_stable_hash(self):
        key = wp.company_key("מערך הדיגיטל הלאומי")
        self.assertRegex(key, r"^c-[0-9a-f]{10}$")
        self.assertEqual(key, wp.company_key("מערך הדיגיטל הלאומי"))

    def test_entry_carries_key(self):
        self.assertEqual(collect([app()])[0]["company_key"], "acme")


class Render(unittest.TestCase):
    def test_stale_days_filled_in(self):
        html = wp.render([], "2026-10-01")
        self.assertNotIn("__STALE_DAYS__", html)
        self.assertIn(f"var STALE_DAYS = {wp.STALE_DAYS};", html)

    def test_script_close_is_escaped(self):
        html = wp.render([{"role": "</script><b>x"}], "2026-10-01")
        self.assertNotIn("</script><b>", html)
        self.assertIn("2026-10-01", html)


if __name__ == "__main__":
    unittest.main()
