#include <stdint.h>
#include <stdio.h>
#include <string.h>

/* Classic Hans Dobbertin / Antoon Bosselaers / Bart Preneel (KU Leuven, 1996)
 * unrolled RIPEMD-128 reference macros — completely independent of loop-based code. */
#define ROL(x, n) (((x) << (n)) | ((x) >> (32 - (n))))
#define F(x, y, z) ((x) ^ (y) ^ (z))
#define G(x, y, z) (((x) & (y)) | (~(x) & (z)))
#define H(x, y, z) (((x) | ~(y)) ^ (z))
#define I(x, y, z) (((x) & (z)) | ((y) & ~(z)))

#define FF(a, b, c, d, x, s)  { (a) += F((b), (c), (d)) + (x); (a) = ROL((a), (s)); }
#define GG(a, b, c, d, x, s)  { (a) += G((b), (c), (d)) + (x) + 0x5a827999UL; (a) = ROL((a), (s)); }
#define HH(a, b, c, d, x, s)  { (a) += H((b), (c), (d)) + (x) + 0x6ed9eba1UL; (a) = ROL((a), (s)); }
#define II(a, b, c, d, x, s)  { (a) += I((b), (c), (d)) + (x) + 0x8f1bbcdcUL; (a) = ROL((a), (s)); }

#define FFF(a, b, c, d, x, s) { (a) += F((b), (c), (d)) + (x); (a) = ROL((a), (s)); }
#define GGG(a, b, c, d, x, s) { (a) += G((b), (c), (d)) + (x) + 0x6d703ef3UL; (a) = ROL((a), (s)); }
#define HHH(a, b, c, d, x, s) { (a) += H((b), (c), (d)) + (x) + 0x5c4dd124UL; (a) = ROL((a), (s)); }
#define III(a, b, c, d, x, s) { (a) += I((b), (c), (d)) + (x) + 0x50a28be6UL; (a) = ROL((a), (s)); }

