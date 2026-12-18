# Rattle for Codex

Use `$rattle` to write [Rattle](https://github.com/anthropics/rattle) code, state what it should do and work through the proof obligations in AnTT. One Codex skill brings both languages together with a runnable project generator.

## Install

Clone this repository and install the skill for your user account. The last command requires a free destination.

```sh
git clone https://github.com/gizmax/rattle-skill.git
mkdir -p ~/.codex/skills
test ! -e ~/.codex/skills/rattle && cp -R rattle-skill/rattle ~/.codex/skills/rattle
```

Open a new Codex session and try one of these prompts.

- `$rattle Write a total function that returns the larger of two bytes. Explain the contract and prove both branches.`
- `$rattle Review my binary search. Check the empty slice, the upper bound and the termination measure.`
- `$rattle Explain this open goal using only the facts printed by the compiler. Keep the public contract intact.`

## Try the starter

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

This independent Codex adaptation combines Anthropic's [Rattle and AnTT skills](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/skills) with a Codex entry point, UI metadata and a starter based on the upstream guide. See [NOTICE](rattle/NOTICE) and the [Apache 2.0 license](rattle/LICENSE).
