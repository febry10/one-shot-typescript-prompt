# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/febry10/one-shot-typescript-prompt/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/febry10/one-shot-typescript-prompt/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the make.fun competition [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351).

A reusable prompt formula a developer pastes to an AI coding agent to
ship a clean, zero-bug TypeScript app in one shot.

## The formula

`main.py` writes the formula to `/output/entry.txt` (992 characters,
within the 1–1000 gate). It covers, in order:

1. **Role + goal** — senior TypeScript engineer, one pass, complete and
   working, no TODOs, stubs, or placeholders.
2. **Constraints (non-negotiable)** — strict mode; no `any`, `as`,
   `unknown` casts, `// @ts-ignore`, or non-null assertions; every
   error handled explicitly (no silent catch, no unhandled promise;
   typed `Result` or named error); tests for every public function and
   edge case.
3. **Decide** — ambiguous requirement? Pick the simplest interpretation
   and note it; no new dependency without naming why.
4. **Verify** — `tsc --noEmit`, `npm run lint`, `npm test`,
   `npm run build` must all pass with zero warnings, then an end-to-end
   run.
5. **Proof** — full gate outputs, test count, and a 3-step manual smoke
   test before the app may be called shipped; a failing gate means fix
   and re-run all four.
6. **Variants** — placeholders `[APP]`, `[STACK]`, `[feature].test.ts`
   plus short variants (skip tests for a spike, add a `[PERF BUDGET]`)
   keep it adaptable across projects.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python standard library only, deterministic, no network.
