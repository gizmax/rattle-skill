# Rattle for Codex and Claude

Write [Rattle](https://github.com/anthropics/rattle) code, specify its behavior and work through AnTT proof obligations. Both assistants use the same [skill](rattle/SKILL.md), reference guides and project generator.

| Assistant | How to start |
| --- | --- |
| Codex | `$rattle` |
| Claude Code | `/rattle` |
| Claude.ai | [Download rattle.zip](https://github.com/gizmax/rattle-skill/releases/latest/download/rattle.zip), upload it as a custom skill and enable it. Ask Claude to use Rattle. |

## Apple Silicon

Use the optional [rattle-macos launcher](MACOS.md) to work with the upstream Linux compiler through Apple container and Rosetta. The launcher lives outside the skill ZIP.

## Install locally

Clone once and run the lines for your assistant. Each copy skips an existing installation.

```sh
git clone https://github.com/gizmax/rattle-skill.git

# Claude Code
mkdir -p ~/.claude/skills
test ! -e ~/.claude/skills/rattle && cp -R rattle-skill/rattle ~/.claude/skills/rattle

# Codex
mkdir -p ~/.codex/skills
test ! -e ~/.codex/skills/rattle && cp -R rattle-skill/rattle ~/.codex/skills/rattle
```

For Claude.ai, use the release asset linked above. GitHub's automatic source archive contains the entire repository. See the [custom skills guide](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) and [Claude Code documentation](https://code.claude.com/docs/en/skills).

## Example prompts

- `/rattle Write a total function that returns the larger of two bytes. Explain the contract and prove both branches.`
- `$rattle Review my binary search. Check the empty slice, the upper bound and the termination measure.`
- `Use the Rattle skill to explain this open goal using only the facts printed by the compiler. Keep the public contract intact.`

## Try the starter

For Claude Code, substitute `~/.claude/skills` for `~/.codex/skills` below.

With Python 3.9+ and a local checkout of anthropics/rattle, generate a small standalone Bazel module. Replace the final argument with the directory containing both rattle/ and antt/.

```sh
python3 ~/.codex/skills/rattle/scripts/starter.py maximum-demo /path/to/anthropics/rattle
cd maximum-demo
```

Compare the branch in `src/lib.rt` with the mathematical definition in `specs/Lib.antt`. The proof in `proofs/Lib.antt` splits on that branch. The generator writes an absolute local path in MODULE.bazel. Adjust it before sharing the demo or moving the checkout.

On x86-64 Linux with AVX2, follow the [compiler setup](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle#building-from-source) first. The skill does not install Bazel or the compiler.

```sh
bazel run //:maximum.dev   # Inspect open goals while editing
bazel build //:maximum     # Check the whole target
```

Rattle is an unaudited research preview. Use trusted code and caches only. Read the [threat model](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md) before interpreting a successful check.

## Sources

This independent adaptation combines Anthropic's [Rattle and AnTT skills](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/skills) with a shared entry point, UI metadata and a starter based on the upstream guide. See [NOTICE](rattle/NOTICE) and the [Apache 2.0 license](rattle/LICENSE).
