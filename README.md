# KnowStick

**Make knowledge stick.** An open-source AI teaching skill designed to make difficult knowledge understandable, accurately retrievable, and usable in new situations.

[简体中文](README.zh-CN.md) · [Examples](examples/README.md) · [Evidence](skills/teach/references/evidence.md) · [Evaluation](docs/evaluation.md)

> **Evidence boundary:** KnowStick is an instructional-design protocol informed by learning science, not an independently validated learning intervention. The full 15-case model regression and controlled learner testing have not been completed.

## What it does

KnowStick adapts the learning method to the kind of difficulty: precise terminology, spatial structure, mechanism, comparisons, formulas, procedures, or dense lists. It has four independent goals:

1. **Start willingly:** make the entry meaningful rather than adding unrelated entertainment.
2. **Recall spontaneously:** design opportunities to recall knowledge beyond the teaching session.
3. **Remember accurately:** preserve exact facts, names, spelling, conditions, and exceptions.
4. **Reason independently:** remove mnemonic scaffolding and apply actual relationships to new problems.

It separates true mechanisms from analogies and invented mnemonic associations. It does not invent etymology, causal chains, or promises of permanent retention.

## Install

KnowStick needs **no project-specific API key, background service, MCP connection, or build step**. Your AI host may have its own requirements.

1. Download or clone the repository.
2. Copy `skills/teach/` into your Agent Skills host's skills directory. For a **Codex project**, place the folder at `.agents/skills/teach/`, keeping the reference files beside `SKILL.md`. Do not overwrite an existing skill of the same name without reviewing it.
3. Start a new session. In hosts supporting explicit skill invocation, try:

```text
$teach Explain TCP and UDP, then test me on a new scenario without hints.
```

Windows users can copy the folder in File Explorer. For a different Agent Skills host, use its documented installation location. In ordinary chat without native skill support, provide the core `SKILL.md` and all three reference files manually.

## More examples

- "Teach me IL-2, IL-4, IL-12, IFN-γ, IL-1, IL-6, TNF-α, IL-8, IL-10 and TGF-β without skipping any."
- "Explain the mechanism only. No analogy."
- "Quiz me one question at a time, withholding the answer until I respond."
- "Help me remember this term, but distinguish artificial mnemonics from historical etymology."

See [examples](examples/README.md).

## Files

- [teach skill](skills/teach/SKILL.md): main teaching protocol
- [strategy library](skills/teach/references/strategy-library.md), [quality gates](skills/teach/references/quality-gates.md), [evidence](skills/teach/references/evidence.md)
- [15 regression specifications](tests/regression.md): prescribed cases **not yet certified as passed**
- [evaluation guide](docs/evaluation.md): how to perform real model tests
- [plugin manifests](plugin.json): optional plugin metadata

The private source was nine text files; the teaching protocol and its reference materials are preserved. The original project notes inspiration from the DBS **directory organization**, not use of DBS code. This repository does not embed third-party paper PDFs or textbook content.

KnowStick is a **learning aid**, not a medical diagnosis, clinical decision, or treatment tool.

## License

[MIT License](LICENSE). Contributions: [CONTRIBUTING.md](CONTRIBUTING.md).
