// Le monde et les combats en volume.
//
// Les modèles viennent de build/romfs, écrits par tools/modeles3d.py. Une unité vaut une case de la carte : x va
// vers l'est, y vers le haut, z vers le sud. Chaque objet est dessiné deux fois : ses faces, en deux tons, puis son
// envers un peu gonflé et sombre, qui dépasse tout autour et fait le contour.
#include "scene3d.h"
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <tex3ds.h>
#include "scene3d_shbin.h"

Scene scene;

typedef struct {
    s16 x, y, z, rien;
    s8 nx, ny, nz, os;
    u8 r, v, b, lueur;
    s16 mu, mv; // place dans la planche des matières ; zéro : rien
} Sommet3;

typedef struct {
    u32 sommets, nb_sommets, indices, nb_indices, nb_contour, peints; // peints : rang du premier indice à peindre ; avant, il n'y a que du contour
} Modele;

enum { SOL, DECOR, VITRES, EAU };

typedef struct {
    Modele m;
    s16 min[3], max[3];
    u32 genre;
} Morceau;

typedef struct {
    u16 nb_morceaux, nb_lumieres, ailes, rien;
    s16 axe[3]; // des ailes du moulin
    u16 est, nord, large, haut;
    u8 eau[4], ecume[4], brille; // brille : l'eau luit (lave), ou le lieu est à l'intérieur
    u8 fin[17];
} Entete;

typedef struct {
    s16 x, y, z, sorte; // 0 petit halo, 1 grand halo, 2 cheminée
} Lumiere;

typedef struct {
    int numero;
    Entete *e;
    Morceau *morceaux;
    Lumiere *lumieres;
    C3D_Tex sol, eau;
    bool a_sol;
} Lieu;

static Lieu monde = {.numero = -1}, arene = {.numero = -1};
static u8 *gens; // tous les personnages, en mémoire
static const Modele *fiche_gens;
static int nb_gens;
static FILE *fichier_echos;
static Modele *fiche_echos;
static int nb_echos;
static bool pret;
u32 scene3d_triangles; // demandés à la puce depuis le début de l'image
bool scene3d_peine;
static bool sobre;     // la puce peine : le décor perd son contour, les personnages gardent le leur

#define NB_MORCEAUX 25 // d'Échos nés d'un mot, à la fin du fichier
#define NB_CASIERS 10
static struct {
    int echo;
    const u16 *teintes;
    u8 *donnees;
    u32 vu, place;
    Modele m;
} casiers[NB_CASIERS];

static shaderProgram_s programme;
static int u_projection, u_soleil, u_teinte, u_eclat, u_lampe, u_flamme, u_sol, u_matiere, u_reglage, u_os;
static C3D_AttrInfo attributs;
static C3D_Tex tex_rampe;
static C3D_Tex planches[2]; // les matières : celles du décor et des gens, puis celles des Échos (tools/matieres.py)
static u8 *formes; // disque de lumière, point d'exclamation
static Modele disque, exclamation;

// ---- caméra
static struct {
    C3D_Mtx vue;
    float champ, focale, ecart, pres, loin, f;
} camera;

static float nuit; // 0 jour, 1 nuit noire
static float teinte[3];
static u32 horloge_eau;

// ---------------------------------------------------------------- fichiers

static void *lit_tout(const char *nom, u32 *taille) {
    FILE *f = fopen(nom, "rb");
    if (!f) return 0;
    fseek(f, 0, SEEK_END);
    u32 n = ftell(f);
    rewind(f);
    void *p = linearAlloc(n);
    if (p && fread(p, 1, n, f) != n) linearFree(p), p = 0;
    fclose(f);
    if (p) GSPGPU_FlushDataCache(p, n);
    if (taille) *taille = n;
    return p;
}

static u32 zigzag(u32 x, u32 y) { // rang d'un pixel dans un carré de 8x8
    return (x & 1) | (y & 1) << 1 | (x & 2) << 1 | (y & 2) << 2 | (x & 4) << 2 | (y & 4) << 3;
}

static void point(C3D_Tex *t, u32 x, u32 y, u32 r, u32 v, u32 b, u32 a) {
    ((u32 *)t->data)[((y >> 3) * (t->width >> 3) + (x >> 3)) * 64 + zigzag(x & 7, y & 7)] = r << 24 | v << 16 | b << 8 | a;
}

// L'eau : des mailles claires, comme la lumière au fond d'une piscine. L'image se répète sans couture.
static void peint_eau(Lieu *l) {
    static u8 motif[64][64];
    static bool fait;
    if (!fait) {
        static const u8 P[12][2] = {{5, 7},   {22, 3},  {41, 9},  {57, 20}, {12, 25}, {31, 22},
                                    {47, 34}, {3, 43},  {21, 41}, {35, 52}, {55, 51}, {13, 58}};
        for (int y = 0; y < 64; y++)
            for (int x = 0; x < 64; x++) {
                float a = 1e9f, b = 1e9f;
                for (int i = 0; i < 12; i++) {
                    int dx = abs(x - P[i][0]), dy = abs(y - P[i][1]);
                    if (dx > 32) dx = 64 - dx;
                    if (dy > 32) dy = 64 - dy;
                    float d = sqrtf(dx * dx + dy * dy);
                    if (d < a)
                        b = a, a = d;
                    else if (d < b)
                        b = d;
                }
                float t = 1.25f - (b - a) * .55f;
                motif[y][x] = t < 0 ? 0 : t > 1 ? 255 : t * 255;
            }
        fait = true;
    }
    for (int y = 0; y < 64; y++)
        for (int x = 0; x < 64; x++) {
            int t = motif[y][x] * 5 >> 3, c[3];
            for (int i = 0; i < 3; i++) c[i] = l->e->eau[i] + (l->e->ecume[i] - l->e->eau[i]) * t / 255;
            point(&l->eau, x, y, c[0], c[1], c[2], 185 + t / 4);
        }
    C3D_TexFlush(&l->eau);
}

static void oublie(Lieu *l) {
    if (l->e) linearFree(l->e);
    if (l->a_sol) C3D_TexDelete(&l->sol);
    l->e = 0;
    l->a_sol = false;
    l->numero = -1;
}

static bool lit_image(const char *nom, C3D_Tex *t, GPU_TEXTURE_WRAP_PARAM largeur) {
    FILE *f = fopen(nom, "rb");
    if (!f) return false;
    Tex3DS_Texture q = Tex3DS_TextureImportStdio(f, t, 0, false);
    fclose(f);
    if (!q) return false;
    Tex3DS_TextureFree(q);
    C3D_TexSetFilter(t, GPU_LINEAR, GPU_LINEAR);
    C3D_TexSetFilterMipmap(t, GPU_LINEAR);
    C3D_TexSetWrap(t, largeur, GPU_CLAMP_TO_EDGE);
    return true;
}

static bool ouvre(Lieu *l, int numero) {
    if (l->numero == numero) return l->e;
    oublie(l);
    l->numero = numero; // même en cas d'échec : on n'essaie pas à chaque image
    char nom[40];
    snprintf(nom, sizeof nom, "romfs:/carte%d.bin", numero);
    l->e = lit_tout(nom, 0);
    if (!l->e) return false;
    l->morceaux = (Morceau *)(l->e + 1);
    l->lumieres = (Lumiere *)(l->morceaux + l->e->nb_morceaux);
    snprintf(nom, sizeof nom, "romfs:/sol%d.t3x", numero);
    l->a_sol = lit_image(nom, &l->sol, GPU_CLAMP_TO_EDGE);
    peint_eau(l);
    return true;
}

