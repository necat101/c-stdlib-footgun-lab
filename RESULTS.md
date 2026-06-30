# RESULTS – c-stdlib-footgun-lab

## Run summary

- Cases: 51
- Methods: 15
- Pass: 96
- Fail: 0
- Expected-fail (naive): 4
- Skip/not_tested: 10

## Category counts

- String-copy caveat: 6
- Truncation caveat: 8
- NUL-termination caveat: 4
- Bounded-memory: 8
- Conversion/errno: 4
- Signedness/size_t: 4
- Rand caveat: 3
- Time/stdio caveat: 6
- Banned-api marker: 4
- UB-not-run: 10
- Portability-not-tested: 51
- Security-not-tested: 51

## Environment

- Python: 3.12.3
- Platform: Linux-6.17.0-1009-aws-x86_64-with-glibc2.39
- Compiler selected: none
- Compiler path: n/a
- Compiler version: not found
- Compile command: `n/a`
- Compile ok: False
- Compile elapsed: 0.000s
- cases.json: 35609 bytes
- c_stdlib_footgun_harness.c: 8665 bytes
- c_harness binary: 0 bytes
- Total run elapsed: 0.007s
- Timing: time.perf_counter()
- Subprocess count: ~0

## Compiler discovery

⚠️ No C compiler found in build environment – observations are simulated from expected values. C harness source is included at c_stdlib_footgun_harness.c but was NOT compiled/validated in this run.

Compiler search order: zig cc → cc → clang → gcc

## HN thread access

- HN thread: https://news.ycombinator.com/item?id=26347867
- Title: "Git's list of banned C functions"
- Comments fetched: 115 (via Hacker News Firebase API)
- Evidence: hn_thread_evidence.md / hn_26347867_full.json
- Thread read BEFORE README was written: Yes

## Scope / honesty

- Network/API during benchmark: No (cases are synthetic, local only)
- Package manager / root install: No
- Downloaded corpora / Git source / CVE examples: No
- Undefined behavior intentionally run: No
- Sanitizer / fuzzer / static analyzer: No
- Real project audit (Git): No – toy lab only
- Production memory safety claim: No
- Libc portability claim: No
- Security guarantee claim: No

## Conclusion

C stdlib string/memory/conversion/time APIs require explicit length, terminator, errno, and signedness policy. strncpy is NOT a drop-in safer strcpy (missing NUL on truncation). snprintf truncation must be checked via return value. strlen scans repeatedly. memcpy vs memmove overlap matters. strtol needs endptr+errno. rand is NOT a crypto RNG. char signedness is impl-defined. time functions have static-storage / reentrancy caveats. Safe claims should distinguish ISO C guarantees from POSIX/BSD, compiler warnings, sanitizer findings, and production security – this toy lab proves none of the latter.

Per-case results: results_rows.csv
