// Dessine des modèles sans console, pour les juger vite : apercu modeles.bin sortie.ppm colonnes taille angle premier nombre [matieres.pgm]
// Même ombrage que la 3DS : deux tons et un contour.
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { short x, y, z, vide; signed char n[4]; unsigned char c[4]; short m[2]; } Sommet;
typedef struct { unsigned sommets, nb_sommets, indices, nb_indices, nb_contour, peints; } Modele;
int main(int c, char **v) {
    FILE *f = fopen(v[1], "rb");
    fseek(f, 0, 2); long t = ftell(f); rewind(f);
    char *d = malloc(t); fread(d, 1, t, f); fclose(f);
    int n = *(int *)d, col = atoi(v[3]), T = atoi(v[4]), a0 = atoi(v[6]), nb = atoi(v[7]);
    float a = atof(v[5]) * 3.14159f / 180, ca = cosf(a), sa = sinf(a), inc = .2f, ci = cosf(inc), si = sinf(inc);
    unsigned char *M = 0;
    if (c > 8) f = fopen(v[8], "rb"), M = malloc(128 * 1024), fseek(f, -128 * 1024, 2), fread(M, 1, 128 * 1024, f), fclose(f);
    if (nb > n - a0) nb = n - a0;
    int W = col * T, H = (nb + col - 1) / col * T;
    unsigned char *im = malloc(W * H * 3); float *Z = malloc(W * H * 4);
    for (int i = 0; i < W * H; i++) im[i * 3] = 176, im[i * 3 + 1] = 206, im[i * 3 + 2] = 196, Z[i] = -1e9;
    for (int k = 0; k < nb; k++) {
        Modele *m = (Modele *)(d + 4) + a0 + k; Sommet *S = (Sommet *)(d + m->sommets); unsigned short *I = (void *)(d + m->indices);
        float haut = 0, large = 0;
        for (unsigned i = 0; i < m->nb_sommets; i++) { if (S[i].y > haut) haut = S[i].y; float r = hypotf(S[i].x, S[i].z); if (r > large) large = r; }
        float e = T * .88f / fmaxf(haut, 2 * large) ; int ox = k % col * T, oy = k / col * T;
        for (int passe = 0; passe < 2; passe++)
        for (unsigned i = passe ? m->peints : 0; i < (passe ? m->nb_indices : m->nb_contour); i += 3) {
            float P[3][3], L[3], D[3][2]; unsigned char *C[3];
            for (int j = 0; j < 3; j++) {
                Sommet *s = &S[I[i + j]]; float g = passe ? 0 : 4.5f;
                float x = s->x + s->n[0] / 127.f * g, y = s->y + s->n[1] / 127.f * g, z = s->z + s->n[2] / 127.f * g;
                float X = x * ca + z * sa, Q = -x * sa + z * ca;
                float nx = (s->n[0] * ca + s->n[2] * sa) / 127, nz = (-s->n[0] * sa + s->n[2] * ca) / 127, ny = s->n[1] / 127.f;
                P[j][0] = ox + T / 2 + X * e; P[j][1] = oy + T * .95f - (y * ci - Q * si) * e; P[j][2] = (Q * ci + y * si) * e;
                L[j] = -.45f * nx + .7f * ny + .55f * nz; C[j] = s->c;
                D[j][0] = s->m[0] / 2048.f * 128, D[j][1] = (1 - s->m[1] / 16384.f) * 1024;
            }
            float A = (P[1][0] - P[0][0]) * (P[2][1] - P[0][1]) - (P[2][0] - P[0][0]) * (P[1][1] - P[0][1]);
            if (passe ? A >= 0 : A <= 0) continue;
            int x0 = fmaxf(ox, floorf(fminf(P[0][0], fminf(P[1][0], P[2][0])))), x1 = fminf(ox + T - 1, ceilf(fmaxf(P[0][0], fmaxf(P[1][0], P[2][0]))));
            int y0 = fmaxf(oy, floorf(fminf(P[0][1], fminf(P[1][1], P[2][1])))), y1 = fminf(oy + T - 1, ceilf(fmaxf(P[0][1], fmaxf(P[1][1], P[2][1]))));
            for (int y = y0; y <= y1; y++) for (int x = x0; x <= x1; x++) {
                float w[3]; int bon = 1;
                for (int j = 0; j < 3; j++) { float *p = P[(j + 1) % 3], *q = P[(j + 2) % 3];
                    w[j] = ((p[0] - x - .5f) * (q[1] - y - .5f) - (q[0] - x - .5f) * (p[1] - y - .5f)) / A; if (w[j] < 0) bon = 0; }
                if (!bon) continue;
                float z = 0, l = 0; for (int j = 0; j < 3; j++) z += w[j] * P[j][2], l += w[j] * L[j];
                if (z <= Z[y * W + x]) continue;
                Z[y * W + x] = z;
                float s = (l - .08f) / .16f; s = s < 0 ? 0 : s > 1 ? 1 : s;
                float g = 1;
                if (M && passe) { float a = 0, b = 0; for (int j = 0; j < 3; j++) a += w[j] * D[j][0], b += w[j] * D[j][1];
                    int r = b < 0 ? 0 : b > 1023 ? 1023 : b; g = M[r * 128 + ((int)floorf(a) & 127)] / 128.f; }
                for (int q = 0; q < 3; q++) { float u = 0; for (int j = 0; j < 3; j++) u += w[j] * C[j][q];
                    float o = q == 2 ? .82f : .68f; u *= (o + (1.04f - o) * s) * g; im[(y * W + x) * 3 + q] = passe ? (u > 255 ? 255 : u) : (q == 2 ? 48 : q ? 20 : 29); }
            }
        }
    }
    f = fopen(v[2], "wb"); fprintf(f, "P6 %d %d 255\n", W, H); fwrite(im, 3, W * H, f); fclose(f);
}