// Un Écho irisé : chaque couleur du modèle glisse comme sa plus proche voisine dans la palette d'origine.
static void colore(u8 *donnees, const Modele *m, const u16 *de, const u16 *vers) {
    Sommet3 *s = (Sommet3 *)donnees;
    u32 avant = 0;
    int d[3] = {0};
    for (u32 i = 0; i < m->nb_sommets; i++, s++) {
        u32 c = s->r | s->v << 8 | s->b << 16;
        if (!i || c != avant) {
            int mieux = 1 << 30, k = 1;
            for (int j = 1; j < 16; j++) {
                int r = (de[j] & 31) * 8 - s->r, v = (de[j] >> 5 & 31) * 8 - s->v, b = (de[j] >> 10 & 31) * 8 - s->b,
                    e = r * r + v * v + b * b;
                if (e < mieux) mieux = e, k = j;
            }
            for (int j = 0; j < 3; j++) d[j] = ((vers[k] >> j * 5 & 31) - (de[k] >> j * 5 & 31)) * 8;
            avant = c;
        }
        int r = s->r + d[0], v = s->v + d[1], b = s->b + d[2];
        s->r = r < 0 ? 0 : r > 255 ? 255 : r;
        s->v = v < 0 ? 0 : v > 255 ? 255 : v;
        s->b = b < 0 ? 0 : b > 255 ? 255 : b;
    }
}

// Les modèles qui composent un Écho : un seul, ou cinq morceaux pour celui qui est né d'un mot.
static int pieces(int echo, int *p) {
    int especes = nb_echos - NB_MORCEAUX;
    if (echo < MODELE_MOT) {
        *p = echo;
        return echo >= 0 && echo < especes;
    }
    p[0] = especes + (echo & 3);
    p[1] = especes + 4 + (echo >> 2 & 7);
    p[2] = especes + 9 + (echo >> 5 & 7);
    p[3] = especes + 14 + (echo >> 8 & 7);
    p[4] = especes + 20 + (echo >> 11 & 7);
    return 5;
}

// Rend le casier où se trouve un Écho, lu dans le jeu s'il le faut. -1 si c'est impossible.
static int casier(int echo, const u16 *de, const u16 *vers) {
    int p[5], np = pieces(echo, p);
    if (!np) return -1;
    if (de == vers) vers = 0;
    int vieux = 0;
    for (int i = 0; i < NB_CASIERS; i++) {
        if (casiers[i].donnees && casiers[i].echo == echo && casiers[i].teintes == vers) {
            casiers[i].vu = scene.image + 1;
            return i;
        }
        if (casiers[i].vu < casiers[vieux].vu) vieux = i;
    }
    Modele m = {0};
    for (int i = 0; i < np; i++) {
        const Modele *q = &fiche_echos[p[i]];
        m.nb_sommets += q->nb_sommets, m.nb_indices += q->nb_indices, m.nb_contour += q->nb_contour, m.peints += q->peints;
    }
    m.indices = m.nb_sommets * sizeof(Sommet3);
    u32 n = m.indices + m.nb_indices * 2;
    if (casiers[vieux].place < n) {
        if (casiers[vieux].donnees) linearFree(casiers[vieux].donnees);
        casiers[vieux].donnees = linearAlloc(n);
        casiers[vieux].place = casiers[vieux].donnees ? n : 0;
        if (!casiers[vieux].donnees) return -1;
    }
    casiers[vieux].echo = -1; // tant que la lecture n'est pas finie
    u8 *d = casiers[vieux].donnees;
    u16 *ou[3] = {(u16 *)(d + m.indices)}; // ceux qui n'ont qu'un contour, ceux qui ont les deux, ceux qu'on peint
    ou[1] = ou[0] + m.peints, ou[2] = ou[0] + m.nb_contour;
    u32 base = 0;
    for (int i = 0; i < np; i++) { // les triangles de même sorte de tous les morceaux se suivent
        const Modele *q = &fiche_echos[p[i]];
        fseek(fichier_echos, q->sommets, SEEK_SET);
        if (fread(d + base * sizeof(Sommet3), sizeof(Sommet3), q->nb_sommets, fichier_echos) != q->nb_sommets) return -1;
        fseek(fichier_echos, q->indices, SEEK_SET);
        const u32 combien[3] = {q->peints, q->nb_contour - q->peints, q->nb_indices - q->nb_contour};
        for (int s = 0; s < 3; s++) {
            if (fread(ou[s], 2, combien[s], fichier_echos) != combien[s]) return -1;
            for (u32 k = 0; k < combien[s]; k++) *ou[s]++ += base;
        }
        base += q->nb_sommets;
    }
    if (vers) colore(d, &m, de, vers);
    GSPGPU_FlushDataCache(d, n);
    casiers[vieux].m = m;
    casiers[vieux].echo = echo;
    casiers[vieux].teintes = vers;
    casiers[vieux].vu = scene.image + 1;
    return vieux;
}

// ---------------------------------------------------------------- mise en route

// Un disque qui s'efface vers le bord, couché ; et un point d'exclamation, debout.
static bool fabrique_formes(void) {
    enum { SEG = 20 };
    formes = linearAlloc(4096);
    if (!formes) return false;
    Sommet3 *s = (Sommet3 *)formes;
    u16 *f = (u16 *)(formes + 2048);
    int n = 0, k = 0;
    s[n++] = (Sommet3){0, 0, 0, 0, 0, 127, 0, 0, 255, 255, 255, 255, 0, 0};
    for (int a = 0; a < 2; a++)
        for (int i = 0; i < SEG; i++) {
            float t = i * 2 * M_PI / SEG, r = a ? 256 : 140;
            s[n++] = (Sommet3){cosf(t) * r, 0, sinf(t) * r, 0, 0, 127, 0, 0, 255, 255, 255, a ? 0 : 110, 0, 0};
        }
    for (int i = 0; i < SEG; i++) {
        int j = (i + 1) % SEG;
        u16 q[9] = {0, 1 + j, 1 + i, 1 + i, 1 + j, 1 + SEG + j, 1 + i, 1 + SEG + j, 1 + SEG + i};
        memcpy(f + k, q, sizeof q);
        k += 9;
    }
    disque = (Modele){0, n, 2048, k, 0, 0};
    int k0 = k, n0 = n;
    static const s16 Y[4][3] = {{70, 190, 34}, {0, 46, 26}}; // bas, haut, demi-largeur
    for (int b = 0; b < 2; b++)
        for (int face = 0; face < 6; face++) {
            for (int c = 0; c < 4; c++) {
                int u = c == 1 || c == 2 ? 1 : -1, v = c > 1 ? 1 : -1, axe = face >> 1, sens = face & 1 ? -1 : 1;
                int p[3];
                p[axe] = sens;
                p[(axe + 1) % 3] = u * sens;
                p[(axe + 2) % 3] = v;
                int large = p[1] < 0 && !b ? Y[b][2] * 5 / 8 : Y[b][2];
                Sommet3 q = {p[0] * large, p[1] > 0 ? Y[b][1] : Y[b][0], p[2] * large, 0, 0, 0, 0, 0, 240, 70, 60, 255, 0, 0};
                *(&q.nx + axe) = sens * 127;
                s[n++] = q;
            }
            u16 q[6] = {n - 4 - n0, n - 3 - n0, n - 2 - n0, n - 4 - n0, n - 2 - n0, n - 1 - n0};
            memcpy(f + k, q, sizeof q);
            k += 6;
        }
    exclamation = (Modele){n0 * sizeof(Sommet3), n - n0, 2048 + k0 * 2, k - k0, k - k0, 0};
    GSPGPU_FlushDataCache(formes, 4096);
    return n * sizeof(Sommet3) <= 2048 && k * 2 <= 2048;
}

