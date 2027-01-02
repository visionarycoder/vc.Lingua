---
title: Agent consumption
description: Configure and use the Lingua entry point in supported agent harnesses.
document-type: guide
repository: vc.Lingua
tags: [lingua, agents]
updated: "2027-01-02"
---

# Agent consumption

Read [AGENTS.md](../AGENTS.md) when working in this repository or consuming an adopted revision. In a consuming repository, resolve its selected vc.Lingua revision and open the instructions there. Startup hooks run in a vc.Lingua workspace. A separate workspace can use the same guidance by linking to the adopted copy of `AGENTS.md`.

| Harness | Discovery |
|---|---|
| Codex | [SessionStart configuration](../.codex/hooks.json) loads a short excerpt from `AGENTS.md` on startup, resume, and compaction. Codex can also read the root `AGENTS.md`. |
| Hermes Agent | Supply the adopted AGENTS.md and work reference through the managed session instructions. Recover the durable host binding after a reset. No startup hook is assumed. |
| Claude Code | [CLAUDE.md](../CLAUDE.md) imports the instructions. The [SessionStart configuration](../.claude/settings.json) loads the startup excerpt. |
| Gemini CLI | [GEMINI.md](../GEMINI.md) imports the instructions. The [SessionStart configuration](../.gemini/settings.json) loads the excerpt. |
| GitHub Copilot | [Repository instructions](../.github/copilot-instructions.md) point to the canonical `AGENTS.md`. The [sessionStart hook](../.github/hooks/lingua.json) adds the same startup excerpt in Copilot CLI, cloud agent, and VS Code sessions that use the Copilot harness. |
| OpenCode | Open the repository as the workspace. OpenCode discovers the root `AGENTS.md` through its native instruction loader. |

The executable hooks require `python` on the harness path, or `python3` for Copilot on Unix. Copilot's command runs from the repository root and reads the startup guidance from that checkout. Codex also uses Git to locate the repository root. Follow the harness's normal project trust and hook approval flow. If hooks are unavailable, read `AGENTS.md` directly. Project hooks only read and return a small instruction excerpt.

From the repository root, inspect what the hooks read.

```powershell
python tools/agent_entry.py --text
```

The entry point guides discovery. Use the [reference parser and structural validator](../tests/README.md) when checking messages and the package itself. Consuming runtimes validate live artifacts and enforce policy. [Semantic validation](semantic-validation.md)

## Code reuse sessions

For Codex, Hermes Agent, GitHub Copilot, Claude Code and OpenCode, follow the [common protocol](code-reuse-protocol.md) and [per-harness handoff cases](code-reuse-conformance.md). Load the [contract table](../ontology/software/contracts/code-reuse-v1.yaml) and guides from the full adopted repository at the same commit. A grammar and lexicon export alone does not contain these contracts. Require separate evidence for each deployed harness mode.

## Harness references

- [Codex hooks](https://learn.chatgpt.com/docs/hooks)
- [Claude Code hooks](https://code.claude.com/docs/en/hooks)
- [Gemini CLI hooks](https://geminicli.com/docs/hooks/)
- [GitHub Copilot hook configuration and supported events](https://docs.github.com/en/copilot/reference/hooks-reference)
- [VS Code Copilot hooks](https://code.visualstudio.com/docs/agent-customization/hooks)
- [OpenCode instructions](https://opencode.ai/docs/instructions/)

---

[Documentation index](index.md) · [Table of contents](toc.md)
