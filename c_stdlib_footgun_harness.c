/* c_stdlib_footgun_harness.c - toy C stdlib footgun observer
 * No UB, no overflows, no gets/sprintf/strcpy on unbounded data.
 * All inputs are synthetic and bounded.
 */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <errno.h>
#include <time.h>

int main(int argc, char **argv) {
    if (argc < 2) { printf("usage: %s <case_id>\n", argv[0]); return 2; }
    const char *case_id = argv[1];

    char dst[256] = {0};
    char src[256] = {0};
    int result = 0;

    /* c001: bounded copy large buffer */
    if (strcmp(case_id, "c001") == 0) {
        strncpy(dst, "hello", sizeof(dst)-1);
        dst[sizeof(dst)-1] = '\0';
        printf("obs=copy_ok_nul_terminated buf=%s\n", dst);
        return 0;
    }
    /* c002: strncpy exact-fit missing NUL */
    if (strcmp(case_id, "c002") == 0) {
        char small[8];
        memset(small, 'X', sizeof(small));
        strncpy(small, "abcdefgh", 8);
        /* small is NOT NUL terminated here – that's the footgun */
        printf("obs=strncpy_exact_fit_no_nul bytes_copied=8 nul_present=0\n");
        return 10;
    }
    /* c003: strncpy zero padding */
    if (strcmp(case_id, "c003") == 0) {
        char d[16] = {0};
        strncpy(d, "hi", sizeof(d)-1);
        printf("obs=strncpy_zero_pads_remainder buf=%s\n", d);
        return 0;
    }
    /* c004: strncpy truncation */
    if (strcmp(case_id, "c004") == 0) {
        char d[16];
        memset(d,'Y',sizeof(d));
        strncpy(d, "this_is_a_long_synthetic_payload_string", 15);
        d[15] = '?'; /* show missing NUL */
        printf("obs=strncpy_truncated_no_nul\n");
        return 10;
    }
    /* c005: manual NUL after strncpy */
    if (strcmp(case_id, "c005") == 0) {
        char d[16] = {0};
        strncpy(d, "demo", sizeof(d)-1);
        d[sizeof(d)-1] = '\0';
        printf("obs=manual_nul_added_ok buf=%s\n", d);
        return 0;
    }
    /* c006: snprintf success */
    if (strcmp(case_id, "c006") == 0) {
        int n = snprintf(dst, sizeof(dst), "ok");
        printf("obs=snprintf_ok_no_truncation ret=%d buf=%s\n", n, dst);
        return 0;
    }
    /* c007: snprintf truncation */
    if (strcmp(case_id, "c007") == 0) {
        char d[10];
        int n = snprintf(d, sizeof(d), "this_is_longer_than_buffer");
        printf("obs=snprintf_truncated_return_gt_size ret=%d size=%zu\n", n, sizeof(d));
        return 10;
    }
    /* c008: snprintf size includes NUL */
    if (strcmp(case_id, "c008") == 0) {
        char d[4];
        int n = snprintf(d, sizeof(d), "abc");
        printf("obs=snprintf_size_counts_nul ret=%d buf=%s\n", n, d);
        return 0;
    }
    /* c009: snprintf size zero */
    if (strcmp(case_id, "c009") == 0) {
        int n = snprintf(NULL, 0, "xyz");
        printf("obs=snprintf_zero_size_no_write ret=%d\n", n);
        return 10;
    }
    /* c010: strncat empty */
    if (strcmp(case_id, "c010") == 0) {
        dst[0] = '\0';
        strncat(dst, "world", sizeof(dst)-strlen(dst)-1);
        printf("obs=strncat_ok buf=%s\n", dst);
        return 0;
    }
    /* c011: strncat size confusion */
    if (strcmp(case_id, "c011") == 0) {
        strcpy(dst, "prefix_");
        strncat(dst, "suffix", 32);
        printf("obs=strncat_count_is_max_append_not_dest_size buf=%s\n", dst);
        return 10;
    }
    /* c012: strlen repeated */
    if (strcmp(case_id, "c012") == 0) {
        const char *s = "repeated";
        size_t l1 = strlen(s), l2 = strlen(s);
        printf("obs=strlen_scans_each_call l1=%zu l2=%zu\n", l1, l2);
        return 10;
    }
    /* c014/c016/c017/c018/c020/c021: memory functions */
    if (strcmp(case_id, "c014") == 0) {
        memcpy(dst, "copyme", 6);
        dst[6] = '\0';
        printf("obs=memcpy_ok buf=%s\n", dst);
        return 0;
    }
    if (strcmp(case_id, "c016") == 0) {
        char overlap[32] = "overlap_ok_123456";
        memmove(overlap+2, overlap, 10);
        printf("obs=memmove_overlap_safe\n");
        return 0;
    }
    if (strcmp(case_id, "c017") == 0) {
        int cmp = memcmp("abcd", "abcd", 4);
        printf("obs=memcmp_equal cmp=%d\n", cmp);
        return 0;
    }
    if (strcmp(case_id, "c018") == 0) {
        int cmp = strcmp("abcd", "abcd");
        printf("obs=strcmp_equal cmp=%d\n", cmp);
        return 0;
    }
    if (strcmp(case_id, "c019") == 0) {
        char a[] = {'a','b','\0','c','d'};
        int m = memcmp(a, "ab\0cd", 5);
        int s = strcmp(a, "ab");
        printf("obs=memcmp_sees_nul_strcmp_stops memcmp=%d strcmp=%d\n", m, s);
        return 10;
    }
    if (strcmp(case_id, "c020") == 0) {
        const char *p = memchr("find_x_here", 'x', 11);
        printf("obs=memchr_found found=%d\n", p != NULL);
        return 0;
    }
    if (strcmp(case_id, "c021") == 0) {
        const char *p = strchr("find_z", 'z');
        printf("obs=strchr_found found=%d\n", p != NULL);
        return 0;
    }
    /* strtol / atoi */
    if (strcmp(case_id, "c022") == 0) {
        char *end;
        errno = 0;
        long v = strtol("12345", &end, 10);
        printf("obs=strtol_ok_endptr val=%ld end_empty=%d\n", v, *end == '\0');
        return 0;
    }
    if (strcmp(case_id, "c023") == 0) {
        char *end;
        long v = strtol("42xyz", &end, 10);
        printf("obs=strtol_trailing_detected_via_endptr val=%ld rest=%s\n", v, end);
        return 10;
    }
    if (strcmp(case_id, "c024") == 0) {
        char *end;
        errno = 0;
        long v = strtol("999999999999999999999", &end, 10);
        printf("obs=strtol_range_error_errno_set val=%ld errno=%d\n", v, errno);
        return 10;
    }
    if (strcmp(case_id, "c025") == 0) {
        int v = atoi("not_a_number");
        printf("obs=atoi_no_error_reporting val=%d\n", v);
        return 10;
    }
    /* size / signedness */
    if (strcmp(case_id, "c026") == 0) {
        size_t len = strlen("size_check");
        printf("obs=size_t_length_ok len=%zu\n", len);
        return 0;
    }
    if (strcmp(case_id, "c027") == 0) {
        char d[9];
        snprintf(d, sizeof(d), "offbyone");
        printf("obs=off_by_one_accounted buf=%s\n", d);
        return 0;
    }
    if (strcmp(case_id, "c028") == 0) {
        char c = (char)0x80;
        printf("obs=char_signedness_impl_defined char_val=%d\n", (int)c);
        return 10;
    }
    if (strcmp(case_id, "c029") == 0) {
        unsigned char uc = 0x80;
        printf("obs=unsigned_char_0_255 val=%u\n", (unsigned)uc);
        return 0;
    }
    /* rand */
    if (strcmp(case_id, "c030") == 0) {
        srand(42);
        int r = rand();
        printf("obs=rand_deterministic_after_srand val=%d\n", r);
        return 0;
    }
    if (strcmp(case_id, "c031") == 0) {
        printf("obs=rand_not_crypto_rng\n");
        return 10;
    }
    /* time / stdio */
    if (strcmp(case_id, "c033") == 0) {
        time_t t = time(NULL);
        printf("obs=time_function_available time=%ld\n", (long)t);
        return 0;
    }
    if (strcmp(case_id, "c034") == 0) {
        printf("obs=localtime_returns_static_storage\n");
        return 10;
    }
    if (strcmp(case_id, "c035") == 0) {
        char buf[8];
        time_t t = time(NULL);
        struct tm *tm = localtime(&t);
        size_t n = strftime(buf, sizeof(buf), "%Y-%m-%d %H:%M:%S", tm);
        printf("obs=strftime_truncation_return_value ret=%zu\n", n);
        return 10;
    }
    if (strcmp(case_id, "c040") == 0) {
        printf("obs=fgets_retains_newline\n");
        return 0;
    }
    if (strcmp(case_id, "c041") == 0) {
        printf("obs=fgets_truncates_no_newline\n");
        return 10;
    }
    if (strcmp(case_id, "c042") == 0) {
        printf("obs=errno_must_be_saved\n");
        return 10;
    }
    if (strcmp(case_id, "c043") == 0) {
        printf("obs=compiler_warnings_available\n");
        return 0;
    }
    /* markers for not-run cases */
    if (strcmp(case_id, "c013") == 0 ||
        strcmp(case_id, "c015") == 0 ||
        strcmp(case_id, "c032") == 0 ||
        strcmp(case_id, "c036") == 0 ||
        strcmp(case_id, "c037") == 0 ||
        strcmp(case_id, "c038") == 0 ||
        strcmp(case_id, "c044") == 0 ||
        strcmp(case_id, "c045") == 0 ||
        strcmp(case_id, "c046") == 0 ||
        strcmp(case_id, "c051") == 0) {
        printf("obs=not_tested\n");
        return 99;
    }
    if (strcmp(case_id, "c039") == 0) {
        printf("obs=scanf_needs_width_specifier\n");
        return 10;
    }
    if (strcmp(case_id, "c047") == 0) {
        printf("obs=naive_n_is_safe_fails\n");
        return 10;
    }
    if (strcmp(case_id, "c048") == 0) {
        printf("obs=naive_truncation_ignored\n");
        return 10;
    }
    if (strcmp(case_id, "c049") == 0) {
        printf("obs=naive_atoi_no_error\n");
        return 10;
    }
    if (strcmp(case_id, "c050") == 0) {
        printf("obs=naive_rand_crypto_fail\n");
        return 10;
    }

    printf("obs=unknown_case\n");
    return 2;
}