bool scene3d_init(void) {
    if (R_FAILED(romfsInit())) return false;
    gens = lit_tout("romfs:/gens.bin", 0);
    fichier_echos = fopen("romfs:/echos.bin", "rb");
    if (!gens || !fichier_echos) return false;
    nb_gens = *(u32 *)gens;
    fiche_gens = (Modele *)(gens + 4);
    u32 n;
    if (fread(&n, 4, 1, fichier_echos) != 1) return false;
    fiche_echos = malloc(n * sizeof(Modele));
    if (!fiche_echos || fread(fiche_echos, sizeof(Modele), n, fichier_echos) != n) return false;
    nb_echos = n;
    if (!fabrique_formes()) return false;

    DVLB_s *code = DVLB_ParseFile((u32 *)scene3d_shbin, scene3d_shbin_size);
    shaderProgramInit(&programme);
    shaderProgramSetVsh(&programme, &code->DVLE[0]);
    shaderInstance_s *v = programme.vertexShader;
    u_projection = shaderInstanceGetUniformLocation(v, "projection");
    u_soleil = shaderInstanceGetUniformLocation(v, "soleil");
    u_teinte = shaderInstanceGetUniformLocation(v, "teinte");
    u_eclat = shaderInstanceGetUniformLocation(v, "eclat");
    u_lampe = shaderInstanceGetUniformLocation(v, "lampe");
    u_flamme = shaderInstanceGetUniformLocation(v, "flamme");
    u_sol = shaderInstanceGetUniformLocation(v, "sol");
    u_matiere = shaderInstanceGetUniformLocation(v, "matiere");
    u_reglage = shaderInstanceGetUniformLocation(v, "reglage");
    u_os = shaderInstanceGetUniformLocation(v, "os");
    AttrInfo_Init(&attributs);
    AttrInfo_AddLoader(&attributs, 0, GPU_SHORT, 4);
    AttrInfo_AddLoader(&attributs, 1, GPU_BYTE, 4);
    AttrInfo_AddLoader(&attributs, 2, GPU_UNSIGNED_BYTE, 4);
    AttrInfo_AddLoader(&attributs, 3, GPU_SHORT, 2);
    for (int i = 0; i < 2; i++) {
        if (!lit_image(i ? "romfs:/matiere1.t3x" : "romfs:/matiere0.t3x", &planches[i], GPU_REPEAT)) return false;
        planches[i].maxLevel = 3; // plus petites, les bandes se mélangeraient
    }

    // la rampe : de l'ombre bleutée à la pleine lumière, presque sans dégradé
    if (!C3D_TexInit(&tex_rampe, 64, 8, GPU_RGBA8)) return false;
    for (int x = 0; x < 64; x++) {
        float t = (x - 30) / 4.f, h = (x - 55) / 3.f; // ombre, puis pleine lumière, puis un reflet
        t = t < 0 ? 0 : t > 1 ? 1 : t;
        h = h < 0 ? 0 : h > 1 ? 1 : h;
        for (int y = 0; y < 8; y++)
            point(&tex_rampe, x, y, 162 + 75 * t + 18 * h, 156 + 81 * t + 18 * h, 206 + 34 * t + 12 * h, 255);
    }
    C3D_TexFlush(&tex_rampe);
    C3D_TexSetFilter(&tex_rampe, GPU_LINEAR, GPU_LINEAR);
    C3D_TexSetWrap(&tex_rampe, GPU_CLAMP_TO_EDGE, GPU_CLAMP_TO_EDGE);
    Lieu *l[] = {&monde, &arene};
    for (int i = 0; i < 2; i++) {
        if (!C3D_TexInit(&l[i]->eau, 64, 64, GPU_RGBA8)) return false;
        C3D_TexSetFilter(&l[i]->eau, GPU_LINEAR, GPU_LINEAR);
        C3D_TexSetWrap(&l[i]->eau, GPU_REPEAT, GPU_REPEAT);
    }
    pret = true;
    return true;
}

// ---------------------------------------------------------------- caméra

static void regarde(C3D_FVec oeil, C3D_FVec cible, float champ) {
    Mtx_LookAt(&camera.vue, oeil, cible, FVec3_New(0, 1, 0), false);
    camera.champ = champ;
    camera.f = 1 / tanf(champ / 2);
}

// Du monde à l'écran d'origine, 240x160.
static void projette(float X, float Y, float Z, float *x, float *y) {
    C3D_FVec p = Mtx_MultiplyFVec4(&camera.vue, FVec4_New(X, Y, Z, 1));
    float k = camera.f * 80 / -p.z;
    *x = 120 + p.x * k;
    *y = 80 - p.y * k;
}

// En combat, la caméra est à 2,2 de haut, penchée : où est le sol sous un point de l'écran ?
#define HAUTEUR 2.2f
#define PENTE .278f // radians
#define CHAMP_COMBAT (35 * M_PI / 180)

static void sol_sous(float x, float y, float *X, float *Z, float *distance) {
    float t = tanf(CHAMP_COMBAT / 2) / 80, a = PENTE + atanf((y - 80) * t);
    *Z = -HAUTEUR / tanf(a);
    *distance = HAUTEUR / sinf(a) * cosf(a - PENTE);
    *X = (x - 120) * t * *distance;
}

// La caméra du combat arrive de côté, respire, puis s'approche de celui qui attaque ou de celui qui est touché. Tout
// reste placé d'après sa position de repos : seul le regard bouge.
static void filme_le_combat(float sx, float sy) {
    static u32 vue, debut;
    static float x, y, z;
    if (scene.image - vue > 20) debut = scene.image, x = y = z = 0;
    if (vue != scene.image) {
        float bx = scene.regard == 1 ? .4f : scene.regard == 2 ? -.35f : 0, bz = scene.regard == 1 ? -.75f : scene.regard == 2 ? -.35f : 0;
        x += (bx - x) * .09f;
        y += ((scene.regard ? -.12f : 0) - y) * .09f;
        z += (bz - z) * .09f;
    }
    vue = scene.image;
    float t = scene.image / 60.f, e = 1 - (scene.image - debut) / 100.f;
    e = e < 0 ? 0 : e * e * e;
    float ox = x + sinf(t * .45f) * .16f + 3.4f * e, oy = HAUTEUR + y + sinf(t * .31f) * .05f + 1.1f * e, oz = z - 1.2f * e;
    // il regarde le point du sol que la caméra au repos a au milieu de l'image
    float d = HAUTEUR / sinf(PENTE);
    regarde(FVec3_New(ox + sx, oy + sy, oz), FVec3_New(sx + x * .55f, sy, -d * cosf(PENTE)), CHAMP_COMBAT);
}

static void prepare_la_peche(void);

