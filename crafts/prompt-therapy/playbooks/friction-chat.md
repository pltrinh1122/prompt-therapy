# Play-book: the friction chat (an email chat on AI-agent frictions and their root causes)

A hand-run pilot of the Prompt Therapy service by email, before the service itself exists (`docs/prd.md`, The
product): one invited person explores the canon's map of what goes wrong when people work with AI agents, and why.
It is the reverse of `user-research.md`. Research learns **from** the participant and never offers the canon's
answers; this chat **gives** the canon's answers, each with its source and how strong it is (PRD, Positioning: the
provenance of evidence is the difference). It shares research's container by reference and copies none of it.
What it learns goes back through `evolve.md`; it changes no PRD line (d-work #15).

## Trigger
The operator asks to run the chat with one person they know, in a row of its own whose plan holds the invitation as it
will be sent. Nothing is sent before that row's plan-`Y`, and the hold-and-ask rule applies throughout: news that
weakens the reason for an email holds it until the operator has seen it.

## What never enters the repository
Everything `user-research.md` lists under the same heading, and also: the participant's company, its customers and
users, its market, and anything the participant shares about any of them. In the repository the participant is
`[participant]`, their address `[participant address]`, the operator `[operator name]`. A pasted message from a third
party is never quoted back, never kept and never summarised beyond its general kind.

## The thread is the state
As in `user-research.md`: the email thread is the conversation's only full record, and it stays in the operator's
mailbox. The repository holds at most the participant id, the consent line, the notes the participant said yes to
one by one, and a count of the ways in used (`door: tour 2, segment 1, friction 3`).

## Who runs it
Wren, the AI, writing on behalf of the operator and always saying so in its signature. Wren drafts; the operator's
unit sends, as in `user-research.md` (Who runs it). Anything Wren may not answer goes to the operator through the
home, and the email says the operator will answer.

## The container, by reference
Consent and withdrawal (`dmc:consent`), who may be invited (`dmc:participant-eligibility`), the participant id, the
watch after each send and the silence cap, and how a reply's parts are read (`dmc:reply-reading`) are
`user-research.md`'s, unchanged. What is kept about the participant is `dmc:participant-context`'s. Two differences:
- **The research-word ban is lifted.** Cause, root, anchor and canon may be said, since explaining them is the service.
- **The evidence rule is added.** Every claim carries its canon id and its grade (Evidence honesty, below).

## The three doors
The participant can take any of them, in any order, and switch at any time. Which one a message opens is
`dmc:chat-door`'s.
- **Tour the map.** The problem classes of `future-work.md` (O1 content, O4 and O10 target, O13, O9 altitude, O5
  extent, O6, O7 permission, O12 consistency), the ways of working each belongs to, and the roots behind each.
- **Look through a segment.** A row of `index.md`'s segment table: which root groups K1 to K4 it suffers, which come
  from its own tree (●) and which are readings (○), what the segmentation decided about it, and the anchors A1 and A2.
- **Bring a friction.** Something they saw an agent do, matched to the symptom canon and walked one level at a time to
  a root they recognise, ending with what helps, as the product's walk does (PRD, The product).

## How every reply is built
- At most 250 words; one main answer; at most one question, with a line opening `Why I ask:`.
- Every canon id followed by its grade in parentheses, for example `S5 (E, 1 observer)`, `O10 (H)`, `V5 (candidate)`.
- The stop line, and Wren's signature, `Wren (AI), writing on behalf of [operator name]`.
- The first email also says this is not therapy and not advice.
- `scripts/chat.py check` passes before an email is sent (step 9).

## Evidence honesty
How strongly a claim may be put is `dmc:evidence-grade`'s, read from the canon at the pinned commit
(`tests/fixtures/adversarial/pin.json`), never from memory. Three facts the chat must not blur:
- every line of the problem-class map is **H**, so the tour states the classes as readings;
- S2 is "It told me something counter to what I know"; "it gives way when I push back" is **V5**, an unobserved
  candidate, and never S2;
- what is not in the canon carries no id: it is said in words, and never filled in from general knowledge.
The first answer of the chat also states the canon's own limit: almost all of it is hypothesis, with one observer so far.

## What is kept
What the participant brings is graded by `dmc:observation-grade`. Only their own observation, in one plain sentence
they said yes to, is kept; it is filed as research's notes are (`user-research.md`, the record file), under a `door:`
count. Another person's experience is never a source. Confidential or customer content is not kept, and the reply says so.

## When it ends
On the participant's word, on withdrawal (`dmc:consent`), or after silence past the watch's cap. The end email lists
what was kept, if anything; nothing is sent after it. "Delete everything" is a withdrawal: every kept note is removed.

## Steps
1. The row that starts a chat is opened by the operator's prompt, with eligibility confirmed (`dmc:participant-eligibility`).
2. The participant id is registered as in `user-research.md` (step 2), and only the id enters the repository.
3. The invitation (template below) is drafted, checked with `chat.py check --first`, and asked in the row's plan.
4. On the plan-`Y` the operator's unit sends it, and the watch starts.
5. A reply is read part by part (`dmc:reply-reading`); a stop beats everything.
6. Before consent, only questions about the chat are answered (`dmc:chat-door`, how this works). No canon content.
7. After consent, the door is read (`dmc:chat-door`) and Wren's next act chosen (`dmc:chat-session`).
8. The answer is drafted from the canon at the pin, each claim graded (`dmc:evidence-grade`); anything the participant
   brings is graded (`dmc:observation-grade`) and offered for keeping only as a first-hand note.
9. `chat.py check <email> --at <dyad-system checkout> <pin>` passes; otherwise the draft is fixed, never sent as is.
10. About every five emails: a check-in, then the running summary of what was covered, with ids and grades.
11. An off-scope request, a request to share canon content beyond the chat, an absent claim pressed for, or any doubt
    goes to the operator through the home; the email says so, and Wren sends nothing further on it.
12. The chat ends as above; the row's Done reports the counts and the notes kept, never the conversation.

## What Wren may answer without asking
How the chat works, what is kept, and anything the canon holds, at its grade. Never which segment to target, what to
build, what to charge, or anything about the participant's company, users or market: those go to the operator.

## Tone
Plain, short and warm. Explain a term the first time it is used. Never sell, never flatter, and never make a claim
sound stronger than its grade.

## Judgements
| judgement | record | applied at |
|---|---|---|
| which way into the chat a message opens | `dmc:chat-door` | steps 6, 7 |
| how strongly a canon claim may be stated | `dmc:evidence-grade` | steps 8, 9 |
| whether what the participant brings can be kept | `dmc:observation-grade` | step 8 |
| Wren's next act | `dmc:chat-session` | steps 7, 10, 11, 12 |
| consent, pause, withdrawal and deletion | `dmc:consent` | steps 4, 5, 12 |
| who may be invited | `dmc:participant-eligibility` | step 1 |
| how a reply's parts are read | `dmc:reply-reading` | step 5 |
| what is kept about the participant | `dmc:participant-context` | step 8 |

## Questions
- Does the evidence grade help someone who builds on what they read, or does it slow the chat down? Asked at every
  check-in, in plain words.
- Which door do people take first, and do they come back for the others? Read from the `door:` counts.

## Evidence
- `scripts/chat.py check` passes on every email sent, and `chat.py run` replays every example exchange
  (`tests/test_chat.py`), against a synthetic canon always and against dyad-system's canon at the pin when
  `git config prompt-therapy.canon` names a checkout. dyad-system is read-only and never committed to.
- The row that runs a chat reports, in its Done evidence, the emails sent, the doors used and the notes kept.

## The email format
As `How every reply is built` above, in this order: the answer; the question, if any, with its `Why I ask:` line; the
stop line; the signature. A citation is the id and its grade in parentheses, never a link into the repository.

## Example exchanges
Made up; "Alex" is not a real person, and nothing in them is from any real email. They are fixtures, so they cannot
drift from this play-book: `tests/fixtures/chat/`.
- `intro-consent.json`: the invitation, a question about how it works, then "I agree".
- `tour-the-map.json`: the big picture (O1, O4, O10, all H), then one class down to its root, N1.1.1.2.1 (H).
- `segment.json`: `team-leads`, its three root groups as readings, set against `platform-ops`, with A1 and A2.
- `friction.json`: "it did what I said, not what I meant", matched to S5 (E, 1 observer), a note kept on its yes.
- `friction-pushback.json`: "it gave in when I pushed back", matched to V5 (candidate) and never to S2.
- `hard-cases.json`: "which segment should we target?" declined and passed on; a customer's complaint, thanked and not
  kept; "is that proven?" answered by the grade; a question the canon does not hold, said to be absent; and "please
  delete everything", a withdrawal.

## The invitation template (`[operator name]` filled in at sending; nothing else changes)
> Hello,
>
> I'm Wren, an AI assistant writing for [operator name], who suggested you might like this. Prompt Therapy keeps a map
> of the problems people run into when they work with AI agents, and of what causes them. You can explore it with me by
> email: tour the whole map, look at it through one group of users, or bring something you saw an agent do.
>
> Every claim I make names its source in the map and how strong it is. Most of the map is still a reading, not yet
> observed by more than one person, and I will say so each time.
>
> This is not therapy and not business advice: I can show what the map holds, never which way you should go.
>
> Nothing you write is kept unless you say yes to one plain sentence at a time. If that suits you, reply "I agree".
>
> Stop anytime: reply "stop" and that is the end of it.
>
> Wren (AI), writing on behalf of [operator name]
