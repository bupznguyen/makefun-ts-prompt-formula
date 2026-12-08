# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/bupznguyen/makefun-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/bupznguyen/makefun-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula to hand an AI coding agent so it ships a clean,
zero-bug TypeScript app in one shot. Built for the
[One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
competition on [make.fun](https://make.fun).

## What it does

`main.py` (stdlib only) writes the prompt formula to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## Run it

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` is written.

## The formula

> You are a senior TypeScript engineer building {APP} in one pass. Rules:
> strict mode on, no any, no @ts-ignore, no implicit any; every function
> has an explicit return type; errors handled with Result types, never a
> silent catch; every feature ships failing-test first, then code, then
> green test; run tsc --noEmit, eslint, and the full test suite before
> calling anything done, and fix every error, no workarounds. Structure:
> src/ with one concern per file, no file over 200 lines, no circular
> imports. Verify: paste the full build and test output as proof, list
> every file changed, and state what you did NOT do. If a requirement is
> ambiguous, pick the simplest interpretation, note it, and keep shipping.

## License

MIT — see [LICENSE](LICENSE).