bool scene3d_prepare(void) {
    scene3d_triangles = 0;
    if (!pret || scene.genre == SCENE_PLATE) return false;
    // Une image dure 16,7 ms. Au bout d'une demi-seconde trop juste, on allège ; on y revient en changeant de lieu.
    static int retard, ou;
    int ici = scene.genre * 256 + scene.carte;
    if (ici != ou) ou = ici, retard = 0, sobre = false;
    retard = C3D_GetDrawingTime() > 15 ? retard + 1 : 0;
    if (retard > 30) { // d'abord le lissage de l'image, puis le contour du décor
        static bool lisse = true;
        sobre = !lisse;
        scene3d_peine = lisse;
        lisse = false;
        retard = 0;
    }
    Lieu *l = scene.genre == SCENE_MONDE ? &monde : &arene;
    if (!ouvre(l, scene.genre == SCENE_MONDE ? scene.carte : 200 + scene.ambiance)) return false;
    for (int i = 0; i < 3; i++) teinte[i] = l == &arene && l->e->brille ? 1 : scene.teinte[i] / 32.f;
    nuit = (28 - scene.teinte[1]) / 11.f;
    if (l == &arene)
        for (int i = 0; i < 3; i++) teinte[i] *= scene.temps[i] / 32.f;
    nuit = nuit < 0 || (l == &arene && l->e->brille) ? 0 : nuit > 1 ? 1 : nuit;
    horloge_eau = scene.image;
    float sx = decalage_x, sy = decalage_y;
    if (scene.genre == SCENE_MONDE) {
        const float D = 17.6f, a = 49 * M_PI / 180;
        float x = (scene.vue_x + 120) / 16.f, z = (scene.vue_y + 80) / 16.f + .2f;
        regarde(FVec3_New(x, D * sinf(a), z + D * cosf(a)), FVec3_New(x, 0, z), 30 * M_PI / 180);
        camera.focale = 14.8f;
        camera.ecart = .48f;
        camera.pres = 6;
        camera.loin = 45;
        for (int i = 0; i < scene.nb_acteurs; i++) // les Échos qui se promènent
            if (scene.acteurs[i].echo >= 0) casier(scene.acteurs[i].echo, 0, 0);
        if (scene.peche.active) prepare_la_peche();
    } else {
        filme_le_combat(sx * .02f, sy * .02f);
        camera.focale = 4.6f;
        camera.ecart = .13f;
        camera.pres = 1.2f;
        camera.loin = 80;
        for (int i = 0; i < 2; i++) casier(scene.camps[i].echo, scene.camps[i].couleurs, scene.camps[i].teintes);
    }
    return true;
}

bool scene3d_combattant(int n) {
    if (scene.genre != SCENE_COMBAT || n < 4 || n > 5) return false;
    const Sprite *s = &sprites[n];
    if (s->taille != 3 || (s->tuile != 320 && s->tuile != 384)) return false;
    const Combattant *c = &scene.camps[s->tuile == 384];
    return casier(c->echo, c->couleurs, c->teintes) >= 0;
}

void scene3d_accroche(float *x, float *y) {
    if (scene.genre == SCENE_MONDE) {
        projette((scene.vue_x + *x) / 16, .5f, (scene.vue_y + *y) / 16 + .5f, x, y);
        return;
    }
    // au combat : à la distance de l'un ou l'autre camp, vu de la caméra au repos
    float X, Z, da, db, t = tanf(CHAMP_COMBAT / 2) / 80, k = (*x - 44) / 140;
    sol_sous(44, 110, &X, &Z, &da);
    sol_sous(184, 72, &X, &Z, &db);
    k = k < 0 ? 0 : k > 1 ? 1 : k;
    float d = da + (db - da) * k, h = (80 - *y) * t * d;
    projette((*x - 120) * t * d, HAUTEUR - d * sinf(PENTE) + h * cosf(PENTE), -d * cosf(PENTE) - h * sinf(PENTE), x, y);
}

static const Combattant *portrait(int n) {
    const Sprite *s = &sprites[n];
    return s->taille == 3 && !(s->tuile & 63) ? &scene.dessins[s->tuile >> 6 & 15] : 0;
}

bool scene3d_portrait_pret(int n) {
    const Combattant *c = pret ? portrait(n) : 0;
    return c && c->couleurs && casier(c->echo, c->couleurs, c->teintes) >= 0;
}

u32 scene3d_fond(void) {
    const Lieu *l = scene.genre == SCENE_MONDE ? &monde : &arene;
    u32 c = 0xFF;
    for (int i = 0; i < 3; i++) {
        int v = l->e->eau[i] * teinte[i];
        c |= (u32)(v > 255 ? 255 : v) << (24 - i * 8);
    }
    return c;
}

// ---------------------------------------------------------------- dessin

static void uni(int ou, float a, float b, float c, float d) { C3D_FVUnifSet(GPU_VERTEX_SHADER, ou, a, b, c, d); }

static void os(int n, const C3D_Mtx *m) { C3D_FVUnifMtx3x4(GPU_VERTEX_SHADER, u_os + n * 3, m); }

static void faces_de(const u8 *base, const Modele *m, u32 debut, u32 n) {
    if (!n) return;
    scene3d_triangles += n / 3;
    C3D_BufInfo *b = C3D_GetBufInfo();
    BufInfo_Init(b);
    BufInfo_Add(b, base + m->sommets, sizeof(Sommet3), 4, 0x3210);
    C3D_DrawElements(GPU_TRIANGLES, n, C3D_UNSIGNED_SHORT, base + m->indices + debut * 2);
}

static void faces(const u8 *base, const Modele *m, u32 n) { faces_de(base, m, 0, n); }

enum { PEINT, CONTOUR, HALO, OMBRE };
static int facon, planche = -1;

static void trame(void) { // la matière éclaire ou assombrit la couleur : son gris moyen ne change rien
    bool oui = facon == PEINT && planche >= 0;
    C3D_TexEnv *e = C3D_GetTexEnv(1);
    C3D_TexEnvInit(e);
    uni(u_matiere, oui ? 1 / 2048.f : 0, oui ? 1 / 16384.f : 0, 0, 0);
    if (!oui) return;
    C3D_TexBind(1, &planches[planche]);
    C3D_TexEnvSrc(e, C3D_RGB, GPU_PREVIOUS, GPU_TEXTURE1, 0);
    C3D_TexEnvFunc(e, C3D_RGB, GPU_MODULATE);
    C3D_TexEnvScale(e, C3D_RGB, GPU_TEVSCALE_2);
}

static void maniere(int m) {
    facon = m;
    trame();
    uni(u_soleil, -.42f, .74f, .52f, m == CONTOUR ? .0016f : 0);
    uni(u_reglage, m == CONTOUR ? .24f : 1, m >= HALO, m < HALO, 0);
    C3D_CullFace(m == CONTOUR ? GPU_CULL_FRONT_CCW : m >= HALO ? GPU_CULL_NONE : GPU_CULL_BACK_CCW);
    if (m < HALO) {
        C3D_DepthTest(true, GPU_GREATER, GPU_WRITE_ALL);
        C3D_AlphaBlend(GPU_BLEND_ADD, GPU_BLEND_ADD, GPU_ONE, GPU_ZERO, GPU_ONE, GPU_ZERO);
    } else {
        C3D_DepthTest(true, GPU_GREATER, GPU_WRITE_COLOR);
        C3D_AlphaBlend(GPU_BLEND_ADD, GPU_BLEND_ADD, GPU_SRC_ALPHA, m == HALO ? GPU_ONE : GPU_ONE_MINUS_SRC_ALPHA, GPU_ZERO,
                       GPU_ONE);
    }
}

static void eclaire(void) { // la lumière de l'heure
    uni(u_teinte, teinte[0], teinte[1], teinte[2], 0);
    uni(u_eclat, 1 - teinte[0], 1 - teinte[1], 1 - teinte[2], 0);
}

static void couleur_unie(float r, float v, float b) {
    uni(u_teinte, r, v, b, 0);
    uni(u_eclat, 0, 0, 0, 0);
}

static void encre(GPU_TEVSRC source, C3D_Tex *t, int unite) {
    planche = -1;
    trame();
    C3D_TexEnv *e = C3D_GetTexEnv(0);
    C3D_TexEnvInit(e);
    if (t) {
        C3D_TexBind(unite, t);
        C3D_TexEnvSrc(e, C3D_Both, source, GPU_PRIMARY_COLOR, 0);
        C3D_TexEnvFunc(e, C3D_Both, GPU_MODULATE);
    } else
        C3D_TexEnvSrc(e, C3D_Both, GPU_PRIMARY_COLOR, 0, 0);
}

