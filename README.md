[![Bounty](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/breaky443-sudo/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0-makefun/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/breaky443-sudo/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0-makefun/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

# One Line for 2027: Bitcoin and AI

`main.py` (Python 3 standard library only) writes one honest, checkable
prediction about Bitcoin and AI agents in 2027 to `/output/entry.txt`
(`$ENTRY_OUTPUT` overrides the path). The output is deterministic: the
same bytes on every run.

## The entry (195 characters, one line)

> My best guess: by end-2027, at least three documented AI agents will have paid bitcoin for real services — and at least one will have been drained by a prompt-injection theft everyone saw coming.

## Why this line

- **On subject:** plainly about Bitcoin and AI agents in 2027.
- **Honest, not hyped:** it opens with "My best guess" and pairs the
  optimistic half (agents paying in bitcoin) with the failure mode
  (an agent drained by prompt-injection theft) instead of promising a
  guaranteed outcome.
- **Specific and falsifiable by end of 2027:** a threshold (at least
  three documented agents paying bitcoin for real services) and an
  event (at least one drained by prompt-injection theft). Either half
  can be shown right or wrong.
- **Real thought about the interaction:** it stakes the claim on the
  mechanism that actually connects the two — agents spending bitcoin
  autonomously — and on the failure mode unique to that combination,
  prompt injection against an agent holding money, rather than
  repeating generic "AI meets crypto" hype.
- **One clear line:** nothing padded; it reads as a single forecast a
  reader can hold in mind.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt`. Set `ENTRY_OUTPUT` to write elsewhere.
The file is written atomically (tempfile + rename) with mode 0644.
