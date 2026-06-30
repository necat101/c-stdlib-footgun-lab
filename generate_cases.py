#!/usr/bin/env python3
"""Generate deterministic C stdlib footgun test cases."""
import json, random

random.seed(42)

def m(case_id, category, fake_name, **kw):
    d = {"case_id": case_id, "category": category, "fake_record_name": fake_name}
    d.update(kw)
    return d

cases = []

# string copy / strncpy
cases.append(m("c001", "string_copy_policy", "example_user",
    input_text="hello", input_byte_len=5, dest_buffer_size=32,
    operation="strncpy_safe_fit", context="bounded_copy_large_buffer",
    expected_success="success", expected_observation="copy_ok_nul_terminated",
    expected_buffer_content="hello", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c002", "string_copy_policy", "demo_path",
    input_text="abcdefgh", input_byte_len=8, dest_buffer_size=8,
    operation="strncpy_exact_fit_missing_nul", context="strncpy_exact_fit_missing_nul",
    expected_success="caveat", expected_observation="strncpy_exact_fit_no_nul",
    expected_buffer_content="abcdefgh", expected_reason="strncpy exact-fit: missing NUL terminator",
    naive_should_fail=True))
cases.append(m("c003", "string_copy_policy", "synthetic_name",
    input_text="hi", input_byte_len=2, dest_buffer_size=16,
    operation="strncpy_short_zero_pad", context="strncpy_zero_padding",
    expected_success="success", expected_observation="strncpy_zero_pads_remainder",
    expected_buffer_content="hi", expected_reason="zero padding observed",
    naive_should_fail=False))
cases.append(m("c004", "string_copy_policy", "toy_record",
    input_text="this_is_a_long_synthetic_payload_string", input_byte_len=39, dest_buffer_size=16,
    operation="strncpy_truncate", context="strncpy_truncation",
    expected_success="caveat", expected_observation="strncpy_truncated_no_nul",
    expected_buffer_content="this_is_a_long_", expected_reason="truncation, no NUL",
    naive_should_fail=True))
cases.append(m("c005", "string_copy_policy", "fake_config_key",
    input_text="demo", input_byte_len=4, dest_buffer_size=16,
    operation="manual_nul_after_strncpy", context="manual_nul_after_strncpy",
    expected_success="success", expected_observation="manual_nul_added_ok",
    expected_buffer_content="demo", expected_reason=None,
    naive_should_fail=False))

# snprintf
cases.append(m("c006", "truncation_caveat", "sample_token",
    input_text="ok", input_byte_len=2, dest_buffer_size=32,
    operation="snprintf_success", context="snprintf_success",
    expected_success="success", expected_observation="snprintf_ok_no_truncation",
    expected_buffer_content="ok", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c007", "truncation_caveat", "fictional_line",
    input_text="this_is_longer_than_buffer", input_byte_len=26, dest_buffer_size=10,
    operation="snprintf_truncate", context="snprintf_truncation",
    expected_success="caveat", expected_observation="snprintf_truncated_return_gt_size",
    expected_buffer_content="this_is_l", expected_reason="truncation detected via return value",
    naive_should_fail=True))
cases.append(m("c008", "truncation_caveat", "test_buffer",
    input_text="abc", input_byte_len=3, dest_buffer_size=4,
    operation="snprintf_size_includes_nul", context="snprintf_size_includes_nul",
    expected_success="success", expected_observation="snprintf_size_counts_nul",
    expected_buffer_content="abc", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c009", "truncation_caveat", "demo_field",
    input_text="xyz", input_byte_len=3, dest_buffer_size=0,
    operation="snprintf_size_zero", context="snprintf_size_zero",
    expected_success="caveat", expected_observation="snprintf_zero_size_no_write",
    expected_buffer_content="", expected_reason="size 0: no bytes written",
    naive_should_fail=False))

