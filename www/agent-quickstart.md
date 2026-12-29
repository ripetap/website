# Xu Programming Language — Coding Agent Quickstart

> Concise reference for coding agents installing, writing, checking, and compiling **Xu** (`xu`, `.xu`). Xu 0.21.3 is a statically typed, zero-GC systems language with compile-time inferred ownership (no `'a` lifetime annotations), native M:N coroutines, typed channels, symbolic control flow, and self-hosted native AOT backends (no LLVM dependency).

Official site: https://xulang.org · Docs: https://xulang.org/docs/ · API: https://xulang.org/api/ · Full LLM reference: https://xulang.org/llms-full.txt

**License notice:** Xu Commercial License 1.0 (`LicenseRef-Xu-Commercial-1.0`). Personal, non-commercial learning, research, and evaluation are free; commercial, production, and AI/ML training uses require a written commercial license (EU Directive 2019/790 Art. 4(3) opt-out).

## Install (Xu 0.21.3)

- **macOS / Linux:** `curl -fsSL https://xulang.org/install.sh | bash -s -- --online --version 0.21.3 --yes`
- **Windows (PowerShell):** `& ([scriptblock]::Create((irm https://xulang.org/install.ps1))) -Online -Version "0.21.3"`
- **Homebrew:** `brew tap xu-language/tap && brew install xu`
- **Verify:** `xu --version`

## Essential CLI Commands

- `xu init <name>` — scaffold a project with `xu.xun` and `main.xu`
- `xu run main.xu` — compile and execute immediately
- `xu build main.xu -o app` — optimized native AOT binary (`--fast` / `XU_FAST_DEV=1` dev build, `-j N` parallel codegen, `--pgo <prof>`, `--tensor-fusion`)
- `xu build main.xu --target=linux-arm64 -o app_arm64` — built-in cross-compile (also `wasm32-wasi`, `x64-none`, `arm64-none`, `riscv64-none`, `x64-uefi`, `arm64-uefi`, `thumbv7em-none`, `riscv32imac-none`, `xtensa-esp32-none`)
- `xu build main.xu --profile=freestanding --target=x64-none -o kernel.elf` — bare-metal freestanding image
- `xu check main.xu --diag-format=json` — structured type, borrow & `@obligation` diagnostics (`XU001`–`XU099`, `XUW01`–`XUW99`)
- `xu introspect --jsonl [--hover L:C] [--def L:C] [--complete L:C[:PREFIX]] <file.xu>` — compiler semantic hover, definition, and completion
- `xu test test.foo.xu -v` — run `fn test_*()` suites (`@main`, no params/return)
- `xu fmt main.xu` — format source
- `xu debug main.xu` — DWARF debug build + LLDB/GDB launch
- `xu lsp` — start `xu-lsp` over stdio
- `xu cbind <dir>` — emit C headers for FFI
- `xu native` — build/pack `.xulib` native C archives
- `xu install` / `xu get <module>@<version>` — resolve `xu.xun` into `vendor/` and write `xu.lock` (replace both placeholders with a verified SemVer tag)
- `xu xacp call [--token TOK] [--raw] [--timeout MS] [--save-png FILE] PORT OP [ARGS]` — invoke `XACP/1` control endpoints

## Syntax & Anti-Hallucination Cheat Sheet

- **File header & imports:** Start entry files with `@main`. Stdlib imports use `#`: `#fmt`, `#errors`, `#strings`, `#sync`, `#io`, `#time`, `#net/http`, `#simd`, `#bytes/span`. External packages use `alias #github.com/xu-language/packages/<pkg>` (e.g. `redis #github.com/xu-language/packages/redis`).
- **No colons in declarations:** Write `fn add(a int, b int) int` and struct field `x int`, never `a: int` or `x: int`.
- **Bindings & mutability:** `x := 1` is immutable. Declare mutable bindings with `$`: `$x := 1`, then reassign with `x = 2`.
- **Control & error flow (symbolic):**
  - Return: `<< expr` (never `return expr`)
  - Throw: `>> err` (never `throw err` or bare `>>> err`)
  - Handle at call site: `val := may_fail() >>> (err) { << err }` (never `or (err)`, `try/catch`, or `if err != nil`)
  - Propagate at call site: `val := may_fail() >>>`
  - Error text: `err.msg()`
  - Loop break / continue: `<-` breaks (never `break`), `->` continues (never `continue`)
  - Process exit: `<<< code`