static void matieres(int n) { // les deux tons de la lumière, et une planche : 0 décor et gens, 1 Échos
    encre(GPU_TEXTURE0, &tex_rampe, 0);
    planche = n;
    trame();
}

static void peau(const u8 *base, const Modele *m) { // faces, puis contour, avec les mêmes os
    maniere(PEINT);
    faces_de(base, m, m->peints, m->nb_indices - m->peints);
    maniere(CONTOUR);
    faces(base, m, m->nb_contour);
}

// Vrai si une boîte est, même en partie, devant la caméra.
static bool visible(const Morceau *m) {
    int dehors[4] = {0};
    for (int i = 0; i < 8; i++) {
        C3D_FVec p = Mtx_MultiplyFVec4(&camera.vue, FVec4_New((i & 1 ? m->max : m->min)[0] / 256.f, (i & 2 ? m->max : m->min)[1] / 256.f,
                                                            (i & 4 ? m->max : m->min)[2] / 256.f, 1));
        float h = -p.z / camera.f, w = h * 1.7f + .5f;
        dehors[0] += p.x < -w, dehors[1] += p.x > w, dehors[2] += p.y < -h - .3f, dehors[3] += p.y > h + .3f;
    }
    return dehors[0] < 8 && dehors[1] < 8 && dehors[2] < 8 && dehors[3] < 8;
}

static void dessine_disque(float x, float y, float z, float r, float rz, bool debout) {
    C3D_Mtx m;
    Mtx_Identity(&m);
    Mtx_Translate(&m, x, y, z, true);
    if (debout) Mtx_RotateX(&m, 41 * M_PI / 180, true); // face à la caméra
    Mtx_Scale(&m, r, 1, rz);
    os(0, &m);
    faces(formes, &disque, disque.nb_indices);
}

static void dessine_lieu(const Lieu *l) {
    C3D_Mtx m;
    float t = horloge_eau / 60.f;
    Mtx_Identity(&m);
    os(0, &m);
    m.r[0].y = sinf(t * 1.7f) * .1f; // le vent penche les herbes, et moins les arbres
    os(1, &m);
    m.r[0].y = sinf(t * 1.1f) * .016f;
    os(2, &m);
    Mtx_Identity(&m);
    Mtx_Translate(&m, l->e->axe[0] / 256.f, l->e->axe[1] / 256.f, l->e->axe[2] / 256.f, true);
    Mtx_RotateZ(&m, t * .5f, true);
    os(3, &m);
    bool vu[l->e->nb_morceaux];
    for (int i = 0; i < l->e->nb_morceaux; i++) vu[i] = i == l->e->ailes || visible(&l->morceaux[i]);

    const u8 *base = (u8 *)l->e;
    maniere(PEINT);
    matieres(0);
    for (int i = 0; i < l->e->nb_morceaux; i++)
        if (vu[i] && l->morceaux[i].genre == DECOR)
            faces_de(base, &l->morceaux[i].m, l->morceaux[i].m.peints, l->morceaux[i].m.nb_indices - l->morceaux[i].m.peints);
    // les vitres : ciel le jour, lampe la nuit
    couleur_unie(.62f * teinte[0] * (1 - nuit) + nuit, .87f * teinte[1] * (1 - nuit) + .84f * nuit,
                 teinte[2] * (1 - nuit) + .42f * nuit);
    for (int i = 0; i < l->e->nb_morceaux; i++)
        if (vu[i] && l->morceaux[i].genre == VITRES) faces(base, &l->morceaux[i].m, l->morceaux[i].m.nb_indices);
    eclaire();
    maniere(CONTOUR);
    for (int i = 0; i < l->e->nb_morceaux && !sobre; i++)
        if (vu[i] && l->morceaux[i].genre == DECOR) faces(base, &l->morceaux[i].m, l->morceaux[i].m.nb_contour);
    if (!l->a_sol) return;
    maniere(PEINT);
    uni(u_flamme, 0, 0, 0, 0); // le sol a de trop grandes faces pour la lanterne : un halo la remplace
    // la première rangée de l'image est à v = 1
    uni(u_sol, 1.f / l->e->large, (float)l->e->est / l->e->large, -1.f / l->e->haut, 1 - (float)l->e->nord / l->e->haut);
    encre(GPU_TEXTURE1, (C3D_Tex *)&l->sol, 1);
    for (int i = 0; i < l->e->nb_morceaux; i++)
        if (vu[i] && l->morceaux[i].genre == SOL) faces(base, &l->morceaux[i].m, l->morceaux[i].m.nb_indices);
    if (l->e->brille) couleur_unie(1, 1, 1);
    Mtx_Identity(&m);
    Mtx_Translate(&m, 0, sinf(t * 1.3f) * .022f, 0, true); // l'eau monte et descend : la rive avance et recule
    os(0, &m);
    uni(u_sol, .25f, t * .03f + sinf(t * .8f) * .02f, .3f, t * .02f);
    encre(GPU_TEXTURE1, (C3D_Tex *)&l->eau, 1);
    C3D_AlphaBlend(GPU_BLEND_ADD, GPU_BLEND_ADD, GPU_SRC_ALPHA, GPU_ONE_MINUS_SRC_ALPHA, GPU_ZERO, GPU_ONE);
    for (int i = 0; i < l->e->nb_morceaux; i++)
        if (vu[i] && l->morceaux[i].genre == EAU) faces(base, &l->morceaux[i].m, l->morceaux[i].m.nb_indices);
    eclaire();
}

// Une articulation : tourne autour d'un point du corps.
static void articule(int n, const C3D_Mtx *corps, float x, float y, float z, float ax, float az) {
    C3D_Mtx m = *corps;
    Mtx_Translate(&m, x, y, z, true);
    if (ax) Mtx_RotateX(&m, ax, true);
    if (az) Mtx_RotateZ(&m, az, true);
    Mtx_Translate(&m, -x, -y, -z, true);
    os(n, &m);
}

static float angles[18];

static void dessine_acteur(const Acteur *a) {
    float t = horloge_eau / 60.f + a->numero * .7f, x = a->px / 16.f + .5f, z = a->py / 16.f + .6f;
    C3D_Mtx m;
    Mtx_Identity(&m);
    if (a->echo >= 0) {
        int c = casier(a->echo, 0, 0);
        if (c < 0) return;
        float s = sinf(t * 4) * .03f;
        Mtx_Translate(&m, x, 0, z, true);
        Mtx_Scale(&m, .85f * (1 - s), .85f * (1 + s), .85f);
        os(0, &m);
        matieres(1);
        peau(casiers[c].donnees, &casiers[c].m);
        matieres(0);
        return;
    }
    if (a->apparence >= nb_gens - 9) return; // après : le matériel de pêche
    float ex, ey;
    projette(x, .7f, z, &ex, &ey);
    if (ex < -40 || ex > 280 || ey < -30 || ey > 190) return;
    Mtx_Translate(&m, x, a->genre == 2 ? .28f + sinf(t * 2.4f) * .07f : 0, z, true);
    if (a->genre) {
        if (a->genre == 2) Mtx_RotateZ(&m, sinf(t * 1.9f) * .08f, true);
        os(0, &m);
    } else {
        float p = a->anim ? sinf(a->anim * M_PI / 16) : 0, saut = a->anim ? fabsf(p) * .045f : 0;
        Mtx_Translate(&m, 0, saut, 0, true);
        Mtx_RotateY(&m, angles[a->numero % 18], true);
        os(0, &m);
        float r = a->anim ? 0 : sinf(t * 2) * .012f;
        articule(1, &m, 0, .72f, 0, r * 2, p * .035f);
        bool canne = scene.peche.active && !a->numero; // les deux mains sur la canne
        articule(2, &m, -.19f, .62f, 0, canne ? -1 : p * .75f, canne ? .5f : r * 2);
        articule(3, &m, .19f, .62f, 0, canne ? -1.15f : -p * .75f, -r * 2);
        articule(4, &m, -.1f, .36f, 0, -p * .7f, 0);
        articule(5, &m, .1f, .36f, 0, p * .7f, 0);
    }
    peau(gens, &fiche_gens[a->apparence]);
}