# strncat
cases.append(m("c010", "string_copy_policy", "example_filename",
    input_text="world", input_byte_len=5, dest_buffer_size=32,
    operation="strncat_empty_dest", context="strncat_empty_dest",
    expected_success="success", expected_observation="strncat_ok",
    expected_buffer_content="world", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c011", "string_copy_policy", "synthetic_payload",
    input_text="suffix", input_byte_len=6, dest_buffer_size=32,
    operation="strncat_size_confusion", context="strncat_size_confusion",
    expected_success="caveat", expected_observation="strncat_count_is_max_append_not_dest_size",
    expected_buffer_content="prefix_suffix", expected_reason="strncat count argument is confusing",
    naive_should_fail=True))

# strlen
cases.append(m("c012", "nul_termination_caveat", "example_user",
    input_text="repeated", input_byte_len=8, dest_buffer_size=32,
    operation="strlen_repeated_scan", context="strlen_repeated_scan_marker",
    expected_success="caveat", expected_observation="strlen_scans_each_call",
    expected_buffer_content="repeated", expected_reason="repeated strlen cost",
    naive_should_fail=True))
cases.append(m("c013", "nul_termination_caveat", "demo_path",
    input_text="no_nul_array", input_byte_len=12, dest_buffer_size=12,
    operation="strlen_nonterminated", context="strlen_nonterminated_not_tested",
    expected_success="not_tested", expected_observation="strlen_unterminated_not_run",
    expected_buffer_content=None, expected_reason="UB: strlen on non-NUL array not run",
    naive_should_fail=False))

# memcpy / memmove / memcmp / strcmp / memchr / strchr
cases.append(m("c014", "bounded_memory_policy", "synthetic_name",
    input_text="copyme", input_byte_len=6, dest_buffer_size=32,
    operation="memcpy_nonoverlap", context="memcpy_nonoverlap",
    expected_success="success", expected_observation="memcpy_ok",
    expected_buffer_content="copyme", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c015", "bounded_memory_policy", "toy_record",
    input_text="overlap_test", input_byte_len=12, dest_buffer_size=32,
    operation="memcpy_overlap", context="memcpy_overlap_not_run",
    expected_success="not_tested", expected_observation="memcpy_overlap_ub_not_run",
    expected_buffer_content=None, expected_reason="UB not run",
    naive_should_fail=False))
cases.append(m("c016", "bounded_memory_policy", "fake_config_key",
    input_text="overlap_ok", input_byte_len=10, dest_buffer_size=32,
    operation="memmove_overlap", context="memmove_overlap",
    expected_success="success", expected_observation="memmove_overlap_safe",
    expected_buffer_content="overlap_ok", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c017", "bounded_memory_policy", "sample_token",
    input_text="abcd", input_byte_len=4, dest_buffer_size=32,
    operation="memcmp_fixed", context="memcmp_fixed_width",
    expected_success="success", expected_observation="memcmp_equal",
    expected_buffer_content="abcd", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c018", "bounded_memory_policy", "fictional_line",
    input_text="abcd", input_byte_len=4, dest_buffer_size=32,
    operation="strcmp_string", context="strcmp_string",
    expected_success="success", expected_observation="strcmp_equal",
    expected_buffer_content="abcd", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c019", "bounded_memory_policy", "test_buffer",
    input_text="ab\x00cd", input_byte_len=5, dest_buffer_size=32,
    operation="embedded_nul", context="embedded_nul_memcmp_vs_strcmp",
    expected_success="caveat", expected_observation="memcmp_sees_nul_strcmp_stops",
    expected_buffer_content="ab", expected_reason="embedded NUL caveat",
    naive_should_fail=True))
cases.append(m("c020", "bounded_memory_policy", "demo_field",
    input_text="find_x_here", input_byte_len=11, dest_buffer_size=32,
    operation="memchr_bounded", context="memchr_bounded",
    expected_success="success", expected_observation="memchr_found",
    expected_buffer_content="x_here", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c021", "bounded_memory_policy", "example_filename",
    input_text="find_z", input_byte_len=6, dest_buffer_size=32,
    operation="strchr_string", context="strchr_string",
    expected_success="success", expected_observation="strchr_found",
    expected_buffer_content="z", expected_reason=None,
    naive_should_fail=False))

