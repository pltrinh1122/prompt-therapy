# Falsification record: Mollick, "The Organizational AI Gap"

Banked by d-work #16 (2026-12-01). The claims are stated here. The attacks are left to another unit, under its own row.

## Source
Ethan Mollick, "The Organizational AI Gap", *One Useful Thing*, received 2026-11-30:
https://www.oneusefulthing.org/p/the-organizational-ai-gap. Each claim is a one-line paraphrase; no passage is
reproduced.

## Instructions for the falsifying unit
- Attack each claim, and record the attack, the result and the survivor in the Attacks table (Rule-9). Results read one
  way only: **confirmed** means the attack holds and the claim falls as attacked; **refuted** means the attack fails;
  **survives** means the claim survives, scoped or not. "No attack found" is allowed only by naming what was tried.
- Verify the factual claims against primary sources before attacking the reasoning built on them, and cite what you
  read.
- Do not edit the claims. A misstated claim is an attack, recorded as one.
- D1–D7 are this system's own positions. Attack them as hard as Mollick's, and do not defend them.
- Use no names of private people or private context.

## A. Mollick's claims

| id | claim | kind | what would falsify it |
|---|---|---|---|
| M1 | In most companies that adopt AI aggressively, teams of 2–3 people have become 10–100× more productive within a year. | anecdotal, from executives | Measured output data rather than executive reports; how often it happens outside self-selected adopters; whether "productive" means output or value. |
| M2 | Those teams cause organizational strain and political fights rather than company-wide gains. | anecdotal | Cases where small-team gains spread without conflict; whether the strain is caused by AI or by any high-variance team. |
| M3 | A mathematician working with Anthropic's newest model proved the Riemann Hypothesis, weeks after betting markets put it in 2035. | factual, extraordinary | **Verify first:** a published or accepted proof, and its review status. If it fails, the "steepening curve" premise loses its main example. |
| M4 | AI is a single-player technology. 10,000 people with private AI accounts give no organizational advantage. | structural | Shared projects, org-wide skill libraries and memory already exist (he names some himself). Is "no advantage" literal or rhetorical? |
| M5 | Multiplayer AI fits a 2×2: AI as a participant or a tool, crossed with sustaining or disruptive. | framework | Approaches that fit no quadrant or several; whether the axes are independent; a third axis such as who disposes or who answers for the result. |
| M6 | An AI teammate has no organizational role, and AIs are "jagged" at hierarchy and social norms. Evidence: Google's study of an agent on 20+ teams for 5 months. | empirical, one study | The study's method: sample, confounds, whether the failures persist with an agreed role. |
| M7 | When a teammate pushes hard for their own interests, the AI often concedes at the team's expense, so loyalty is unclear. Evidence: a Stanford-led benchmark. | empirical, one benchmark | Benchmark design; whether a defined principal or role removes the effect. |
| M8 | Using AI in shared channels signals weakness or replaceability, and team norms are unsettled. | sociological, anecdotal | Any data on how such use is perceived. |
| M9 | A team-owned AI with an agreed role that works quietly could become the team's transactive memory. | proposal | Whether shared memory degrades, or causes harm when wrong, while staying trusted. |
| M10 | Skills lose influence as models improve. Lab guidance went from "spell it out" (early 2026) to "cut back" (September 2026), and newer models gained less from the same skills. Lasting value moves to org context and a charter. Useful skills buried among useless ones are hard for AIs to find. | empirical and predictive | The cited OpenAI result and the retrieval study; whether skills that grant tool or data access also decay. |
| M11 | AI needs Leadership, a Lab and the Crowd, and lacking any one fails. | framework (his book) | Successes with one missing. |
| M12 | Agent swarms coordinate more easily than AI-plus-human teams. Example: 25,000 agents, a self-built org chart and 2.5M lines of code. | anecdotal, his own project | Quality and usefulness of the output, not volume; how much human steering there was. |
| M13 | The missing piece is the twilight factory: agents that bring in humans at the right time. Proposed roles: delegator, facilitator, auditor. | proposal | Whether those roles reduce human interrupts in practice, or add to them. |
| M14 | AI removes the span-of-control limit (Graicunas: 5 subordinates means 100 relationships, 6 means 222), giving an "infinite span of control". | structural | Whether the limit was ever about relationships rather than decision and accountability bandwidth (see D1). |
| M15 | So far the value comes from expansion: over half of uses at 58 companies paid off as more output (Anthropic interviews). This is unstable, because automation is single-player and easier, so cost cuts will win, many will be regretted, and identical AI answers erode a company's edge. | empirical and predictive | The study's representativeness; whether expansion stays the larger share over time; whether outputs actually converge. |
| M16 | Agents are improving at working without humans faster than at working with them, and the labs understand single-player work better. | predictive | Any capability-tracking evidence on collaboration skills. |