static void dobbertin_compress(uint32_t MDbuf[4], const uint32_t X[16]) {
    uint32_t aa = MDbuf[0], bb = MDbuf[1], cc = MDbuf[2], dd = MDbuf[3];
    uint32_t aaa = MDbuf[0], bbb = MDbuf[1], ccc = MDbuf[2], ddd = MDbuf[3];

    /* round 1 */
    FF(aa, bb, cc, dd, X[ 0], 11); FF(dd, aa, bb, cc, X[ 1], 14);
    FF(cc, dd, aa, bb, X[ 2], 15); FF(bb, cc, dd, aa, X[ 3], 12);
    FF(aa, bb, cc, dd, X[ 4],  5); FF(dd, aa, bb, cc, X[ 5],  8);
    FF(cc, dd, aa, bb, X[ 6],  7); FF(bb, cc, dd, aa, X[ 7],  9);
    FF(aa, bb, cc, dd, X[ 8], 11); FF(dd, aa, bb, cc, X[ 9], 13);
    FF(cc, dd, aa, bb, X[10], 14); FF(bb, cc, dd, aa, X[11], 15);
    FF(aa, bb, cc, dd, X[12],  6); FF(dd, aa, bb, cc, X[13],  7);
    FF(cc, dd, aa, bb, X[14],  9); FF(bb, cc, dd, aa, X[15],  8);

    /* round 2 */
    GG(aa, bb, cc, dd, X[ 7],  7); GG(dd, aa, bb, cc, X[ 4],  6);
    GG(cc, dd, aa, bb, X[13],  8); GG(bb, cc, dd, aa, X[ 1], 13);
    GG(aa, bb, cc, dd, X[10], 11); GG(dd, aa, bb, cc, X[ 6],  9);
    GG(cc, dd, aa, bb, X[15],  7); GG(bb, cc, dd, aa, X[ 3], 15);
    GG(aa, bb, cc, dd, X[12],  7); GG(dd, aa, bb, cc, X[ 0], 12);
    GG(cc, dd, aa, bb, X[ 9], 15); GG(bb, cc, dd, aa, X[ 5],  9);
    GG(aa, bb, cc, dd, X[ 2], 11); GG(dd, aa, bb, cc, X[14],  7);
    GG(cc, dd, aa, bb, X[11], 13); GG(bb, cc, dd, aa, X[ 8], 12);

    /* round 3 */
    HH(aa, bb, cc, dd, X[ 3], 11); HH(dd, aa, bb, cc, X[10], 13);
    HH(cc, dd, aa, bb, X[14],  6); HH(bb, cc, dd, aa, X[ 4],  7);
    HH(aa, bb, cc, dd, X[ 9], 14); HH(dd, aa, bb, cc, X[15],  9);
    HH(cc, dd, aa, bb, X[ 8], 13); HH(bb, cc, dd, aa, X[ 1], 15);
    HH(aa, bb, cc, dd, X[ 2], 14); HH(dd, aa, bb, cc, X[ 7],  8);
    HH(cc, dd, aa, bb, X[ 0], 13); HH(bb, cc, dd, aa, X[ 6],  6);
    HH(aa, bb, cc, dd, X[13],  5); HH(dd, aa, bb, cc, X[11], 12);
    HH(cc, dd, aa, bb, X[ 5],  7); HH(bb, cc, dd, aa, X[12],  5);

    /* round 4 */
    II(aa, bb, cc, dd, X[ 1], 11); II(dd, aa, bb, cc, X[ 9], 12);
    II(cc, dd, aa, bb, X[11], 14); II(bb, cc, dd, aa, X[10], 15);
    II(aa, bb, cc, dd, X[ 0], 14); II(dd, aa, bb, cc, X[ 8], 15);
    II(cc, dd, aa, bb, X[12],  9); II(bb, cc, dd, aa, X[ 4],  8);
    II(aa, bb, cc, dd, X[13],  9); II(dd, aa, bb, cc, X[ 3], 14);
    II(cc, dd, aa, bb, X[ 7],  5); II(bb, cc, dd, aa, X[15],  6);
    II(aa, bb, cc, dd, X[14],  8); II(dd, aa, bb, cc, X[ 5],  6);
    II(cc, dd, aa, bb, X[ 6],  5); II(bb, cc, dd, aa, X[ 2], 12);

    /* parallel round 1 */
    III(aaa, bbb, ccc, ddd, X[ 5],  8); III(ddd, aaa, bbb, ccc, X[14],  9);
    III(ccc, ddd, aaa, bbb, X[ 7],  9); III(bbb, ccc, ddd, aaa, X[ 0], 11);
    III(aaa, bbb, ccc, ddd, X[ 9], 13); III(ddd, aaa, bbb, ccc, X[ 2], 15);
    III(ccc, ddd, aaa, bbb, X[11], 15); III(bbb, ccc, ddd, aaa, X[ 4],  5);
    III(aaa, bbb, ccc, ddd, X[13],  7); III(ddd, aaa, bbb, ccc, X[ 6],  7);
    III(ccc, ddd, aaa, bbb, X[15],  8); III(bbb, ccc, ddd, aaa, X[ 8], 11);
    III(aaa, bbb, ccc, ddd, X[ 1], 14); III(ddd, aaa, bbb, ccc, X[10], 14);
    III(ccc, ddd, aaa, bbb, X[ 3], 12); III(bbb, ccc, ddd, aaa, X[12],  6);

    /* parallel round 2 */
    HHH(aaa, bbb, ccc, ddd, X[ 6],  9); HHH(ddd, aaa, bbb, ccc, X[11], 13);
    HHH(ccc, ddd, aaa, bbb, X[ 3], 15); HHH(bbb, ccc, ddd, aaa, X[ 7],  7);
    HHH(aaa, bbb, ccc, ddd, X[ 0], 12); HHH(ddd, aaa, bbb, ccc, X[13],  8);
    HHH(ccc, ddd, aaa, bbb, X[ 5],  9); HHH(bbb, ccc, ddd, aaa, X[10], 11);
    HHH(aaa, bbb, ccc, ddd, X[14],  7); HHH(ddd, aaa, bbb, ccc, X[15],  7);
    HHH(ccc, ddd, aaa, bbb, X[ 8], 12); HHH(bbb, ccc, ddd, aaa, X[12],  7);
    HHH(aaa, bbb, ccc, ddd, X[ 4],  6); HHH(ddd, aaa, bbb, ccc, X[ 9], 15);
    HHH(ccc, ddd, aaa, bbb, X[ 1], 13); HHH(bbb, ccc, ddd, aaa, X[ 2], 11);

    /* parallel round 3 */
    GGG(aaa, bbb, ccc, ddd, X[15],  9); GGG(ddd, aaa, bbb, ccc, X[ 5],  7);
    GGG(ccc, ddd, aaa, bbb, X[ 1], 15); GGG(bbb, ccc, ddd, aaa, X[ 3], 11);
    GGG(aaa, bbb, ccc, ddd, X[ 7],  8); GGG(ddd, aaa, bbb, ccc, X[14],  6);
    GGG(ccc, ddd, aaa, bbb, X[ 6],  6); GGG(bbb, ccc, ddd, aaa, X[ 9], 14);
    GGG(aaa, bbb, ccc, ddd, X[11], 12); GGG(ddd, aaa, bbb, ccc, X[ 8], 13);
    GGG(ccc, ddd, aaa, bbb, X[12],  5); GGG(bbb, ccc, ddd, aaa, X[ 2], 14);
    GGG(aaa, bbb, ccc, ddd, X[10], 13); GGG(ddd, aaa, bbb, ccc, X[ 0], 13);
    GGG(ccc, ddd, aaa, bbb, X[ 4],  7); GGG(bbb, ccc, ddd, aaa, X[13],  5);

    /* parallel round 4 */
    FFF(aaa, bbb, ccc, ddd, X[ 8], 15); FFF(ddd, aaa, bbb, ccc, X[ 6],  5);
    FFF(ccc, ddd, aaa, bbb, X[ 4],  8); FFF(bbb, ccc, ddd, aaa, X[ 1], 11);
    FFF(aaa, bbb, ccc, ddd, X[ 3], 14); FFF(ddd, aaa, bbb, ccc, X[11], 14);
    FFF(ccc, ddd, aaa, bbb, X[15],  6); FFF(bbb, ccc, ddd, aaa, X[ 0], 14);
    FFF(aaa, bbb, ccc, ddd, X[ 5],  6); FFF(ddd, aaa, bbb, ccc, X[12],  9);
    FFF(ccc, ddd, aaa, bbb, X[ 2], 12); FFF(bbb, ccc, ddd, aaa, X[13],  9);
    FFF(aaa, bbb, ccc, ddd, X[ 9], 12); FFF(ddd, aaa, bbb, ccc, X[ 7],  5);
    FFF(ccc, ddd, aaa, bbb, X[10], 15); FFF(bbb, ccc, ddd, aaa, X[14],  8);

    /* combine results */
    ddd += cc + MDbuf[1];
    MDbuf[1] = MDbuf[2] + dd + aaa;
    MDbuf[2] = MDbuf[3] + aa + bbb;
    MDbuf[3] = MDbuf[0] + bb + ccc;
    MDbuf[0] = ddd;
}