static void tourne_les_acteurs(void) { // on se retourne en quelques images
    static const float CAP[4] = {0, M_PI, -M_PI / 2, M_PI / 2};
    static u32 vu;
    static u8 carte;
    bool neuf = carte != scene.carte || scene.image - vu > 2;
    if (vu == scene.image) return;
    vu = scene.image;
    carte = scene.carte;
    for (int i = 0; i < scene.nb_acteurs; i++) {
        float *a = &angles[scene.acteurs[i].numero % 18], d = CAP[scene.acteurs[i].dir & 3];
        if (!scene.acteurs[i].numero && (scene.cap_x || scene.cap_y)) d = atan2f(scene.cap_x, scene.cap_y);
        d -= *a;
        while (d > M_PI) d -= 2 * M_PI;
        while (d < -M_PI) d += 2 * M_PI;
        *a += neuf ? d : d * .35f;
    }
}

// ---- la pêche. Les modèles suivent les personnages dans gens.bin, dans l'ordre de peche() (tools/gens3d.py).
enum { P_CANNE, P_BOUCHON = 3, P_GOUTTE, P_ROND, P_BOTTE, NB_MODELES_PECHE = 9 };
#define EAU_Y -.12f
#define SEG_FIL 14

static struct {
    C3D_FVec bout, bouchon; // du fil
    Sommet3 *fil;           // deux jeux de sommets : la puce lit encore l'un pendant qu'on écrit l'autre
    u32 debut;
} peche;
static Modele modele_fil;

static const Modele *materiel(int n) { return &fiche_gens[nb_gens - NB_MODELES_PECHE + n]; }

static void prepare_la_peche(void) { // le bout de la canne, le bouchon et la courbe du fil
    static const float CANNES3[3][3] = {{.24f, 1.55f, -.75f}, {.16f, 1.3f, 1.25f}, {.16f, .82f, 1.42f}};
    const Peche *q = &scene.peche;
    if (q->saut && q->prise >= 0) casier(q->prise, 0, 0);
    if (!peche.fil) {
        peche.fil = linearAlloc(2 * (SEG_FIL + 1) * 2 * sizeof(Sommet3) + SEG_FIL * 12);
        if (!peche.fil) return;
        u16 *f = (u16 *)(peche.fil + 4 * (SEG_FIL + 1));
        for (int i = 0; i < SEG_FIL; i++) {
            u16 c[6] = {i * 2, i * 2 + 1, i * 2 + 3, i * 2, i * 2 + 3, i * 2 + 2};
            memcpy(f + i * 6, c, sizeof c);
        }
        GSPGPU_FlushDataCache(f, SEG_FIL * 12);
    }
    const float *c = CANNES3[q->pose % 3];
    float a = angles[0], X = scene.acteurs[0].px / 16.f + .5f, Z = scene.acteurs[0].py / 16.f + .6f;
    C3D_FVec b = FVec3_New(X + c[0] * cosf(a) + c[2] * sinf(a), c[1], Z - c[0] * sinf(a) + c[2] * cosf(a));
    float t = q->vol / 26.f, x = q->x / 16.f, z = q->y / 16.f, y = EAU_Y + .02f;
    if (q->bouchon == 0) y += sinf(scene.image * .074f) * .025f;
    if (q->bouchon == 1) y -= .07f;
    if (q->bouchon == 2) y -= .17f;
    C3D_FVec d = FVec3_New(b.x + (x - b.x) * t, b.y + (y - b.y) * t * t + 1.5f * t * (1 - t) * 2, b.z + (z - b.z) * t);
    peche.bout = b;
    peche.bouchon = d;
    int jeu = scene.image & 1;
    Sommet3 *s = peche.fil + jeu * 2 * (SEG_FIL + 1);
    float mou = q->mou / 16.f, L = .016f, ux = d.z - b.z, uz = b.x - d.x, n = sqrtf(ux * ux + uz * uz);
    ux = n > .5f ? ux / n * L : L; // l'épaisseur du fil se voit d'en haut comme de face
    uz = n > .5f ? uz / n * L : 0;
    for (int i = 0; i <= SEG_FIL; i++) {
        float v = i / (float)SEG_FIL, g = 4 * v * (1 - v) * mou * .7f, py = b.y + (d.y + .24f - b.y) * v - g;
        if (py < EAU_Y + .01f && i < SEG_FIL) py = EAU_Y + .01f; // le fil se pose sur l'eau
        float px = b.x + (d.x - b.x) * v, pz = b.z + (d.z - b.z) * v;
        for (int k = 0; k < 2; k++) {
            int e = k ? 1 : -1;
            s[i * 2 + k] = (Sommet3){(px + e * ux) * 256, (py + e * L * .6f) * 256, (pz + e * uz) * 256, 0, 0, 127, 0, 0, 250, 244, 226, 255, 0, 0};
        }
    }
    GSPGPU_FlushDataCache(s, 2 * (SEG_FIL + 1) * sizeof(Sommet3));
    modele_fil = (Modele){jeu * 2 * (SEG_FIL + 1) * sizeof(Sommet3), 2 * (SEG_FIL + 1), 4 * (SEG_FIL + 1) * sizeof(Sommet3), SEG_FIL * 6, 0, 0};
}

static void place(float x, float y, float z, float t, float tour) {
    C3D_Mtx m;
    Mtx_Identity(&m);
    Mtx_Translate(&m, x, y, z, true);
    if (tour) Mtx_RotateY(&m, tour, true);
    Mtx_Scale(&m, t, t, t);
    os(0, &m);
}