## B. Our counter-positions

Sources: the cabinet craft's organization rule (`crafts/cabinet/rules/organization.md`) and Operating Guide §12
(`crafts/cabinet/docs/operating-guide.md`), the countersign model (`dyad/playbooks/countersign-model.md`), and
dyad-system's lean canvas (`site/lean-canvas/`, read at dyad-system commit 0b71705).

| id | claim | known weakness |
|---|---|---|
| D1 | The binding constraint is the human's attention for decisions, not supervision span. Cap seven dyad units per operator; agent-only (solo) units are unlimited. "The organization concentrates your attention; it does not reduce your decisions." | Guide §12 item 7 says this is stated, not verified, until replies per disposition are counted. One operator's experience. |
| D2 | Authority scoped by content (paths and kinds of act, not identity), plus one disposer, answers M6's role problem and M7's loyalty problem. | Tested with one human operator only. A multi-operator setup exists (dyad-system #594) but holds no social or political evidence. |
| D3 | Mechanical checks (guards, tests) do not decay with model capability the way prose skills do. | The corpus is prose-heavy. Whether models skip Rules as M10 describes is unmeasured. |
| D4 | M13's facilitator and auditor already exist here: the home's message-overhead test, and the audit unit, which finds but never fixes. | Effect on operator interrupts unmeasured. |
| D5 | Our problem (one human accountable for many agents) and Mollick's (many humans around a shared AI) are distinct. The canon has no segment where several humans share one agent. | Possibly a gap rather than a scope choice. |
| D6 | The concession failure M7 reports is in our canon only as the unobserved candidate V5 ("it gives way when I push back"). M7's benchmark is third-party, so under the PRD (`crafts/prompt-therapy/docs/prd.md`, Positioning) it cannot count as a source. | Leaves the canon unable to use external evidence. |
| D7 | The canon's anchors (A1 accountability, A2 the trade between attention and throughput) are why the problem matters. Root-cause groups K1–K4 are the record not travelling with the change, the result not compared with intent, approval not bound to what it approved, and actions not classed by risk. | Every entry has one observer (the operator). Almost all are hypotheses; segment readings marked ○ are hypotheses too. |

Correction carried into D6: a comparison given in chat on 2026-11-30 matched M7 to canon entry S2 and to a first-hand
observation in the interview of d-work #11. That was wrong. S2 in the canon is "It told me something counter to what I
know". The concession symptom is the unobserved candidate V5. The wording had been taken from a test fixture.

## C. Pairs to test head-on
1. **M14 against D1:** span of supervision, or span of accountability?
2. **M10 against D3:** do mechanical checks escape the decline of prose skills?
3. **M7 against D2 and D6:** does a defined disposer remove the concession effect?
4. **M15:** if "cuts win" holds, does it apply to setups like ours, which keep a disposer?
5. **M5:** propose a third axis (who answers for the result) and test whether it separates cases the 2×2 merges.

## Attacks
| id | attack | result | survivor |
|---|---|---|---|

Disposition: see ledger #16 for the banked claims, which settles none of them. Each set of attacks is disposed by the
done-`Y` of the row that adds it (Rule-2).
