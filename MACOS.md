# Rattle on Apple Silicon

`rattle-macos` runs the [original Rattle toolchain](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle) in a persistent Ubuntu 24.04 environment using [Apple container](https://github.com/apple/container) and Rosetta. Programs target x86-64 Linux. The launcher does not emit ARM64 Mach-O files or extend Rattle's proof guarantees to Rosetta or Apple hardware.

## Quick start

Use an Apple Silicon Mac with macOS 26 or later and sufficient free RAM and disk space. Run these commands from the repository root.

```sh
brew install --formula container
mkdir -p ~/.local/bin
install -m 755 rattle-macos ~/.local/bin/rattle-macos
export PATH="$HOME/.local/bin:$PATH"
rattle-macos install
rattle-macos doctor
rattle-macos build
rattle-macos prove //tests/programs/cat
echo hello | rattle-macos run //tests/programs/cat
rattle-macos test //tests/runner/stack:stack_test
rattle-macos stop
```

The first install downloads a Linux kernel, the amd64 image, packages, a pinned upstream checkout, Bazelisk and the Rust toolchain selected by AnTT. The first build can take hours. Keep the Mac awake and connected to power. The upstream estimate of four to six hours applies to native Linux. Reserve at least 32 GiB of guest RAM for bootstrap. Set `RATTLE_CPUS` and `RATTLE_MEMORY` before creating the container to override the defaults of 12 CPUs and 48G.

For a background build, use `rattle-macos build --detach` and inspect `rattle-macos status` for progress or failure. The log lives at `/var/log/rattle-build.log` in the guest. Once status shows an active bootstrap, queue `rattle-macos smoke --detach` to build the cat target and compare its output byte for byte with its input after bootstrap. A detached launch only reports that the process started. Wait for completion before stopping the guest or running proof checks. Repeating build reuses an existing compiler.

## Working with the guest

The container is named `rattle-macos`. It has its own Linux filesystem. No host project or home directory is mounted by this launcher. Commands restart a stopped guest automatically. Removing the container discards the checkout, compiler, caches and any edits inside it.

Use `rattle-macos shell` to work in `/opt/rattle-src/rattle`. For example, copy a trusted local Bazel package into a new directory in the checkout from the Mac, then check its library target. Substitute your own package and target names.

```sh
rattle-macos doctor
COPYFILE_DISABLE=1 tar -C ./my_library -cf - BUILD.bazel src specs proofs |
  container exec -i rattle-macos bash -ec 'cd /opt/rattle-src/rattle && mkdir my_library && tar -C my_library -xf -'
rattle-macos prove //my_library:my_library
```

A successful doctor checks Linux x86-64 instruction execution. A successful build produces the compiler. Only a proof-enabled Bazel build checks the selected target. Inspect exclusions and assumptions before drawing conclusions. Use trusted code and caches only. Read the [upstream limitations](https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md).