# strtol / atoi
cases.append(m("c022", "conversion_policy", "synthetic_payload",
    input_text="12345", input_byte_len=5, dest_buffer_size=0,
    operation="strtol_valid", context="strtol_valid",
    expected_success="success", expected_observation="strtol_ok_endptr",
    expected_buffer_content="12345", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c023", "conversion_policy", "example_user",
    input_text="42xyz", input_byte_len=5, dest_buffer_size=0,
    operation="strtol_trailing", context="strtol_trailing_junk",
    expected_success="caveat", expected_observation="strtol_trailing_detected_via_endptr",
    expected_buffer_content="42", expected_reason="trailing junk detected",
    naive_should_fail=True))
cases.append(m("c024", "conversion_policy", "demo_path",
    input_text="999999999999999999999", input_byte_len=21, dest_buffer_size=0,
    operation="strtol_range", context="strtol_range_errno",
    expected_success="caveat", expected_observation="strtol_range_error_errno_set",
    expected_buffer_content=None, expected_reason="ERANGE",
    naive_should_fail=True))
cases.append(m("c025", "conversion_policy", "synthetic_name",
    input_text="not_a_number", input_byte_len=12, dest_buffer_size=0,
    operation="atoi_no_error", context="atoi_no_error_caveat",
    expected_success="caveat", expected_observation="atoi_no_error_reporting",
    expected_buffer_content="0", expected_reason="atoi can't distinguish 0 from error",
    naive_should_fail=True))

# size_t / off-by-one / signedness
cases.append(m("c026", "signedness_caveat", "toy_record",
    input_text="size_check", input_byte_len=10, dest_buffer_size=11,
    operation="size_t_policy", context="size_t_policy",
    expected_success="success", expected_observation="size_t_length_ok",
    expected_buffer_content="size_check", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c027", "signedness_caveat", "fake_config_key",
    input_text="offbyone", input_byte_len=8, dest_buffer_size=9,
    operation="off_by_one", context="off_by_one_terminator",
    expected_success="success", expected_observation="off_by_one_accounted",
    expected_buffer_content="offbyone", expected_reason="NUL accounted",
    naive_should_fail=False))
cases.append(m("c028", "signedness_caveat", "sample_token",
    input_text="\x80\xff", input_byte_len=2, dest_buffer_size=32,
    operation="signed_char", context="signed_char_observation",
    expected_success="caveat", expected_observation="char_signedness_impl_defined",
    expected_buffer_content=None, expected_reason="char signedness impl-defined",
    naive_should_fail=True))
cases.append(m("c029", "signedness_caveat", "fictional_line",
    input_text="\x80\xff", input_byte_len=2, dest_buffer_size=32,
    operation="unsigned_char", context="unsigned_char_bytes",
    expected_success="success", expected_observation="unsigned_char_0_255",
    expected_buffer_content=None, expected_reason=None,
    naive_should_fail=False))

# rand
cases.append(m("c030", "rand_caveat", "test_buffer",
    input_text="rand_seed", input_byte_len=9, dest_buffer_size=0,
    operation="rand_seeded", context="rand_seeded",
    expected_success="success", expected_observation="rand_deterministic_after_srand",
    expected_buffer_content=None, expected_reason=None,
    naive_should_fail=False))
cases.append(m("c031", "rand_caveat", "demo_field",
    input_text="rand_insecure", input_byte_len=13, dest_buffer_size=0,
    operation="rand_not_security", context="rand_not_security",
    expected_success="caveat", expected_observation="rand_not_crypto_rng",
    expected_buffer_content=None, expected_reason="rand is NOT a security RNG",
    naive_should_fail=True))
cases.append(m("c032", "rand_caveat", "example_filename",
    input_text="mod_bias", input_byte_len=8, dest_buffer_size=0,
    operation="modulo_bias", context="modulo_bias_not_tested",
    expected_success="not_tested", expected_observation="modulo_bias_marker_not_tested",
    expected_buffer_content=None, expected_reason="bias not statistically tested",
    naive_should_fail=False))

