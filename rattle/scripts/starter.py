"""Create a standalone Rattle library without running the build."""
# Adapted from Anthropic PBC's Rattle guide and tests/outside, copyright 2026.
# SPDX-License-Identifier: Apache-2.0
import argparse
import json
from pathlib import Path

FILES = {
    "BUILD.bazel": '''load("@rattle//bazel:rules.bzl", "rattle_library")

rattle_library(name = "maximum")
''',
    "src/lib.rt": '''// Copyright 2026 Anthropic PBC. Adapted from the Rattle guide.
// SPDX-License-Identifier: Apache-2.0

#[total]
pub fn max(x: u8, y: u8) -> u8
    ensures { result ≡ specs.larger x y }
{
    if x < y { y } else { x }
}
''',
    "specs/Lib.antt": '''-- Copyright 2026 Anthropic PBC. Adapted from the Rattle guide.
-- SPDX-License-Identifier: Apache-2.0

from Prim.Native.Nat use ℕ
from native.Bool use ltb
from std.Bool use cond

abbrev pub larger : ℕ → ℕ → ℕ
larger x y = cond (ltb x y) y x
''',
    "proofs/Lib.antt": '''-- Copyright 2026 Anthropic PBC. Adapted for the maximum crate.
-- SPDX-License-Identifier: Apache-2.0

from RattleGenerated.Prelude use ThisTarget
mod proofs ⦃this_target : ThisTarget⦄ where

use Rattle.maximum.crate.needs as needs
from std.Logic use inl, inr

pub max {𝓁} : needs.max-needs {𝓁}
max = record { returns = λ known. elim known.if-x-y.branch [ inl way ↦ grind_qf | inr way ↦ grind_qf ] }
''',
    ".gitignore": "/bazel-*\n",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("upstream", type=Path, help="Root of anthropics/rattle")
    args = parser.parse_args()
    root = args.upstream.resolve() / "rattle"
    for name in ("MODULE.bazel", ".bazelversion", "bazel/rules.bzl"):
        if not (root / name).is_file():
            parser.error(f"Missing {root / name}. Pass the upstream repository root.")
    files = dict(FILES)
    files[".bazelversion"] = (root / ".bazelversion").read_text(encoding="utf-8")
    files["MODULE.bazel"] = (
        'bazel_dep(name = "rattle")\n'
        f'local_path_override(module_name = "rattle", path = {json.dumps(str(root), ensure_ascii=False)})\n'
    )
    skill = Path(__file__).resolve().parents[1]
    for name in ("LICENSE", "NOTICE"):
        files[name] = (skill / name).read_text(encoding="utf-8")
    try:
        args.destination.mkdir(parents=True)
    except FileExistsError:
        parser.error("Choose a new directory. Existing files are left untouched.")
    for name, body in files.items():
        path = args.destination / name
        path.parent.mkdir(exist_ok=True)
        with path.open("x", encoding="utf-8") as output:
            output.write(body)
    print(f"Created {args.destination}. From that directory run bazel build //:maximum")


if __name__ == "__main__":
    main()
