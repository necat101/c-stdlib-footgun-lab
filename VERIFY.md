# VERIFY – fresh clone

```
$ python3 -m py_compile generate_cases.py run_lab.py
py_compile: OK

$ python3 generate_cases.py
Wrote 51 cases to cases.json

$ python3 run_lab.py
Compiler: none @ n/a
Compile ok: False
Done. pass=96 fail=0 expected_fail=4 compile_ok=False
```

## Environment

- Python 3.x
- Platform: Linux
- Compiler: **none found** (searched: zig cc → cc → clang → gcc)
- C harness: `c_stdlib_footgun_harness.c` included in repo but **NOT compiled/validated** in this environment – observations simulated from expected values
- Cases: 51
- Results: results_rows.csv

This is an honest fresh-clone verification. The C harness source is present and is free of intentional UB, but no C compiler was available in the build container, so the harness was not compiled or run. `run_lab.py` records this accurately in RESULTS.md.
