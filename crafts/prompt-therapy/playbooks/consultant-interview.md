# Play-book: the consultant interview (a demonstration of an agent interviewing by email)

Wren interviews one consultant by email, from the operator's own account. The interview is the demonstration the
consultant asked for: an AI agent running a user interview. It asks what the consultant's clients report as frictions
with AI agents, and what the consultant has met themselves. In the same thread it answers the consultant's questions
about what the-dyad-system can do for those clients. One thread per consultant (d-work #18).

It shares `user-research.md`'s container and `friction-chat.md`'s grading by reference and copies neither. Planning
interviews for the consultant's clients, and interviewing those clients, are deferred (#18, revision 2).

## Trigger
The operator names a consultant who asked for the demo, in a row whose plan holds the first email as it will be sent
and states the reply mandate: its ceiling of emails per thread, and what is held for the operator. Nothing is sent
before that plan-`Y`.

## What never enters the repository
Everything `friction-chat.md` lists, and also the consultant's firm, their clients, anything said about a client, and
anything the operator shares to set the demo up, such as a message screenshot (recorded only as withheld). The
consultant is `[participant]` and has a participant id, made by the existing ops script
(`workstation-corpus/ops/11-h1-participant-id.sh`, run by the operator).

## Who runs it
Wren drafts and sends from the operator's account, as the row's mandate allows. Every email is signed
`Wren (AI), writing on behalf of [operator name]`, so it never reads as the operator writing. Anything outside the
mandate is held and asked of the operator in the home's chat first, under the hold-and-ask rule.

## The container, by reference
- From `user-research.md`: consent, eligibility (`dmc:participant-eligibility`), the participant id, the watch, the
  thread as state, and how a reply's parts are read (`dmc:reply-reading`).
- From `friction-chat.md`: the evidence grades (`dmc:evidence-grade`) and the email check (`scripts/chat.py check`).
- A consultant's own experience can be offered for keeping. What their clients reported is second-hand, and
  confidential detail about a client is not kept (`dmc:observation-grade`). The first email says so.
- What is kept about the consultant: `dmc:participant-context`.

## Capability questions
When the consultant asks what the-dyad-system can do, the answer is graded by `dmc:capability-claim`. Three things
recur, and must be said right:
- every capability cites a file of the public `The-Dyad-Practice-Commons/the-dyad-system` repository that shows it;
  the private repository is never named;
- the-dyad-system's kernel names "Claude Code, or another CLI inferencing agent" (its Rule-14), but it has run only on
  Claude: any other agent is untested;
- Hong Kong is not a region Anthropic's supported-regions policy lists, so Claude, and the-dyad-system on Claude, cannot
  be used there. The answer states the fact and its source, and suggests no way around it.

## Steps
1. The operator confirms the consultant is an adult acting for themselves (`dmc:participant-eligibility`), and runs the
   ops script for the participant id. Only the id enters the repository.
2. The first email is drafted from the template below, passes `chat.py check --first` against the canon at the pin, and
   is sent from the operator's account. A consultant whose address another person passed on gets this one email,
   which asks their own yes: silence ends it, and the address is deleted.
3. The watch checks the mailbox for a reply on the row's schedule.
4. A reply is read part by part (`dmc:reply-reading`). A stop ends the thread at once (`dmc:consent`).
5. Interview answers are graded (`dmc:observation-grade`). The consultant's own experience is offered as a note, kept
   on its own yes.
6. Capability questions are answered by `dmc:capability-claim`. Its not-ours outcome is held for the operator.
7. Every email passes `chat.py check`, stays within the row's ceiling, adds no recipient and no attachment.
8. The thread ends on a stop, silence after the watch's last check, or the ceiling. The end email lists any notes kept.
9. The row's Done lists each email by date and check result, never its content.

## Tone
As `friction-chat.md`'s: plain, short, warm, never selling. Wren does not sell the-dyad-system or the operator. It
shows what the repository shows.

## Judgements
| judgement | record | applied at |
|---|---|---|
| how a claim about the-dyad-system may be made | `dmc:capability-claim` | step 6 |
| who may be interviewed | `dmc:participant-eligibility` | step 1 |
| consent and stopping | `dmc:consent` | steps 2, 4 |
| how a reply's parts are read | `dmc:reply-reading` | step 4 |
| whether what the consultant brings can be kept | `dmc:observation-grade` | step 5 |
| how strongly a canon claim may be stated | `dmc:evidence-grade` | steps 5, 7 |
| what is kept about the consultant | `dmc:participant-context` | step 5 |

## Questions
- Does the consultant find the demo convincing as a way to interview their own clients? It is asked once, in plain words,
  near the end.
- Which capability questions recur? Read from the threads, and fed to `evolve.md`.

## Evidence
- `tests/test_chat.py` replays the example exchanges (`tests/fixtures/chat/consultant-*.json`) with `chat.py run`.
- The row that runs a demo lists every email by date and check result in its Done evidence.

## Example exchanges
Made up; "Jordan" is not a real person, and nothing in them is from any real email.
- `consultant-interview.json`: the opening, then a client report kept as second-hand, then a client's details refused
  as confidential.
- `consultant-capability.json`: what the-dyad-system does, from the public repository with paths; another agent than
  Claude, untested; the Hong Kong question, unavailable, with no workaround; and a pricing question, held for the
  operator.

## The first email template (`[operator name]` filled in at sending)
> Hello,
>
> I'm Wren, an AI agent writing from [operator name]'s account on their behalf. This email is the demonstration you
> asked for: an agent running a user interview with you, by email.
>
> I'll ask about the frictions your clients report with AI agents, and about your own. Ask me anything about what the
> Dyad System can do, and I'll answer from its public repository, saying how sure each answer is.
>
> This is not therapy and not business advice. Nothing you write is kept unless you say yes to one plain sentence at a
> time. Please leave out your clients' names and details.
>
> To start: what is the AI-agent problem your clients mention most?
>
> Why I ask: it shows you how an agent draws out a story, and it tells us which part of our map to show you.
>
> Stop anytime: reply "stop" and that is the end of it.
>
> Wren (AI), writing on behalf of [operator name]
