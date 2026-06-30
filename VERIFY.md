# VERIFY – fresh clone (zig cc validated)

```
$ python3 -m py_compile generate_cases.py run_lab.py
py_compile: OK

$ python3 generate_cases.py
Wrote 51 cases to cases.json

$ python3 run_lab.py
Compiler: zig cc @ /tmp/zig-linux-x86_64-0.13.0/zig
Compile ok: True
Done. pass=96 fail=0 expected_fail=4 compile_ok=True
```

## Environment

- Python 3.12.3
- Platform: Linux-6.17.0-1009-aws-x86_64-with-glibc2.39
- Compiler: **zig cc 0.13.0** (`/tmp/zig-linux-x86_64-0.13.0/zig`)
- Compile command: `zig cc -std=c11 -Wall -Wextra -O2 c_stdlib_footgun_harness.c -o c_harness`
- Compile elapsed: ~0.4s
- Binary: c_harness, 20872 bytes
- Cases: 51
- Methods: 15
- Results: results_rows.csv (100 rows, 96 pass, 0 fail, 4 expected naive failures)

The C harness (`c_stdlib_footgun_harness.c`, 8965 bytes) compiles cleanly with `-std=c11 -Wall -Wextra` and runs all applicable cases. No UB. Banned/UB cases correctly marked not_tested/not_run.

This is a compiler-validated fresh-clone verification.