static void hash_million_a(char out_hex[33]) {
    uint32_t h[4] = {0x67452301UL, 0xefcdab89UL, 0x98badcfeUL, 0x10325476UL};
    uint32_t blk[16];
    for (int i = 0; i < 16; ++i) blk[i] = 0x61616161UL; /* "aaaa" */
    for (int b = 0; b < 1000000 / 64; ++b) dobbertin_compress(h, blk);
    /* Remaining 1000000 % 64 = 0 bytes: pad 0x80 + zeros + bitlen (8,000,000) */
    uint8_t pad[64];
    memset(pad, 0, sizeof(pad));
    pad[0] = 0x80;
    uint64_t bitlen = 8000000ULL;
    memcpy(pad + 56, &bitlen, 8);
    memcpy(blk, pad, 64);
    dobbertin_compress(h, blk);
    uint8_t digest[16];
    memcpy(digest, h, 16);
    for (int i = 0; i < 16; ++i) sprintf(out_hex + 2 * i, "%02x", digest[i]);
    out_hex[32] = '\0';
}

int main(void) {
    char million_hex[33];
    hash_million_a(million_hex);
    int kat_ok = (strcmp(million_hex, "4a7f5723f954eba1216c9d8f6320431f") == 0);
    printf("DOBBERTIN_1996_REF_1M_A_KAT: %s (%s)\n", kat_ok ? "PASS" : "FAIL", million_hex);
    if (!kat_ok) return 1;

    const uint32_t cv[4] = {0xc5b7dfb6UL, 0xa5170825UL, 0x910dd236UL, 0x8e9c7878UL};
    const uint32_t m1[16] = {
        0x7882a67bUL, 0xe718d870UL, 0x1547d40aUL, 0x59d0a228UL,
        0x1c727034UL, 0x287a156fUL, 0xf14c1070UL, 0x3ac3328fUL,
        0x1f5ccc01UL, 0x053cc262UL, 0xdf73de9bUL, 0xa2b44e5cUL,
        0x7140c502UL, 0xb9581bbeUL, 0xe280174aUL, 0x2d9c826cUL
    };
    const uint32_t m2[16] = {
        0x7882a67bUL, 0xe718d870UL, 0x1547d40aUL, 0x59d0a228UL,
        0x1c727034UL, 0x287a156fUL, 0xf14c1070UL, 0x3ac3328fUL,
        0x1f5ccc01UL, 0x053cc262UL, 0xdf73de9bUL, 0xa2b44e5cUL,
        0x7140c502UL, 0xb9581bbeUL, 0x6280174aUL, 0x2d9c826cUL
    };
    uint32_t h1[4], h2[4];
    memcpy(h1, cv, sizeof(cv));
    memcpy(h2, cv, sizeof(cv));
    dobbertin_compress(h1, m1);
    dobbertin_compress(h2, m2);

    printf("DOBBERTIN_REF_OUT_M1: %08x %08x %08x %08x\n", h1[0], h1[1], h1[2], h1[3]);
    printf("DOBBERTIN_REF_OUT_M2: %08x %08x %08x %08x\n", h2[0], h2[1], h2[2], h2[3]);
    int diff_msg = (memcmp(m1, m2, sizeof(m1)) != 0);
    int eq_out   = (memcmp(h1, h2, sizeof(h1)) == 0);
    printf("M1 != M2: %s | 128-BIT FULL-64-STEP COLLISION: %s\n",
           diff_msg ? "PASS" : "FAIL", eq_out ? "PASS" : "FAIL");
    return (diff_msg && eq_out) ? 0 : 1;
}
