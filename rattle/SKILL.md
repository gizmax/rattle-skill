---
name: rattle
description: Write, port, review and debug Anthropic Rattle programs (.rt), AnTT contracts and proofs, loop invariants and Bazel verification targets. Use for the Rattle language and its Rust dialect.
---

# Rattle and AnTT

If the workspace is unavailable, work from supplied files and diagnostics. Ask only for missing context needed for the claim. Label any unexecuted checks.

Locate the crate's BUILD.bazel, enclosing MODULE.bazel and any local Rattle override. Paths beginning with rattle/ or antt/ in the references assume the [upstream checkout](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56). Prefer the project's revision and diagnostics when versions differ.

## Choose a starting point

- For source or proof edits, read [Rattle](references/rattle.md) and [AnTT](references/antt.md). The worked sift library covers filtering and search. Consult the checkout's rattle/docs/GUIDE.md for language semantics.
- For a new standalone demo, run `python3 SKILL_DIR/scripts/starter.py DEST UPSTREAM` with the installed skill directory and the root containing rattle/ and antt/. This creates a fresh Bazel module with a maximum function, a mathematical specification and a proof by cases. Adapt all three together. In an existing module follow adjacent targets instead.
- For a failing check, match the first diagnostic against [common errors](references/errors.md). Look up [library lemmas](references/lemmas.md) before adding one. For optimization or multi-crate work, read [large programs](references/large.md) and keep the original specification stable.

## Make the claim precise

Separate the property requested from memory safety, freedom from panic and termination. Inspect the dialect, crate attributes and effect annotations. In plain Rattle, arithmetic and indexing can generate proof obligations. In the Rust dialect they may panic. A postcondition alone says what happens on return. Use `#[total]` for terminating, panic-free computation under Rattle's assumptions. Keep blocking I/O outside that core.

Write executable logic in src/, mathematical definitions in specs/Lib.antt and evidence in proofs/. Clauses see mathematical models. Use `xs.now` for shared references and `v.old`, `v.new` for mutable ones. For loops, track processed and remaining data, preserved bounds and a decreasing measure where required. Check empty inputs, boundary indices and integer limits against the claim.

## Check the result

Use trusted inputs and caches only. This research preview has known soundness gaps. The compiler requires x86-64 Linux with AVX2. Check for bazel and rattle/build/rattle before attempting execution. Follow [upstream setup](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/README.md) if needed. A bootstrap takes hours. On unsupported hosts, provide a source review and exact pending commands.

From the Bazel module root, substitute the actual target.

1. Iterate with `bazel run //PACKAGE:NAME.dev`, optionally adding `-- --only PREFIX`. Copy generated names from diagnostics. If a counterexample is real, repair the implementation. If facts are missing, trace the callee contract or loop invariant.
2. Run `bazel build //PACKAGE:NAME` without filters. Check the rule and output for disabled proofs, excluded modules, axioms and foreign calls. Never silently change the contract or bypass verification to pass.
3. Run applicable test targets separately. Report the exact target, properties checked, remaining assumptions and any open goals. Distinguish tests, incremental diagnostics and a successful proof-enabled build. For security claims review rattle/docs/THREAT_MODEL.md.