static void dessine_la_peche(void) {
    const Peche *q = &scene.peche;
    if (!q->active || !peche.fil) return;
    float X = scene.acteurs[0].px / 16.f + .5f, Z = scene.acteurs[0].py / 16.f + .6f, x = q->x / 16.f, z = q->y / 16.f;
    matieres(0);
    eclaire();
    if (q->saut) { // la prise sort de l'eau et vole vers le héros
        float t = (q->saut - 1) / 30.f, x1 = X + sinf(angles[0]) * .5f, z1 = Z + cosf(angles[0]) * .5f;
        float y = EAU_Y + (1.15f - EAU_Y) * t + 2.6f * t * (1 - t) * 2;
        place(x + (x1 - x) * t, y, z + (z1 - z) * t, q->prise >= 0 ? .7f : 1.1f, t * 2 * M_PI);
        if (q->prise >= 0) {
            int c = casier(q->prise, 0, 0);
            if (c >= 0) matieres(1), peau(casiers[c].donnees, &casiers[c].m);
        } else if (q->prise >= -3)
            peau(gens, materiel(P_BOTTE - 1 - q->prise));
        return;
    }
    place(X, 0, Z, 1, angles[0]);
    peau(gens, materiel(P_CANNE + q->pose % 3));
    if (q->bouchon >= 0) {
        place(peche.bouchon.x, peche.bouchon.y, peche.bouchon.z, 1, 0);
        peau(gens, materiel(P_BOUCHON));
    }
    if (q->fil && q->bouchon >= 0) {
        place(0, 0, 0, 1, 0);
        maniere(PEINT);
        C3D_CullFace(GPU_CULL_NONE);
        faces((u8 *)peche.fil, &modele_fil, modele_fil.nb_indices);
    }
    if (q->gerbe) // des gouttes en couronne
        for (int i = 0; i < 9; i++) {
            float t = (18 - q->gerbe) / 18.f, a = i * .698f, r = .12f + .45f * t;
            place(x + cosf(a) * r, EAU_Y + (i & 1 ? 2.6f : 1.8f) * t * (1 - t), z + sinf(a) * r * .8f, 1.3f - .6f * t, 0);
            maniere(PEINT);
            faces(gens, materiel(P_GOUTTE), materiel(P_GOUTTE)->nb_indices);
        }
    if (q->alerte) {
        eclaire();
        place(x, .32f + .05f * sinf(scene.image * .5f), z, .75f, 0);
        peau(formes, &exclamation);
    }
    encre(0, 0, 0);
    if (q->ombre) { // ce qui rôde sous l'eau
        maniere(OMBRE);
        couleur_unie(.06f, .1f, .24f);
        uni(u_reglage, 1, .75f, 0, 0);
        float ox = x + q->ombre_x / 16.f, sens = q->ombre_x < 0 ? -1 : 1;
        dessine_disque(ox, EAU_Y + .03f, z + .06f, .42f, .17f, false);
        dessine_disque(ox + sens * .38f, EAU_Y + .03f, z + .06f + sinf(scene.image * .3f) * .05f, .17f, .14f, false);
    }
    if (q->ronds) {
        maniere(HALO);
        couleur_unie(.8f, .95f, 1);
        float t = 1 - q->ronds / 24.f;
        uni(u_reglage, 1, .8f * (1 - t), 0, 0);
        for (int k = 0; k < 2; k++) {
            place(x, EAU_Y + .035f, z, .2f + .75f * t * (k ? .55f : 1), 0);
            faces(gens, materiel(P_ROND), materiel(P_ROND)->nb_indices);
        }
    }
    eclaire();
}

static void ombres_et_halos_du_monde(void) {
    encre(0, 0, 0);
    maniere(OMBRE);
    couleur_unie(.12f, .1f, .28f);
    uni(u_reglage, 1, .55f, 0, 0);
    for (int i = 0; i < scene.nb_acteurs; i++) {
        const Acteur *a = &scene.acteurs[i];
        float r = a->genre == 2 ? .24f : .46f;
        dessine_disque(a->px / 16.f + .53f, .03f, a->py / 16.f + .64f, r, r * .75f, false);
    }
    if (scene.ambiance < 7 && scene.teinte[1] > 28) { // l'ombre des nuages qui passent
        uni(u_reglage, 1, .2f, 0, 0);
        for (int i = 0; i < 4; i++) {
            float L = monde.e->large + 12, H = monde.e->haut + 10, t = scene.image / 60.f;
            float x = fmodf(i * 11.3f + t * .45f, L) - 8, z = fmodf(i * 7.7f + t * .12f, H) - 9;
            for (int k = 0; k < 3; k++) dessine_disque(x + k * 1.9f, .05f, z + (k == 1 ? -.6f : .3f), 2.6f, 1.9f, false);
        }
    }
    if (nuit <= 0) return;
    maniere(HALO);
    uni(u_reglage, 1, nuit * .5f, 0, 0);
    for (int i = 0; i < monde.e->nb_lumieres; i++) {
        const Lumiere *l = &monde.lumieres[i];
        if (l->sorte == 2) continue;
        float x = l->x / 256.f, y = l->y / 256.f, z = l->z / 256.f, r = l->sorte ? 1.3f : .75f;
        if (l->sorte == 3)
            couleur_unie(.3f, .85f, .9f); // un cristal
        else
            couleur_unie(1, .7f, .32f);
        dessine_disque(x, y, z + .1f, r, r, true);
        dessine_disque(x, .04f, z + .5f, r * 1.8f, r * 1.3f, false);
    }
    for (int i = 0; i < scene.nb_acteurs; i++)
        if (scene.acteurs[i].genre == 2) {
            const Acteur *a = &scene.acteurs[i];
            couleur_unie(1, .66f, .34f);
            dessine_disque(a->px / 16.f + .5f, .05f, a->py / 16.f + .6f, 3.6f, 3.2f, false);
            dessine_disque(a->px / 16.f + .5f, .9f, a->py / 16.f + .75f, .8f, .8f, true);
        }
}

// Fond tout ce qui suit dans une couleur unie. force : de 0 à 1.
static void eclaircit(u16 c, float force) {
    C3D_TexEnv *e = C3D_GetTexEnv(2);
    C3D_TexEnvInit(e);
    if (force <= 0) return;
    C3D_TexEnvColor(e, (c & 31) * 255 / 31 | (c >> 5 & 31) * 255 / 31 << 8 | (c >> 10 & 31) * 255 / 31 << 16 | (u32)(force * 255) << 24);
    C3D_TexEnvSrc(e, C3D_RGB, GPU_CONSTANT, GPU_PREVIOUS, GPU_CONSTANT);
    C3D_TexEnvOpRgb(e, GPU_TEVOP_RGB_SRC_COLOR, GPU_TEVOP_RGB_SRC_COLOR, GPU_TEVOP_RGB_SRC_ALPHA);
    C3D_TexEnvFunc(e, C3D_RGB, GPU_INTERPOLATE);
}

static void couleur_du_choc(int ou, float force) {
    u16 c = scene.lumiere_choc;
    uni(ou, (c & 31) / 31.f * force, (c >> 5 & 31) / 31.f * force, (c >> 10 & 31) / 31.f * force, 0);
}