# time / stdio
cases.append(m("c033", "time_caveat", "synthetic_payload",
    input_text="time_avail", input_byte_len=10, dest_buffer_size=0,
    operation="time_availability", context="time_availability",
    expected_success="success", expected_observation="time_function_available",
    expected_buffer_content=None, expected_reason=None,
    naive_should_fail=False))
cases.append(m("c034", "time_caveat", "example_user",
    input_text="localtime_static", input_byte_len=16, dest_buffer_size=0,
    operation="localtime_static", context="localtime_static_storage_caveat",
    expected_success="caveat", expected_observation="localtime_returns_static_storage",
    expected_buffer_content=None, expected_reason="static storage, not reentrant",
    naive_should_fail=True))
cases.append(m("c035", "time_caveat", "demo_path",
    input_text="strftime_test", input_byte_len=13, dest_buffer_size=8,
    operation="strftime_trunc", context="strftime_truncation",
    expected_success="caveat", expected_observation="strftime_truncation_return_value",
    expected_buffer_content=None, expected_reason="strftime truncation caveat",
    naive_should_fail=True))
cases.append(m("c036", "banned_api_marker", "synthetic_name",
    input_text="tmpnam_test", input_byte_len=11, dest_buffer_size=0,
    operation="tmpnam_marker", context="tmpnam_not_tested",
    expected_success="not_tested", expected_observation="tmpnam_banned_not_run",
    expected_buffer_content=None, expected_reason="tmpnam not run",
    naive_should_fail=False))
cases.append(m("c037", "banned_api_marker", "toy_record",
    input_text="gets_test", input_byte_len=9, dest_buffer_size=0,
    operation="gets_marker", context="gets_not_tested",
    expected_success="not_tested", expected_observation="gets_removed_not_run",
    expected_buffer_content=None, expected_reason="gets removed / not run",
    naive_should_fail=False))
cases.append(m("c038", "banned_api_marker", "fake_config_key",
    input_text="sprintf_test", input_byte_len=12, dest_buffer_size=0,
    operation="sprintf_marker", context="sprintf_not_run",
    expected_success="not_tested", expected_observation="sprintf_banned_not_run",
    expected_buffer_content=None, expected_reason="sprintf UB risk not run",
    naive_should_fail=False))
cases.append(m("c039", "time_caveat", "sample_token",
    input_text="scanf;width", input_byte_len=11, dest_buffer_size=32,
    operation="scanf_width", context="scanf_width_policy",
    expected_success="caveat", expected_observation="scanf_needs_width_specifier",
    expected_buffer_content=None, expected_reason="scanf width policy",
    naive_should_fail=True))
cases.append(m("c040", "time_caveat", "fictional_line",
    input_text="line\n", input_byte_len=5, dest_buffer_size=32,
    operation="fgets_newline", context="fgets_newline",
    expected_success="success", expected_observation="fgets_retains_newline",
    expected_buffer_content="line\n", expected_reason=None,
    naive_should_fail=False))
cases.append(m("c041", "time_caveat", "test_buffer",
    input_text="long_line_exceeding_buffer_size_here", input_byte_len=36, dest_buffer_size=16,
    operation="fgets_truncate", context="fgets_truncation",
    expected_success="caveat", expected_observation="fgets_truncates_no_newline",
    expected_buffer_content="long_line_excee", expected_reason="truncation, no newline",
    naive_should_fail=True))

# errno / compiler / policy markers
cases.append(m("c042", "errno_policy", "demo_field",
    input_text="errno_test", input_byte_len=10, dest_buffer_size=0,
    operation="errno_preserve", context="errno_preservation",
    expected_success="caveat", expected_observation="errno_must_be_saved",
    expected_buffer_content=None, expected_reason="errno preservation caveat",
    naive_should_fail=True))
