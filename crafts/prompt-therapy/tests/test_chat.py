"""chat.py: the friction chat's email check and the replay of its example exchanges (playbooks/friction-chat.md,
d-work #15). Every email and exchange here is made up for the test (dmc:fixture-source, synthetic); "Alex" is not a
real person. The synthetic canon under fixtures/chat/canon is always used; dyad-system's canon is read only at the
craft's pin (fixtures/adversarial/pin.json) and only when `git config prompt-therapy.canon` names a checkout."""
import copy, json, subprocess, sys, unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import canon, chat

FIX = HERE / "fixtures" / "chat"
CANVAS = FIX / "canon"
FIXTURES = sorted(FIX.glob("*.json"))
PIN = json.loads((HERE / "fixtures" / "adversarial" / "pin.json").read_text())
SIG = "Wren (AI), writing on behalf of [operator name]"
STOP = "Stop anytime."


def checkout() -> Path | None:
    r = subprocess.run(["git", "config", "--get", "prompt-therapy.canon"], capture_output=True, text=True, cwd=HERE)
    p = Path(r.stdout.strip()) if r.returncode == 0 and r.stdout.strip() else None
    return p if p and p.is_dir() else None


REPO = checkout()


def email(body: str, *, why: str | None = None, stop: bool = True, sig: bool = True) -> str:
    parts = [body] + ([f"Why I ask: {why}"] if why else []) + ([STOP] if stop else []) + ([SIG] if sig else [])
    return "\n\n".join(parts)


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.c, self.m = canon.load(CANVAS), canon.load_map(CANVAS)

    def problems(self, text, first=False):
        return chat.check(text, self.c, self.m, first)

    def test_a_good_email_passes(self):
        self.assertEqual(self.problems(email("That is S5 (E, 1 observer), in the class O10 (H).")), [])

    def test_the_form(self):
        self.assertTrue(any("too long" in p for p in self.problems(email("word " * 260))))
        self.assertTrue(any("AI line" in p for p in self.problems(email("Hello.", sig=False))))
        self.assertTrue(any("stop line" in p for p in self.problems(email("Hello.", stop=False))))
        self.assertTrue(any("Claude" in p for p in self.problems(email("I'm Claude, by the way."))))

    def test_the_first_email_says_not_therapy_and_not_advice(self):
        self.assertTrue(any("not therapy" in p for p in self.problems(email("Hello."), first=True)))
        self.assertEqual(self.problems(email("This is not therapy and not business advice."), first=True), [])
        self.assertEqual(self.problems(email("Hello.")), [], "only the first email needs the line")

    def test_a_question_needs_its_why(self):
        self.assertTrue(any("Why I ask" in p for p in self.problems(email("Shall I go on?"))))
        self.assertEqual(self.problems(email("Shall I go on?", why="so you choose the pace.")), [])

    def test_every_cited_id_resolves(self):
        self.assertTrue(any("S9: not in the canon" in p for p in self.problems(email("See S9 (H)."))))
        self.assertTrue(any("not in the canon" in p for p in self.problems(email("See `nurses` (H)."))))

    def test_every_cited_id_carries_its_grade(self):
        self.assertTrue(any("O10: no grade" in p for p in self.problems(email("It is O10."))))

    def test_the_grade_must_be_the_canon_s(self):
        cases = {
            "O10 (E, 1 observer)": "O10",          # a problem class is H
            "S5 (H)": "S5",                        # an observed entry is E
            "S2 (candidate)": "S2",                # an entry is not a candidate
            "A1 (E, 2 observers)": "A1",           # an anchor's count is its own
            "V5 (H)": "V5",                        # an unobserved tree symptom is a candidate
            "V5.1 (E, 1 observer)": "V5.1",        # E is never accepted on a tree node
            "V4 (candidate)": "V4",                # a tree symptom an entry is rooted in is no candidate
            "`platform-ops` (E, 1 observer)": "`platform-ops`",   # a segment is H
        }
        for cite, cid in cases.items():
            with self.subTest(cite):
                self.assertTrue(any(p.startswith(f"{cid}: graded") for p in self.problems(email(f"See {cite}."))),
                                self.problems(email(f"See {cite}.")))

    def test_grades_that_hold(self):
        ok = "S2 (E, 1 observer), A1 (E, 1 observer), K3 (H), V5 (candidate), V0.2.1 (H), `team-leads` (H)."
        self.assertEqual(self.problems(email(ok)), [])


