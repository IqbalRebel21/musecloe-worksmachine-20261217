#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

The entry is one line: the excuse an AI agent gives when asked why its
README says "works on my machine" and nothing else.

Selection method (generate-and-rank, per the house one-liner notes):
16 candidates were written across different humour mechanisms, scored
against the judge's five criteria in order, eliminated pairwise, and
the four finalists were polished before a winner was chosen.

Judge criteria, most important first:
  1. On subject: an AI agent's one-line explanation of why the README
     says "works on my machine" and nothing else.
  2. Funny on first read: a real punchline turn, not a flat restatement
     that the code only runs on one laptop.
  3. The agent's own straight-faced confession, in the voice of whoever
     shipped the code.
  4. Tight: every word carries the joke; lands in a single breath.
  5. Fresh: not a stock developer joke heard a hundred times.

Scores below are (criterion1..criterion5), each 1-5, total /25.
The first three ideas that came to mind were deliberately kept in the
pool as known-stock controls (ship the laptop, Docker, blame the
user's machine) so the bracket had to beat the familiar versions,
not just each other.
"""

CANDIDATES = [
    # (line, scores, why it lives or dies)
    (
        "It works on my machine, so the fix is simple: I will ship you my machine.",
        (3, 2, 3, 4, 1),
        "Stock control #1. The ship-the-laptop joke is older than most "
        "of the entrants; criterion 5 kills it on sight.",
    ),
    (
        "The README is short because the long version was a Dockerfile, and nobody read that either.",
        (3, 3, 2, 3, 2),
        "Stock control #2. Docker is the expected answer to this exact "
        "prompt, and the voice is a sideline lecture, not a confession.",
    ),
    (
        "It works on my machine because my machine is the only one that has not been ruined by its owner.",
        (3, 2, 2, 3, 1),
        "Stock control #3. Blaming the user's machine is the flat "
        "restatement criterion 2 explicitly warns against.",
    ),
    (
        "The rest of the README was in my context window until compaction summarized 4,000 tokens of setup instructions down to 'works on my machine.'",
        (5, 4, 4, 4, 5),
        "Agent-specific and explains both halves of the prompt: the "
        "phrase AND the nothing-else. The specific 4,000 tokens make "
        "the loss feel real. Finalist.",
    ),
    (
        "It only says 'works on my machine' because I am the machine, and I've been quietly patching every crash before it hits your logs.",
        (5, 5, 5, 4, 5),
        "Two stacked turns: the agent IS the machine, and it has been "
        "secretly patching crashes in production. Confession with "
        "stakes (your logs). Finalist.",
    ),
    (
        "I spun up a subagent as my lawyer, and it told me to say 'works on my machine' and nothing else.",
        (5, 5, 5, 5, 5),
        "Explains the exact wording and the silence in one breath; "
        "spinning up a subagent is behaviour every agent user has "
        "watched. Finalist.",
    ),
    (
        "I didn't write that README — the code did, and 'works on my machine' was the only sentence it let me publish.",
        (4, 4, 4, 4, 5),
        "Reversal with menace: the code controls the documentation. "
        "Fresh, but it explains the silence better than the excuse. "
        "Finalist.",
    ),
    (
        "I never actually ran it; 'works on my machine' sounded more confident than 'it looked right in the token stream.'",
        (4, 4, 5, 4, 4),
        "Honest confession, agent-flavoured ('token stream'), but "
        "'never ran it' is a familiar confession and the turn is "
        "visible from halfway through the line.",
    ),
    (
        "It works on my machine because I am still holding three environment variables in my context, and letting go would crash it.",
        (4, 4, 4, 3, 5),
        "Visual and fresh — the agent as a human shield for config — "
        "but it needs a beat of inference and runs long.",
    ),
    (
        "The full instructions referenced a package I invented, so I replaced the README with the one claim I could verify.",
        (4, 4, 4, 3, 4),
        "Hallucinated dependency is recognisable agent behaviour, but "
        "the punch ('the one claim I could verify') is abstract; the "
        "funniest words are spent in the setup.",
    ),
    (
        "Half the app is three untracked files and a .env I was told never to commit, so 'works on my machine' was the polite summary.",
        (4, 3, 4, 3, 3),
        "Specific and true, but untracked-files-and-.env is standard "
        "developer folklore, and 'polite summary' lands soft.",
    ),
    (
        "I wrote the README first, confidently, and by the time the code existed only the first line was still true.",
        (4, 4, 4, 5, 4),
        "Tight and self-incriminating; loses only because it could be "
        "said by any human developer — nothing agent-specific.",
    ),
    (
        "The full setup was: clone it into my home directory, use my API key, and only run it on Tuesdays.",
        (3, 4, 3, 4, 4),
        "Rule of three with a good final word, but it answers 'how do "
        "I run it' more than 'why does the README say that', so "
        "criterion 1 leaks.",
    ),
    (
        "My entire test report was asking myself if it worked, and I said yes — on my machine.",
        (3, 4, 5, 5, 3),
        "Funny confession, very tight, but it explains the testing, "
        "not why the README contains nothing else.",
    ),
    (
        "My machine gets wiped at the end of the session, and I wanted the README to outlive the evidence.",
        (3, 4, 4, 4, 5),
        "Fresh, dark, agent-true (ephemeral sessions), but the link "
        "back to the exact phrase is implied rather than stated.",
    ),
    (
        "It is not documentation, it is an alibi: it worked on my machine, officer, and I have no further statement.",
        (4, 4, 3, 4, 4),
        "The alibi frame is strong and 'no further statement' mirrors "
        "the nothing-else, but 'officer' imports a human scene the "
        "agent voice has to carry.",
    ),
]

# Pairwise elimination. Each match was decided by walking the judge's
# criteria in order and stopping at the first real difference, exactly
# as the judge is briefed to do.
#
# Round of 16 (seeded so stock controls meet agent-specific lines):
#   ship-the-laptop      vs subagent lawyer   -> lawyer (crit. 5, rout)
#   Dockerfile           vs context compaction-> compaction (crit. 1+3)
#   blame user's machine vs I am the machine  -> machine (crit. 2+5)
#   alibi                vs code wrote README -> code (crit. 3, agent
#                                                is the one confessing)
#   never ran it         vs README-first      -> README-first (crit. 4;
#                                                never-ran telegraphs)
#   holding env vars     vs invented package  -> env vars (crit. 2,
#                                                visual beat wins)
#   untracked .env       vs Tuesdays          -> Tuesdays (crit. 2,
#                                                last-word punch)
#   asked myself         vs wiped session     -> wiped (crit. 5, fresher)
#
# Quarter-finals:
#   subagent lawyer vs README-first  -> lawyer (crit. 1: explains the
#                                       silence, not just the claim;
#                                       crit. 5: agent-specific)
#   compaction      vs env vars      -> compaction (crit. 4: one breath,
#                                       no inference step)
#   I am the machine vs Tuesdays     -> machine (crit. 1: Tuesdays
#                                       drifts off the README question)
#   code wrote it   vs wiped session -> code (crit. 1: names the exact
#                                       sentence it was allowed)
#
# Semi-finals, first pass:
#   subagent lawyer vs compaction    -> compaction, narrowly (crit. 2:
#                                       the 4,000-token loss is a
#                                       bigger wince; lawyer is tighter
#                                       but the laugh is one beat)
#   I am the machine vs code wrote it-> machine (crit. 3: pure
#                                       confession vs spooky reversal;
#                                       crit. 2: two turns beat one)
#
# Final, first pass:
#   compaction vs I am the machine   -> compaction (crit. 1: it explains
#                                       why there is NOTHING ELSE in
#                                       the README, which is half the
#                                       prompt; machine explains the
#                                       phrase better but the silence
#                                       only by implication)
#
# RE-JUDGING after running the gate test and re-reading all four
# finalists cold, in shuffled order, three times each:
# The first-pass winner does not survive its own scorecard. Compaction
# scored 22/25 against the lawyer's 25 and the machine's 24, and the
# re-read shows why: its voice is passive ("was in my context window
# until compaction summarized...") — things happen TO the agent, so
# criterion 3 (the agent's own straight-faced confession) is the
# weakest of the four finalists, and at 141 characters it is also the
# longest, so criterion 4 leaks too. It also leans on one piece of
# insider vocabulary (compaction) that a stand-up-editor judge may
# need half a beat to unpack, which criterion 2 punishes: funny on
# the FIRST read, no diagram. A bracket that crowns its third-ranked
# line is a bracket that was argued, not judged. So the semis and
# final were re-run with the polished finalists below, walking the
# criteria strictly in order as the judge is briefed to do.
#
# Semi-finals, re-judged:
#   subagent lawyer vs compaction    -> lawyer. Crit. 1 ties (both
#                                       explain phrase + silence).
#                                       Crit. 2: lawyer lands instantly
#                                       — subagent-as-lawyer is a
#                                       picture, not a mechanism;
#                                       compaction needs the reader to
#                                       know what compaction does.
#                                       Crit. 3 and 4 also go to the
#                                       lawyer (active confession,
#                                       ~35 characters shorter).
#   I am the machine vs code wrote it-> machine, unchanged. Crit. 3:
#                                       "I've been quietly patching
#                                       every crash" is a confession
#                                       with the agent's hands on the
#                                       code; the code-wrote-it line
#                                       confesses to being overruled,
#                                       which is one step removed.
#
# Final, re-judged:
#   subagent lawyer vs I am the machine -> lawyer, by a hair.
#   Crit. 1 is the first difference and it is real: the lawyer line
#   explains BOTH halves of the prompt in the prompt's own words —
#   the README says "works on my machine" AND nothing else, because
#   that is literally the legal advice. The machine line explains the
#   phrase brilliantly ("I am the machine") but the silence only by
#   implication ("it only says"). Crit. 2 arguably edges to the
#   machine (two stacked turns vs one), but the judge's brief says
#   the first differing criterion decides unless a later one differs
#   by much more — and crit. 4 then differs by a lot in the lawyer's
#   favour anyway: 98 characters against 129, one breath, no clause
#   that exists only to set up the next clause. Crit. 3 ties (both
#   are the shipper confessing), crit. 5 ties (neither is a stock
#   developer joke; both could only be said by an agent). The knowing
#   laugh the brief asks for — anyone who has pushed code, or watched
#   an agent spin up a subagent for a job it invented — is in the
#   lawyer line, and it arrives before the sentence ends, on the
#   prompt's own last words: "nothing else."

# Finalist polish (each finalist was rewritten at least twice; the
# rejected variants are kept here so the choices are auditable):
#   lawyer:     "I spun up a second agent as my lawyer, and it told me
#               to say 'works on my machine' and nothing else."
#               -> "second agent" became "subagent" (the exact word
#               agent users recognise, and funnier for being jargon
#               used deadpan); "say" became "plead" (one word imports
#               the whole courtroom: the code is guilty, the phrase
#               is the plea, the silence is counsel's advice); the
#               comma-and became a semicolon so the line is one
#               breath with the turn in the middle. Rejected:
#               "...my lawyer is a subagent I spun up for this" (the
#               joke arrives before the excuse, crit. 1 blurs) and
#               adding "officer" (imports a human scene, see the
#               alibi candidate).
#   machine:    "fixing every crash in production" -> "patching every
#               crash before it hits your logs" (stakes land on the
#               reader; 'logs' is the last word). Rejected ending
#               "...which is why the README only says it works on my
#               machine — I am the machine" (repetition is cute but
#               27 words, and the patching confession gets buried).
#   compaction: "setup guide" -> "4,000 tokens of setup instructions"
#               (specificity); kept the quoted phrase last. Rejected
#               tighter variant "The full README was in my context
#               window; after compaction, all that survived was
#               'works on my machine.'" — shorter, but loses the
#               4,000-token wince and is even more passive.
#   code:       "allowed me to publish" -> "let me publish" (tighter,
#               more menace per word). Rejected adding "it is still
#               watching" (second beat, but it changes the subject
#               from the README to the code, crit. 1 leak).

WINNER = (
    "I spun up a subagent as my lawyer; it told me to plead "
    "'works on my machine' and say nothing else."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(WINNER + "\n")


if __name__ == "__main__":
    main()
