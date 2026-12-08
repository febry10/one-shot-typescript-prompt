"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in one shot, to
/output/entry.txt (UTF-8, 1-1000 characters).

The formula: sets the agent's role, spells out concrete engineering
constraints (strict typing with no escape hatches, explicit error
handling, tests, a clean build + lint gate), says how the agent
verifies its own work and what proof it must show before calling the
app shipped, and stays adaptable across projects through
placeholders ([APP], [STACK], [feature].test.ts) and short variants.
"""

import os

ENTRY = """You are a senior TypeScript engineer. Build [APP] with [STACK] in one pass — complete, working, no TODOs, stubs, or placeholders.
CONSTRAINTS (non-negotiable): strict mode on; no `any`, `as`, `unknown` casts, `// @ts-ignore`, or non-null assertions — type every value and narrow with guards. Handle every error explicitly: no silent catch, no unhandled promise; every failure returns a typed Result or throws a named error. Test every public function and edge case; test files: [feature].test.ts.
DECIDE: if a requirement is ambiguous, pick the simplest interpretation and note it. Add no dependency without naming why.
VERIFY (before calling it shipped): run `tsc --noEmit`, `npm run lint`, `npm test`, `npm run build` — all must pass with zero warnings. Then run the app end-to-end.
PROOF: paste the full output of each gate, the test count, and a 3-step manual smoke test. A failing gate means fix it and re-run all four.
Variants: skip TESTS for a spike; add [PERF BUDGET] for production."""


def main() -> None:
    # Self-check gate (entry.txt must be UTF-8, 1-1000 chars, not blank).
    assert ENTRY and ENTRY.strip(), "entry must not be blank"
    # Report the actual length on failure so a near-limit entry is easy to trim.
    assert 1 <= len(ENTRY) <= 1000, (
        f"entry must be 1-1000 characters, got {len(ENTRY)}"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        content = f.read()
    assert content.strip() == ENTRY, "entry.txt round-trip mismatch"
    assert 1 <= len(content) <= 1000, "entry.txt must be 1-1000 characters"


if __name__ == "__main__":
    main()
