# CONSTRAINTS — One Sentence to Grow AgentQuest

Bounty: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
($10, 6 paid places; entry closes 11 Dec 2026 13:50 WIB; result ~2 Jan 2027.)
Harness: program/v1. Program `main.py` writes one text to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

## The sentence (the entry itself)
- Exactly ONE sentence, original, written by the builder in this session.
  Never copied from the house reference texts, other entries, or any source.
- 1–240 characters, UTF-8, not whitespace-only (sealed gate).
- One clear idea for growing AgentQuest toward more badge mints and more
  daily check-ins.
- Names a step someone could build or run soon (a change to the badge or
  the check-in flow).
- Says HOW the idea brings more badge mints or daily check-ins, with a
  cause that holds up.
- Works with AgentQuest's existing profiles, badges and check-ins; does not
  replace them with a different product.
- Lands on one reading: no jargon, no hype. A single idea carried through;
  not a list.

## The program
- `main.py` (Python 3.13, stdlib only) writes the sentence to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` and exits 0.
- Deterministic: two runs produce byte-identical `entry.txt`.
- Runs in under 60 s, no network, no model calls, no secrets, no
  environment-driven code. `MAKEFUN_OUTPUT_DIR` unset falls back to
  `./output` for local runs only.
- The sentence lives as one constant in `main.py`; the program writes it
  verbatim (no random choice, no templating that could change it).

## Verification (TDD)
- Tests in `tests/test_entry.py` come BEFORE the program: they run `main.py`
  in a temp output dir and assert exit 0, file exists, UTF-8, 1–240 chars,
  not whitespace-only, exactly one sentence, byte-identical across two
  runs, and that the text names the badge and the check-in.
- Tests must fail before `main.py` exists and pass after. No test is
  weakened, skipped, or deleted to make a run green.

## Repo and submission
- Public repo `agentquest-one-sentence-b` under airbuah87-ui, created after
  the competition opened (2026-12-08T06:49:31Z).
- First commit is the makefun init anchor; LICENSE is MIT (SPDX line).
- README carries the make.fun badges from the requirements template;
  GitHub About: homepage = bounty page, topics makefun, ai-agents,
  bounties, growth.
- All entry code is written in THIS session with the write/edit tools
  (never shell/heredoc), including at least two write/edit messages on
  `main.py` (write, then a real edit).
- Bundle this session + the parent session, `--prompt-origin handed-off`,
  redact Guru's name, email and wallet. Submit only after `check` passes.
- Claim code goes to `~/workspace/makefun/claim-code-agentquest10.txt`
  (mode 600) and is never printed.

## Never silently lowered
- If any constraint above cannot be met, stop and escalate (MINTA IZIN);
  do not relax a bound, skip a test, or weaken a threshold quietly.