static void dessine_combattants(void) {
    for (int passe = 0; passe < 3; passe++) // les ombres, les Échos, puis la lumière des coups
        for (int n = 4; n <= 5; n++) {
            const Sprite *s = &sprites[n];
            if (s->x < -70 || s->x > 270 || s->taille != 3 || (s->tuile != 320 && s->tuile != 384)) continue;
            int k = s->tuile == 384;
            const Combattant *c = &scene.camps[k];
            // la hauteur de repos vient de entre_en_scene() ; au-dessus il saute, en dessous il tombe
            float X, Z, d, repos = k ? 48 : 10, t = scene.image / 60.f + k, chute = c->tombe ? (s->y - repos - 2) / 60.f : 0;
            chute = chute < 0 ? 0 : chute > 1 ? 1 : chute;
            sol_sous(s->x + 32, repos + 62, &X, &Z, &d);
            float choc = c->choc / 24.f, e = c->elan / 24.f;
            if (passe == 2) {
                if (!c->choc && !c->elan) continue;
                encre(0, 0, 0);
                maniere(HALO);
                uni(u_eclat, 0, 0, 0, 0);
                couleur_du_choc(u_teinte, 1);
                float p = c->choc ? 1 - choc : e, r = (k ? .7f : 1) * (.5f + 1.9f * p), force = c->choc ? choc : sinf(e * M_PI) * .5f;
                uni(u_reglage, 1, force * .9f, 0, 0);
                dessine_disque(X, .05f, Z, r * 1.3f, r, false);
                dessine_disque(X, k ? .6f : .95f, Z + .7f, r * .8f, r * .8f, true);
                continue;
            }
            if (!s->actif || chute >= 1) continue;
            if (!passe) {
                encre(0, 0, 0);
                maniere(OMBRE);
                couleur_unie(.12f, .1f, .28f);
                uni(u_reglage, 1, .6f * (1 - chute), 0, 0);
                float r = k ? .55f : .86f;
                dessine_disque(X + r * .12f, .035f, Z, r, r * .7f, false);
                continue;
            }
            int q = casier(c->echo, c->couleurs, c->teintes);
            if (q < 0) continue;
            float saut = (repos - s->y) * d * tanf(CHAMP_COMBAT / 2) / 80, bond = sinf(e * M_PI),
                  souffle = sinf(t * 2.6f) * .022f + sinf(choc * M_PI) * .12f, taille = (k ? .98f : 1.38f) * (1 - chute * .35f);
            if (saut < 0) saut = 0;
            // il prend son élan en se ramassant, puis se jette en avant
            if (e > .72f) souffle -= sinf((1 - e) / .28f * M_PI) * .13f;
            C3D_Mtx m;
            Mtx_Identity(&m);
            Mtx_Translate(&m, X + bond * (k ? .7f : -.7f), saut + bond * .35f, Z + bond * (k ? -.7f : .7f), true);
            Mtx_RotateY(&m, (k ? M_PI - .75f : -.42f) + sinf(t * .7f) * .05f, true);
            Mtx_RotateX(&m, bond * .3f - sinf(choc * M_PI) * .34f, true);
            Mtx_RotateZ(&m, chute * 1.35f, true);
            Mtx_Scale(&m, taille * (1 - souffle), taille * (1 + souffle), taille * (1 - souffle));
            matieres(1);
            eclaire();
            os(0, &m);
            if (c->blanc)
                eclaircit(c->lumiere, c->blanc / 16.f);
            else
                eclaircit(0x7FFF, choc > .75f ? .75f : 0);
            peau(casiers[q].donnees, &casiers[q].m);
            eclaircit(0, 0);
        }
}

static void nappes_de_brume(void) { // elles dérivent, entre et devant les Échos
    encre(0, 0, 0);
    maniere(OMBRE);
    couleur_unie(.93f, .97f, 1);
    for (int i = 0; i < 9; i++) {
        float t = scene.image / 60.f, z = -13.5f + i * 1.15f, L = 9 - z * .5f;
        float x = fmodf(i * 5.3f + t * (.28f + .1f * (i & 1)), 2 * L) - L;
        uni(u_reglage, 1, .34f + .08f * sinf(t * .6f + i), 0, 0);
        dessine_disque(x, .55f + .35f * (i % 3), z, 3.2f + (i & 1), .5f + .15f * (i % 3), true);
    }
    eclaire();
}

// Un Écho seul, au milieu d'un menu ou d'une scène de cinéma, à la place de son dessin de 64 pixels.
void scene3d_portrait(int n, float grand, float ecart) {
    const Sprite *s = &sprites[n];
    const Combattant *c = portrait(n);
    int q = c ? casier(c->echo, c->couleurs, c->teintes) : -1;
    if (q < 0) return;
    // l'écran fait 240 / grand pixels du jeu de haut, et 40 de ces pixels font une unité
    const float D = 7, h = 120 / grand / 40, t = scene.image / 60.f + n * 1.3f;
    C3D_Mtx p, vp, m;
    regarde(FVec3_New(0, 1.75f, D), FVec3_New(0, .72f, 0), 2 * atanf(h / D));
    // le regard reste droit ; toute l'image glisse pour poser l'Écho à sa place
    float kx = (s->x + 32 - 120) / 40.f / D, ky = (80 - s->y - 32) / 40.f / D;
    camera.vue.r[0] = FVec4_Subtract(camera.vue.r[0], FVec4_Scale(camera.vue.r[2], kx));
    camera.vue.r[1] = FVec4_Subtract(camera.vue.r[1], FVec4_Scale(camera.vue.r[2], ky));
    Mtx_PerspStereoTilt(&p, camera.champ, C3D_AspectRatioTop, 1, 20, ecart * .11f, D, false);
    Mtx_Multiply(&vp, &p, &camera.vue);
    C3D_BindProgram(&programme);
    C3D_SetAttrInfo(&attributs);
    C3D_FVUnifMtx4x4(GPU_VERTEX_SHADER, u_projection, &vp);
    uni(u_sol, 0, 0, 0, 0);
    uni(u_lampe, 0, 0, 0, 1);
    uni(u_flamme, 0, 0, 0, 0);
    couleur_unie(1, 1, 1);
    float souffle = sinf(t * 2.6f) * .02f;
    Mtx_Identity(&m);
    Mtx_RotateY(&m, (s->miroir ? -.3f : .3f) + sinf(t * .8f) * .42f, true);
    Mtx_Scale(&m, 1 - souffle, 1 + souffle, 1 - souffle);
    os(0, &m);
    matieres(1);
    eclaircit(c->lumiere, c->blanc / 16.f);
    peau(casiers[q].donnees, &casiers[q].m);
    eclaircit(0, 0);
}

void scene3d_dessine(float ecart) {
    C3D_Mtx p, vp;
    Mtx_PerspStereoTilt(&p, camera.champ, C3D_AspectRatioTop, camera.pres, camera.loin, ecart * camera.ecart, camera.focale, false);
    Mtx_Multiply(&vp, &p, &camera.vue);
    C3D_BindProgram(&programme);
    C3D_SetAttrInfo(&attributs);
    C3D_FVUnifMtx4x4(GPU_VERTEX_SHADER, u_projection, &vp);
    uni(u_sol, 0, 0, 0, 0);
    uni(u_lampe, 0, 0, 0, 1);
    uni(u_flamme, 0, 0, 0, 0);
    eclaire();
    if (scene.genre == SCENE_COMBAT) {
        for (int k = 0; k < 2; k++) // un coup éclaire tout autour de lui
            if (scene.camps[k].choc) {
                uni(u_lampe, k ? -1.35f : 2.3f, .9f, k ? -4.6f : -8, 1 / 30.f);
                couleur_du_choc(u_flamme, scene.camps[k].choc / 24.f);
            }
        eclaircit(0x7FFF, scene.brume ? .22f : 0);
        dessine_lieu(&arene);
        eclaircit(0, 0);
        dessine_combattants();
        if (scene.brume) nappes_de_brume();
    } else {
        float f[3] = {0};
        for (int i = 0; i < scene.nb_acteurs; i++)
            if (scene.acteurs[i].genre == 2 && nuit > 0) {
                uni(u_lampe, scene.acteurs[i].px / 16.f + .5f, 1.2f, scene.acteurs[i].py / 16.f + .9f, 1 / 20.f);
                f[0] = .75f * nuit, f[1] = .5f * nuit, f[2] = .2f * nuit;
            }
        uni(u_flamme, f[0], f[1], f[2], 0);
        tourne_les_acteurs();
        dessine_lieu(&monde);
        uni(u_flamme, f[0], f[1], f[2], 0);
        matieres(0);
        for (int i = 0; i < scene.nb_acteurs; i++) {
            eclaire();
            dessine_acteur(&scene.acteurs[i]);
            if (scene.bulle && scene.acteurs[i].numero == scene.bulle - 1) {
                C3D_Mtx m;
                Mtx_Identity(&m);
                Mtx_Translate(&m, scene.acteurs[i].px / 16.f + .5f, 1.5f + fabsf(sinf(scene.image * .12f)) * .15f,
                              scene.acteurs[i].py / 16.f + .6f, true);
                os(0, &m);
                peau(formes, &exclamation);
            }
        }
        dessine_la_peche();
        ombres_et_halos_du_monde();
    }
}
