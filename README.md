# c-stdlib-footgun-lab

A small, local correctness and safety lab about C standard library string, memory, conversion, and time API footguns, inspired by a Hacker News thread on Git's banned C functions list.

**This is a toy lab, not a vulnerability reproducer, not a sanitizer lab, not a Git audit, and not a production security review.**

## Hacker News thread

- **HN thread:** https://news.ycombinator.com/item?id=26347867
- **Title:** "Git's list of banned C functions"
- **Link:** https://github.com/git/git/blob/master/banned.h
- **Comments fetched:** 115, via the Hacker News Firebase API
- **Thread read before README was written:** Yes – see `hn_thread_evidence.md`

### What HN users were actually debating

HN commenters found it alarming that ordinary C functions – "format a string" or "get time in GMT" – are massive footguns. C string handling and NUL termination came up repeatedly: null-terminated strings with implied length continue to trip people up 30+ years later.

**strncpy was heavily criticized.** Multiple commenters noted it is NOT a simple safer strcpy. It does not NUL-terminate on overflow, it's misleadingly named (it's not actually a string function in C terms), and there was a period where C programmers were "furiously committing a large number of errors to their codebases because the 'n' stands for 'safety'." One commenter summarized: "strncpy doesn't do what you think it does (it is not analogous to strncat)."

Truncating APIs like `snprintf` / `strlcpy`-style functions can be useful, but truncation must still be an explicit policy decision – truncation being "wrong in an application logic sense" is still strictly superior to undefined behavior / buffer overruns, but it IS still a policy choice that must be checked.

Other recurring themes: `strlen` repeated scans and buffer size costs, `size_t` arithmetic, off-by-one terminator errors, signed `char` being implementation-defined, 32-bit length overflow concerns, `sprintf` / printf-family variadic argument mismatch hazards, time functions returning pointers to shared static storage (`gmtime`, `localtime`, `ctime`, `asctime`), and the `_r` reentrant time variants still lacking buffer size checks.

Commenters argued for safer wrappers, banned-API lists enforced via the preprocessor (`#pragma GCC poison`), compiler diagnostics, and static analysis. Others pushed back that C still has legitimate low-level / OS-interoperability use cases, that banning functions is a short-term fix with hidden long-term costs, and that the collective software industry propagating "people are incapable of doing even basic arithmetic" is absurd.

**Git's banned-function list is project policy, not the C standard.** Commenters repeatedly clarified: "you just can't use them when you contribute code to the Git project" – not a global ban. Git provides compat alternatives: `strlcpy()` for truncated NUL-terminated strings, `xsnprintf()` when content should fit, `strbuf` / `xstrfmt()` for arbitrary-length heap strings. Several commenters wished the banned-function macro suggested replacements directly.

The thread also distinguished carefully between: what the ISO C standard library exposes, what POSIX/BSD extensions add, what compiler warnings (`-Wformat-overflow`) can catch, what static analyzers / sanitizers find, and what production security actually requires. These are separate questions.

Some missing functions were noted: `strtok()`, `sscanf()`, `atoi()` family, `mktemp()`, `gets()` (removed in C11 – "nobody thought it was worth spelling out").

The broader sentiment: seasoned C developers "look at this list and nod along" – they've got war stories for most of these. Strings in C are "more like a lie – you get a pointer to a character and the hope there is a null somewhere." At the same time, compared to writing Unix in assembly, `sprintf()` "was a big step up!"

### Hacker News thread access

The HN thread at https://news.ycombinator.com/item?id=26347867 was accessed via the Hacker News Firebase API (`hackernews` CLI) **before** writing this README. Comment sentiments above are summarized from 115 fetched comments. No direct quotes are fabricated; paraphrasing is used throughout. See `hn_thread_evidence.md` and `hn_26347867_full.json` for auditability.

## What this lab does

Tests C stdlib footguns in a tiny reproducible way, using a generated C harness (if a compiler is available) driven by Python. Many ordinary C APIs require exact length and terminator policy:

- `strncpy` exact-fit missing NUL, zero-padding, truncation – NOT a simple safer `strcpy`
- `snprintf` truncation detection via return value, size includes NUL, size-zero behavior
- `strncat` confusing count argument (max append, NOT destination size)
- `strlen` repeated-scan cost, unterminated array UB not run
- `memcpy` vs `memmove` overlap policy
- `memcmp` vs `strcmp` with embedded NUL bytes
- `strtol` with end-pointer + `errno`, vs `atoi` no-error-reporting caveat
- `size_t` length policy, off-by-one terminator
- `char` signedness implementation-defined, `unsigned char` byte observations
- `rand()` / `srand()` deterministic, NOT a security RNG
- time functions: static storage / reentrancy caveats, `strftime` truncation
- `fgets` newline retention / truncation
- banned APIs (`tmpnam`, `gets`, `sprintf`) marked NOT RUN
- compiler warning availability marker
- Git banned-function policy NOT fully tested marker

**No UB is intentionally run.** No buffer overflows, no `gets`, no `sprintf` into too-small buffers, no `strlen` on unterminated data, no overlapping `memcpy`. Banned/UB cases are marked `not_tested` / `not_run`.

All inputs are deterministic synthetic fake strings (`example_user`, `demo_path`, `synthetic_name`, etc.). No real source code, no Git checkout, no user data, no network access.

## Scope limits – read this

- NOT a vulnerability reproducer / exploit lab
- NOT a sanitizer / fuzzer / static analyzer
- NOT a Git audit
- NOT a production-safe string library
- NOT a proof of C memory safety
- NOT a libc portability comparison
- Does NOT run undefined behavior
- Does NOT claim compiler warnings prove security
- No external C libraries, no valgrind, no AFL, no libFuzzer
- No apt / sudo / Docker / package managers
- No network calls during the benchmark
- No downloaded corpora, no real Git source

Safe claims distinguish: local compiler/libc observations vs ISO C guarantees vs POSIX/BSD extensions vs security guarantees vs sanitizer findings vs real project policy vs production memory safety.

## Running the lab

```bash
python3 -m py_compile generate_cases.py run_lab.py
python3 generate_cases.py
python3 run_lab.py
```

`run_lab.py` searches for a compiler in order: `zig cc`, `cc`, `clang`, `gcc`. No root installs. Records compiler path, version, compile command, and harness run results in `RESULTS.md`.

If no compiler is found, the lab simulates observations from expected values and records this honestly – the C harness source (`c_stdlib_footgun_harness.c`) is included but was NOT validated in that run.

## Results

See [RESULTS.md](RESULTS.md) and [results_rows.csv](results_rows.csv).

## Files

- `generate_cases.py` – generate 51 deterministic synthetic test cases
- `run_lab.py` – find compiler, compile C harness, run cases, write RESULTS.md
- `c_stdlib_footgun_harness.c` – C stdlib footgun observer (no UB)
- `cases.json` – generated test cases
- `results_rows.csv` – per-case / per-method results
- `RESULTS.md` – summary with honest scope notes
- `hn_thread_evidence.md` – HN thread access evidence
- `hn_26347867_full.json` – raw HN comments (115)

## License

MIT
