#!/usr/bin/env python3
"""Friction-chat helper (prompt-therapy craft; playbooks/friction-chat.md, d-work #15). Kernel: Python 3.12+, stdlib.

Two mechanical steps of the play-book:
- `check`: the problems in a chat email before it is sent (play-book step 9); empty means it may be sent. At most
  250 words; the AI line (Wren's signature, as user-research's); the stop line; in the first email the line saying it
  is not therapy and not advice; a "Why I ask:" line when the email asks anything; and every canon id it cites
  resolves in the canon it is pointed at and carries the grade that canon gives it (`dmc:evidence-grade`).
- `run`: replays one example exchange (a fixture) against the decision records and `check`: every recorded outcome is
  an outcome of the record it names, no content answer comes before consent, nothing is sent after a stop, and every
  email Wren sends passes `check`.

A cited id is an entry (`S5`), a problem class (`O10`), a root group (`K3`), an anchor (`A1`), a tree node
(`N1.1.1.2.1`, `V5`) or a segment in backticks (`` `team-leads` ``), followed by its grade in parentheses:
`(E, <n> observer(s))`, `(H)` or `(candidate)`. The grade each id must carry, read from the canon:
- an entry: E when one of its sources is an observation (`observed:`, `interview:`, `channel:`), H otherwise;
- an anchor: E with exactly its `observers:` count;
- a problem class, a root group, a segment: H (the canon labels every such line H at the pin read);
- a tree node: candidate when it is a symptom no entry is rooted in (unobserved), H otherwise. A tree node's own
  label is not read (canon.py's node reader is unchanged), so E is never accepted on one: cite the entry instead.
What is not in the canon carries no id and is said in words ("not in the canon"); `check` cannot see that.

Usage:
  chat.py check <email-file> (--canon <dir> | --at <repo> <commit>) [--first]
  chat.py run <fixture.json> (--canon <dir> | --at <repo> <commit>)
Exit 0 when nothing is found, 1 when a problem is.
"""
import sys
if sys.version_info < (3, 12):
    sys.exit("chat.py: Python 3.12+ required")
import argparse, json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / "dyad" / "scripts"))
import dyadlib
import canon, thread

CRAFT = HERE.parent
MAX_WORDS = 250
NOT_THERAPY = re.compile(r"\bnot therapy\b", re.I)
NOT_ADVICE = re.compile(r"\bnot (?:\w+ ){0,2}advice\b", re.I)
CITED = re.compile(r"(?<![\w`./-])(?P<id>[A-Z]\d+(?:\.\d+)*|`[a-z][a-z-]*`)(?!\w|\.\d)(?: \((?P<grade>[^)]*)\))?")
E_GRADE = re.compile(r"^E, (\d+) observers?$")
OBSERVED = ("observed:", "interview:", "channel:")
CONTENT_DOORS = ("tour", "segment", "friction")   # dmc:chat-door outcomes that are answered with the canon
STOPS = {("chat-door", "stop"), ("consent", "withdrawn"), ("consent", "declined"), ("chat-session", "end")}

INVARIANTS = [   # crafts/syseng/rules/invariants.md
    ("longer-than-research", lambda: MAX_WORDS > thread.MAX_WORDS),
    ("signature-says-ai", lambda: "(AI)" in thread.SIGNATURE),
    ("content-doors-distinct", lambda: len(set(CONTENT_DOORS)) == len(CONTENT_DOORS)),
    ("e-grade-reads-count", lambda: E_GRADE.match("E, 1 observer") and E_GRADE.match("E, 2 observers")
                                    and not E_GRADE.match("E")),
]
dyadlib.enforce(INVARIANTS, __name__)


def words(text: str) -> int:
    return len(text.split())


def asks(email: str) -> bool:
    """True when a line of the email is a question."""
    return any(l.rstrip().endswith("?") for l in email.splitlines() if not l.lstrip().startswith(">"))


def tree_node(c: canon.Canon, nid: str) -> tuple[str, canon.Node] | None:
    for name, nodes in c.trees.items():
        if nid in nodes:
            return name, nodes[nid]
    return None


def expected(cid: str, c: canon.Canon, m: canon.Map) -> str | None:
    """The grade `cid` must carry: "E" (an entry, any count), "E=<n>" (an anchor), "H" or "candidate"; None when the
    id is in neither the canon nor its map."""
    if cid.startswith("`"):
        return "H" if cid.strip("`") in m.segments else None
    if cid in c.entries:
        srcs = [s.strip() for s in c.entries[cid].fields.get("sources", "").split(",")]
        return "E" if any(s.startswith(OBSERVED) for s in srcs) else "H"
    if cid in m.anchors:
        return f"E={m.anchors[cid]['observers']}"
    if cid in m.classes or cid in m.groups:
        return "H"
    if found := tree_node(c, cid):
        tree, node = found
        rooted = any((tree, cid) in e.roots for e in c.entries.values())
        return "candidate" if node.kind == "symptom" and not rooted else "H"
    return None