cases.append(m("c043", "compiler_diagnostic_caveat", "example_filename",
    input_text="warn_test", input_byte_len=9, dest_buffer_size=0,
    operation="compiler_warning", context="compiler_warning_marker",
    expected_success="success", expected_observation="compiler_warnings_available",
    expected_buffer_content=None, expected_reason=None,
    naive_should_fail=False))
cases.append(m("c044", "banned_api_marker", "synthetic_payload",
    input_text="git_policy", input_byte_len=10, dest_buffer_size=0,
    operation="git_policy_marker", context="git_policy_not_fully_tested",
    expected_success="not_tested", expected_observation="git_banned_list_not_fully_exercised",
    expected_buffer_content=None, expected_reason="toy lab, not Git audit",
    naive_should_fail=False))
cases.append(m("c045", "portability_not_tested", "example_user",
    input_text="posix_test", input_byte_len=10, dest_buffer_size=0,
    operation="posix_marker", context="posix_bsd_not_assumed",
    expected_success="not_tested", expected_observation="posix_bsd_extensions_not_assumed",
    expected_buffer_content=None, expected_reason="ISO C only",
    naive_should_fail=False))
cases.append(m("c046", "portability_not_tested", "demo_path",
    input_text="libc_test", input_byte_len=9, dest_buffer_size=0,
    operation="libc_portability", context="libc_portability_not_tested",
    expected_success="not_tested", expected_observation="libc_portability_not_tested",
    expected_buffer_content=None, expected_reason="single libc only",
    naive_should_fail=False))

# extra naive-fail cases
cases.append(m("c047", "naive_negative", "synthetic_name",
    input_text="naive_strncpy_safe", input_byte_len=18, dest_buffer_size=8,
    operation="naive_strncpy", context="naive_n_version_is_safe_marker",
    expected_success="caveat", expected_observation="naive_n_is_safe_fails",
    expected_buffer_content=None, expected_reason="n-version is NOT automatically safe",
    naive_should_fail=True))
cases.append(m("c048", "naive_negative", "toy_record",
    input_text="naive_trunc_ok", input_byte_len=14, dest_buffer_size=8,
    operation="naive_trunc", context="naive_n_version_is_safe_marker",
    expected_success="caveat", expected_observation="naive_truncation_ignored",
    expected_buffer_content=None, expected_reason="truncation must be checked",
    naive_should_fail=True))
cases.append(m("c049", "naive_negative", "fake_config_key",
    input_text="naive_atoi", input_byte_len=10, dest_buffer_size=0,
    operation="naive_atoi", context="naive_n_version_is_safe_marker",
    expected_success="caveat", expected_observation="naive_atoi_no_error",
    expected_buffer_content=None, expected_reason="atoi no error reporting",
    naive_should_fail=True))
cases.append(m("c050", "naive_negative", "sample_token",
    input_text="naive_rand", input_byte_len=10, dest_buffer_size=0,
    operation="naive_rand", context="naive_n_version_is_safe_marker",
    expected_success="caveat", expected_observation="naive_rand_crypto_fail",
    expected_buffer_content=None, expected_reason="rand not security RNG",
    naive_should_fail=True))
cases.append(m("c051", "safety_caveat", "fictional_line",
    input_text="external_truth", input_byte_len=14, dest_buffer_size=0,
    operation="external_not_tested", context="external_c_safety_not_tested_marker",
    expected_success="not_tested", expected_observation="sanitizer_fuzz_static_analysis_not_tested",
    expected_buffer_content=None, expected_reason="out of scope",
    naive_should_fail=False))

# defaults for missing expected fields
for c in cases:
    c.setdefault("expected_errno_observation", "n/a")
    c.setdefault("expected_signedness_observation", "n/a")
    c.setdefault("expected_compiler_observation", "n/a")
    c.setdefault("expected_portability_truth", "not_tested")
    c.setdefault("expected_security_truth", "not_tested")

with open("cases.json","w") as f:
    json.dump(cases, f, indent=2)
print(f"Wrote {len(cases)} cases to cases.json")