- **String interpolation:** Double-quoted strings interpolate `${ident}`. Bare `$` stays literal; escape with `\$`.
- **Top-of-file `const` rule:** Module `const` / `pub const` declarations must sit strictly below package/imports and above `fn`, `struct`, `enum`, `interface`, `impl`, and module `let`. Block-local `const` inside functions is forbidden.
- **Zero-GC ownership & borrows (no `'a` lifetimes):**
  - `&T` shared borrow; `$&T` exclusive mutable borrow
  - Disjoint field borrows work side by side: `rx := $&c.rx` and `tx := $&c.tx`
  - Non-owning mutable slice views via `split_mut` (`[$]T`)
  - Reference-payload optionals/enums: `Opt#&T`, `Opt#$&T`
  - Linear resources: `@obligation` structs must be consumed by a value-receiver method on every path (`XU024` otherwise); FFI resources may use `@acquire` / `@release`
  - Low-level escape hatch: `*raw T`, volatile MMIO, and C FFI only inside explicit `unsafe { ... }` blocks
- **Concurrency (colorless M:N):** Start coroutines with `xu f()` (never `go f()`). Channels: `ch := chan int{cap: 4}`, send `ch <- v`, receive `v := <-ch`. Supports `select`, lexical `xu.scope { ... }`, and `sync.Shared#T`.
- **Generics & comptime:** Monomorphized `#T` generics (e.g. `Opt#&T`, `sync.Shared#T`), plus `if const`, `for const`, `@fields(T)`, `field_get`/`field_get_mut`/`field_set`.
- **Common diagnostics:** `XU001`–`XU099` (e.g. `XU024` undischarged `@obligation`), `XUW01`–`XUW99`. Run `xu check main.xu --diag-format=json` to inspect and fix in a closed loop.

## Minimal Runnable Examples

Save each block as `main.xu`, then run `xu check main.xu && xu run main.xu`.

### Hello world

```xu
@main

fn main() int {
    println("Hello from XU Programming Language!")
    << 0
}
```

### Coroutines and channels

```xu
@main

fn main() int {
    results := chan int{cap: 3}
    xu worker(1, results)
    xu worker(2, results)
    xu worker(3, results)

    $total := 0
    for i in 0:3 {
        value := <-results
        total += value
    }
    println(total)
    << 0
}

fn worker(id int, results chan int) {
    results <- id * 10
}
```

### Error handling

```xu
@main

#errors

fn read_name(ok bool) string {
    if !ok {
        >> errors.new("empty name")
    }
    << "ada"
}

fn load_or_fallback(ok bool) string {
    << read_name(ok) >>> (err) {
        println(err.msg())
        << "fallback"
    }
}

fn main() int {
    s := load_or_fallback(false)
    println(s)

    t := read_name(true) >>> (err) {
        println(err.msg())
        << 1
    }
    println(t)
    << 0
}
```

## Further Reading

- Overview for LLMs: https://xulang.org/llms.txt
- Full LLM reference: https://xulang.org/llms-full.txt
- Documentation hub: https://xulang.org/docs/ (ownership: `/docs/lang/memory/`, concurrency: `/docs/lang/concurrency/`, CLI: `/docs/cli/`)
- Standard library & packages API: https://xulang.org/api/
- Cross-language benchmarks (148 core / 161 total across 6 platforms, measured Xu 0.21.3): https://xulang.org/benchmarks/
- Online WebAssembly playground (subset sandbox): https://xulang.org/playground/
- Ecosystem directory: https://xulang.org/ecosystem/

<!-- Generated by scripts/gen_llms.py; edit templates/llms/*.md and shared example sources. -->
