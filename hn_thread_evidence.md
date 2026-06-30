# HN Thread Access Evidence

- **HN item ID:** 26347867
- **Title:** Git's list of banned C functions
- **URL:** https://news.ycombinator.com/item?id=26347867
- **Linked article:** https://github.com/git/git/blob/master/banned.h
- **Tool used:** Hacker News Firebase API via `hackernews` CLI (`/usr/lib/node_modules/openclaw/dist/extensions/hackernews/skills/hackernews`)
- **Comments fetched:** 115
- **Fetch date:** 2026-06-30
- **Raw dump:** `hn_26347867_full.json`

The HN thread was read BEFORE writing README.md. Comment sentiments in the README summarize the actual thread discussion – no quotes were fabricated.

Key themes observed in the thread:
- C string functions ("format a string", "get time in GMT") are massive footguns
- strncpy is NOT a simple safer strcpy – missing NUL on truncation, misleading name
- NUL-terminated strings with implied length trip people up 30+ years later
- "n-version is safe" led to mass-bug commits in FOSS projects
- snprintf/strlcpy truncation must still be checked – it's a policy choice
- strlen repeated scans, size_t, off-by-one terminators, signed char caveats
- sprintf variadic argument mismatch hazards
- time functions: static storage (gmtime/localtime/ctime/asctime), _r variants missing buffer size checks
- safer wrappers, banned-API lists, #pragma GCC poison, compiler diagnostics, static analysis
- pushback: C has legitimate low-level/OS use cases, banning is short-term fix with long-term costs
- Git's banned list is project policy, NOT the C standard
- Git alternatives: strlcpy, xsnprintf, strbuf, xstrfmt
- Distinction: ISO C vs POSIX/BSD vs compiler warnings vs sanitizers vs production security
- Missing from ban list: strtok, sscanf, atoi family, mktemp, gets (removed in C11)
- "Strings in C are more like a lie – you get a pointer and hope there is a null somewhere"
- Seasoned C developers "nod along – war stories for most of these"
- Compared to Unix in assembly, sprintf "was a big step up"

All of the above informed the case selection and README sentiment summary for this lab.