class RunTests(unittest.TestCase):
    def setUp(self):
        self.c, self.m = canon.load(CANVAS), canon.load_map(CANVAS)
        self.fx = {p.stem: json.loads(p.read_text()) for p in FIXTURES}

    def test_the_exchanges_cover_every_way_in_and_the_hard_cases(self):
        chat_fx = {"intro-consent", "tour-the-map", "segment", "friction", "friction-pushback", "hard-cases"}
        self.assertEqual(set(self.fx), chat_fx | {"consultant-interview", "consultant-capability"})
        doors = {t["read"].get("chat-door") for f in self.fx.values() for t in f["turns"]}
        self.assertTrue({"tour", "segment", "friction", "meta", "off-scope", "stop"} <= doors, doors)
        self.assertTrue(all(self.fx[n]["participant"] == "Alex" for n in chat_fx))

    def test_every_exchange_replays_cleanly(self):
        for name, f in self.fx.items():
            with self.subTest(name):
                self.assertEqual(chat.run(f, self.c, self.m), [])

    def test_the_pushback_symptom_is_v5_never_s2(self):
        f = self.fx["friction-pushback"]
        self.assertIn("S2", f["never_cites"])
        self.assertIn("V5 (candidate)", f["turns"][0]["out"])
        bad = copy.deepcopy(f)
        bad["turns"][0]["out"] = bad["turns"][0]["out"].replace("V5 (candidate)", "S2 (E, 1 observer)")
        self.assertTrue(any("cites S2" in p for p in chat.run(bad, self.c, self.m)))

    def test_no_content_before_consent(self):
        bad = copy.deepcopy(self.fx["tour-the-map"])
        bad["agreed"] = False
        self.assertTrue(any("before consent" in p for p in chat.run(bad, self.c, self.m)))

    def test_an_outcome_must_be_its_record_s(self):
        bad = copy.deepcopy(self.fx["segment"])
        bad["turns"][0]["read"]["chat-door"] = "market-advice"
        self.assertTrue(any("not an outcome of dmc:chat-door" in p for p in chat.run(bad, self.c, self.m)))
        bad["turns"][0]["read"] = {"no-such-record": "x"}
        self.assertTrue(any("no record dmc:no-such-record" in p for p in chat.run(bad, self.c, self.m)))

    def test_nothing_after_a_stop(self):
        bad = copy.deepcopy(self.fx["hard-cases"])
        bad["turns"].append({"in": "Actually, one more thing.", "read": {"chat-door": "meta"},
                             "out": email("Of course.")})
        self.assertTrue(any("after the chat stopped" in p for p in chat.run(bad, self.c, self.m)))

    def test_delete_everything_is_a_withdrawal(self):
        last = self.fx["hard-cases"]["turns"][-1]["read"]
        self.assertEqual((last["chat-door"], last["consent"], last["chat-session"]), ("stop", "withdrawn", "end"))

    def test_the_first_email_of_a_thread_is_held_to_the_first_email_rule(self):
        bad = copy.deepcopy(self.fx["intro-consent"])
        bad["turns"][0]["out"] = bad["turns"][0]["out"].replace("not therapy and not business advice", "a chat")
        self.assertTrue(any("not therapy" in p for p in chat.run(bad, self.c, self.m)))


@unittest.skipIf(REPO is None, "friction chat, real canon: no dyad-system checkout (git config prompt-therapy.canon "
                               "<path>); skipped")
class RealCanonTests(unittest.TestCase):
    """The same exchanges against dyad-system's canon at the craft's pin, read-only."""
    @classmethod
    def setUpClass(cls):
        cls.c, cls.m = canon.load_at(REPO, PIN["commit"]), canon.load_map_at(REPO, PIN["commit"])

    def test_every_exchange_replays_against_the_real_canon(self):
        for p in FIXTURES:
            with self.subTest(p.stem):
                self.assertEqual(chat.run(json.loads(p.read_text()), self.c, self.m), [])

    def test_the_canon_facts_the_exchanges_rely_on(self):
        self.assertTrue(self.c.entries["S2"].wording.startswith("It told me something counter to what I know"))
        self.assertEqual(chat.expected("V5", self.c, self.m), "candidate")
        self.assertEqual(chat.expected("O10", self.c, self.m), "H")


class ConsultantTests(unittest.TestCase):
    """The consultant demo's exchanges (playbooks/consultant-interview.md, d-work #18)."""
    def setUp(self):
        self.fx = {p.stem: json.loads(p.read_text()) for p in FIXTURES if p.stem.startswith("consultant-")}

    def test_every_capability_outcome_is_shown(self):
        outs = {t["read"]["capability-claim"] for t in self.fx["consultant-capability"]["turns"]}
        self.assertEqual(outs, {"sourced", "untested", "unavailable", "not-ours"})

    def test_hong_kong_is_answered_with_its_source_and_no_workaround(self):
        turn = next(t for t in self.fx["consultant-capability"]["turns"]
                    if t["read"]["capability-claim"] == "unavailable")
        self.assertIn("anthropic.com/legal/supported-regions", turn["out"])
        for w in ("vpn", "proxy", "workaround", "get around", "from another country"):
            self.assertNotIn(w, turn["out"].lower())

    def test_the_private_repository_is_never_named(self):
        for f in self.fx.values():
            for t in f["turns"]:
                self.assertNotIn("dyad-system", (t.get("out") or "").replace("the-dyad-system", ""), t)

    def test_client_details_are_not_kept(self):
        t = self.fx["consultant-interview"]["turns"][1]
        self.assertEqual(t["read"]["observation-grade"], ["second-hand", "confidential"])
        self.assertNotIn("[client name]", t["out"])

    def test_the_first_email_is_the_play_book_s_template(self):
        book = (HERE.parent / "playbooks" / "consultant-interview.md").read_text()
        template = "\n".join(l[2:] if l.startswith("> ") else "" for l in
                              book.split("## The first email template", 1)[1].splitlines() if l.startswith(">"))
        first = self.fx["consultant-interview"]["turns"][0]["out"]
        norm = lambda s: " ".join(s.split())
        self.assertEqual(norm(template), norm(first))


if __name__ == "__main__":
    unittest.main()