def grade_problems(email: str, c: canon.Canon, m: canon.Map) -> list[str]:
    problems = []
    for hit in CITED.finditer(email):
        cid, grade = hit["id"], hit["grade"]
        want = expected(cid, c, m)
        if want is None:
            problems.append(f"{cid}: not in the canon; say so in words, with no id")
            continue
        if grade is None:
            problems.append(f"{cid}: no grade; it carries ({'E, <n> observer(s)' if want.startswith('E') else want})")
            continue
        e = E_GRADE.match(grade.strip())
        if want == "E":
            ok = bool(e) and int(e[1]) >= 1
        elif want.startswith("E="):
            ok = bool(e) and e[1] == want[2:]
        else:
            ok = grade.strip() == want
        if not ok:
            shown = "E, <n> observer(s)" if want == "E" else (f"E, {want[2:]} observer(s)" if want.startswith("E=")
                                                               else want)
            problems.append(f"{cid}: graded ({grade}); the canon gives it ({shown})")
    return problems


def check(email: str, c: canon.Canon, m: canon.Map, first: bool = False) -> list[str]:
    """The problems with a chat email before it is sent; empty means it may be sent."""
    problems = []
    if words(email) > MAX_WORDS:
        problems.append(f"too long: {words(email)} words, at most {MAX_WORDS}")
    if thread.SIGNATURE not in email:
        problems.append("the AI line missing: sign as Wren (AI)")
    if thread.WREN_IS_CLAUDE.search(email):
        problems.append("names Claude as what Wren is")
    if not thread.STOP.search(email):
        problems.append("no stop line: say they can stop anytime")
    if first and not (NOT_THERAPY.search(email) and NOT_ADVICE.search(email)):
        problems.append("the first email must say this is not therapy and not advice")
    if asks(email) and thread.WHY_LINE not in email:
        problems.append(f"asks without saying why: add a line opening {thread.WHY_LINE}")
    return problems + grade_problems(email, c, m)


def records(craft: Path = CRAFT) -> dict[str, set[str]]:
    """The craft's decision records: identifier -> its outcomes' termCodes."""
    out = {}
    for f in sorted((craft / "dmc").glob("*.jsonld")):
        d = json.loads(f.read_text())
        out[d["identifier"]] = {t["termCode"] for t in d["hasDefinedTerm"]}
    return out


def cited_ids(email: str) -> set[str]:
    return {h["id"] for h in CITED.finditer(email)}


def run(fixture: dict, c: canon.Canon, m: canon.Map, recs: dict[str, set[str]] | None = None) -> list[str]:
    """The problems with one example exchange; empty means it replays cleanly."""
    recs = records() if recs is None else recs
    problems, stopped = [], False
    agreed = fixture.get("agreed", False)                 # a fixture that continues a thread already agreed
    sent = 0 if fixture.get("opens_thread", True) else 1  # only a thread's first email carries the first-email line
    never = set(fixture.get("never_cites", []))
    for i, turn in enumerate(fixture["turns"], 1):
        if stopped:
            problems.append(f"turn {i}: comes after the chat stopped")
        reads = turn.get("read", {})
        for rec, outs in reads.items():
            for out in ([outs] if isinstance(outs, str) else outs):
                if rec not in recs:
                    problems.append(f"turn {i}: no record dmc:{rec}")
                elif out not in recs[rec]:
                    problems.append(f"turn {i}: {out!r} is not an outcome of dmc:{rec}")
        if reads.get("consent") == "agreed":
            agreed = True
        if reads.get("chat-door") in CONTENT_DOORS and not agreed:
            problems.append(f"turn {i}: a {reads['chat-door']} answer before consent")
        if email := turn.get("out"):
            for p in check(email, c, m, first=sent == 0):
                problems.append(f"turn {i}: {p}")
            for cid in sorted(cited_ids(email) & never):
                problems.append(f"turn {i}: cites {cid}, which this exchange must never cite")
            sent += 1
        if any((rec, (outs if isinstance(outs, str) else None)) in STOPS for rec, outs in reads.items()):
            stopped = True
    return problems


def load(args) -> tuple[canon.Canon, canon.Map]:
    if args.canon:
        d = Path(args.canon)
        return canon.load(d), canon.load_map(d)
    repo, commit = Path(args.at[0]), args.at[1]
    return canon.load_at(repo, commit), canon.load_map_at(repo, commit)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="chat.py")
    ap.add_argument("verb", choices=("check", "run"))
    ap.add_argument("file")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--canon")
    src.add_argument("--at", nargs=2, metavar=("REPO", "COMMIT"))
    ap.add_argument("--first", action="store_true")
    args = ap.parse_args(argv)
    c, m = load(args)
    text = Path(args.file).read_text()
    problems = check(text, c, m, args.first) if args.verb == "check" else run(json.loads(text), c, m)
    for p in problems:
        print(f"FAIL [chat] {p}")
    if not problems:
        print(f"ok   [chat] {args.verb} {args.file}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
