// Version Nintendo 3DS : la même console, dessinée par la puce graphique, une fois pour chaque œil.
//
// Chaque plan de décor, l'interface et chaque sprite ont leur texture, deux fois plus fine que le dessin d'origine :
// agrandis une fois et demie, les pixels restent nets. On ne redessine dans ces textures que ce qui a changé.
//
// Le relief : chaque couche est posée à une profondeur, en pixels de décalage par œil. Positif, elle est derrière
// l'écran ; zéro, dessus ; négatif, devant. Le haut d'une couche peut être plus loin que son bas : le sol s'éloigne
// comme un plancher.
#include "hal.h"
#include "scene3d.h"
#include <3ds.h>
#include <citro3d.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include "n3ds_shbin.h"

u32 __stacksize__ = 256 * 1024;

u16 palette[512];
s32 fondu;
u32 ecran_ui[4800];
u8 ui_change;
u16 plans[3][1024];
u8 plans_changes;
s16 decalage_x, decalage_y, ecart_x[3], ecart_y[3];
u8 lumiere;
s8 voile;
Sprite sprites[NB_SPRITES];
u16 touches;
s16 stick_x, stick_y;
u8 relief;

// ---- le relief
typedef struct {
    float haut[3], bas[3]; // profondeur du haut et du bas de chaque plan
    float pieds;           // ce que les personnages gagnent vers nous, par rapport au sol sous leurs pieds
    float devant;          // profondeur des sprites passant devant tout le décor
} Relief;

static const Relief RELIEFS[] = {
    [RELIEF_TABLEAU] = {{4, 1.6f, .6f}, {4, 1.6f, .6f}, 0, 0},
    [RELIEF_MONDE] = {{4, 3.6f, 2.6f}, {1.4f, 1, .2f}, .7f, -.8f},
    [RELIEF_COMBAT] = {{5, 3.8f, 1}, {5, .4f, 1}, .6f, -1},
    [RELIEF_MENU] = {{3.5f, 2.5f, 1.5f}, {3.5f, 2.5f, 1.5f}, 0, 0},
};

// ---- les tuiles, et le moment où elles ont changé
static u32 tuiles_decor[8192], tuiles_sprites[8192];
static u32 decor_change[1024], sprite_change[1024], couleurs_changees[32]; // numéro de l'image du changement
static u32 numero_image = 1;
static u16 palette_avant[512], couleurs[32][16];

static void range_tuiles(u32 *ou, u32 *change, u32 t, const u32 *s, u32 mots) {
    for (; mots && t < 1024; t++, s += 8) {
        u32 n = mots < 8 ? mots : 8;
        if (memcmp(ou + t * 8, s, n * 4)) {
            memcpy(ou + t * 8, s, n * 4);
            change[t] = numero_image + 1;
        }
        mots -= n;
    }
}

void charge_decor(const u32 *s, u32 n) {
    range_tuiles(tuiles_decor, decor_change, 0, s, n);
    scene.combat_pret = 0; // le décor de combat, s'il y en avait un, vient de partir
}

void charge_decor_en(u32 t, const u32 *s, u32 n) { range_tuiles(tuiles_decor, decor_change, t, s, n); }

void charge_sprites(u32 t, const u32 *s, u32 n) {
    range_tuiles(tuiles_sprites, sprite_change, t, s, n);
    // un autre dessin prend la place d'un Écho (une tuile seule : ce sont ses paupières)
    for (u32 b = t >> 6; n > 8 && b <= (t + n / 8 - 1) >> 6 && b < 16; b++) scene.dessins[b].echo = -1;
}

void charge_sprites_avec(u32 t, const u32 *s, u32 n) { charge_sprites(t, s, n); } // rien ne s'affiche avant console_image

// ---- les textures
#define COTE_PLAN 512   // 256 pixels du jeu
#define COTE_ATLAS 1024 // 49 cases de 136 : un sprite de 64 pixels, et 4 pixels transparents tout autour
#define CASE 17         // une case, en tuiles de texture
#define CASES 7

static C3D_Tex tex_plan[3], tex_ui, tex_atlas[2];

typedef struct {
    u32 vu;
    u16 entree;
} Fait;

static Fait plan_fait[3][1024];
static u32 ui_fait[4800];

static struct {
    u32 vu;
    u16 tuile;
    u8 taille, pal;
} sprite_fait[NB_SPRITES];

// Dessine une tuile de 8x8, doublée. La puce range ses textures par carrés de 8x8, en zigzag : un pixel du jeu y
// occupe quatre pixels qui se suivent.
static void dessine_tuile(C3D_Tex *tex, u32 X, u32 Y, const u32 *src, const u16 *c, bool mx, bool my) {
    static const u8 ZX[16] = {0, 1, 0, 1, 2, 3, 2, 3, 0, 1, 0, 1, 2, 3, 2, 3},
                    ZY[16] = {0, 0, 1, 1, 0, 0, 1, 1, 2, 2, 3, 3, 2, 2, 3, 3};
    u32 large = tex->width / 8;
    for (int q = 0; q < 4; q++) {
        u32 *d = (u32 *)((u16 *)tex->data + ((Y + (q >> 1)) * large + X + (q & 1)) * 64);
        u32 ligne[4];
        for (int j = 0; j < 4; j++) {
            int y = j + (q >> 1) * 4;
            ligne[j] = src[my ? 7 - y : y];
        }
        for (int m = 0; m < 16; m++) {
            int x = ZX[m] + (q & 1) * 4;
            u32 v = c[ligne[ZY[m]] >> (mx ? 7 - x : x) * 4 & 15];
            v |= v << 16;
            *d++ = v;
            *d++ = v;
        }
    }
}

// La puce lit la mémoire sans passer par le cache du processeur : il faut l'y écrire pour de bon.
static void publie(C3D_Tex *tex, u32 rangee, u32 n) { // en rangées de 8 pixels
    u32 r = tex->width * 8 * 2;
    GSPGPU_FlushDataCache((u8 *)tex->data + rangee * r, n * r);
}

static void prepare_couleurs(void) {
    for (int b = 0; b < 32; b++) {
        if (numero_image > 2 && !memcmp(palette + b * 16, palette_avant + b * 16, 32)) continue;
        memcpy(palette_avant + b * 16, palette + b * 16, 32);
        couleurs_changees[b] = numero_image;
        for (int i = 1; i < 16; i++) { // la couleur 0 est transparente
            u32 c = palette[b * 16 + i];
            couleurs[b][i] = (c & 31) << 11 | (c >> 5 & 31) << 6 | (c >> 10 & 31) << 1 | 1;
        }
    }
}

static void prepare_plan(int p) {
    u32 x0 = (decalage_x + ecart_x[p] - 8) >> 3, y0 = (decalage_y + ecart_y[p]) >> 3;
    for (u32 j = 0; j < 21; j++) {
        u32 y = (y0 + j) & 31;
        bool change = false;
        for (u32 i = 0; i < 32; i++) {
            u32 x = (x0 + i) & 31, e = plans[p][y * 32 + x];
            Fait *f = &plan_fait[p][y * 32 + x];
            if (f->vu && f->entree == e && decor_change[e & 1023] <= f->vu &&
                couleurs_changees[e >> 12] <= f->vu)
                continue;
            f->vu = numero_image;
            f->entree = e;
            dessine_tuile(&tex_plan[p], x * 2, y * 2, tuiles_decor + (e & 1023) * 8, couleurs[e >> 12],
                          e & 1024, e & 2048);
            change = true;
        }
        if (change) publie(&tex_plan[p], y * 2, 2);
    }
}

static void prepare_ui(void) {
    static u32 vu;
    bool tout = couleurs_changees[15] > vu;
    if (!ui_change && !tout) return;
    for (u32 y = 0; y < 20; y++) {
        bool change = false;
        for (u32 x = 0; x < 30; x++) {
            u32 k = (y * 30 + x) * 8;
            if (!tout && !memcmp(ui_fait + k, ecran_ui + k, 32)) continue;
            memcpy(ui_fait + k, ecran_ui + k, 32);
            dessine_tuile(&tex_ui, x * 2, y * 2, ecran_ui + k, couleurs[15], false, false);
            change = true;
        }
        if (change) publie(&tex_ui, y * 2, 2);
    }
    vu = numero_image;
    ui_change = 0;
}

static const u8 LARGEUR[4] = {16, 16, 32, 64}, HAUTEUR[4] = {16, 32, 32, 64};

static void prepare_sprite(int n) {
    const Sprite *s = &sprites[n];
    u32 w = LARGEUR[s->taille] / 8, h = HAUTEUR[s->taille] / 8, b = 16 + (s->pal & 15),
        vu = sprite_fait[n].vu;
    bool bon = vu && sprite_fait[n].tuile == s->tuile && sprite_fait[n].taille == s->taille &&
               sprite_fait[n].pal == s->pal && couleurs_changees[b] <= vu;
    for (u32 i = 0; bon && i < w * h; i++) bon = sprite_change[(s->tuile + i) & 1023] <= vu;
    if (bon) return;
    C3D_Tex *tex = &tex_atlas[n / (CASES * CASES)];
    u32 k = n % (CASES * CASES), X = k % CASES * CASE, Y = k / CASES * CASE;
    static const u32 VIDE[8];
    // un sprite plus petit que le précédent : on efface la tuile qui suit, le lissage la lirait
    for (u32 j = 0; j < 8 && j <= h; j++)
        for (u32 i = 0; i < 8 && i <= w; i++)
            dessine_tuile(tex, X + i * 2, Y + j * 2,
                          i < w && j < h ? tuiles_sprites + ((s->tuile + j * w + i) & 1023) * 8 : VIDE,
                          couleurs[b], false, false);
    publie(tex, Y, CASE);
    sprite_fait[n].vu = numero_image;
    sprite_fait[n].tuile = s->tuile;
    sprite_fait[n].taille = s->taille;
    sprite_fait[n].pal = s->pal;
}

// ---- ce qu'il y a à dessiner, dans l'ordre, du fond vers nous
enum { OPAQUE, AJOUTE, ASSOMBRIT, UNI, MODELE }; // MODELE : un Écho en volume, à la place du sprite « debut »

typedef struct {
    float x, y, p, u, v;
} Sommet;

typedef struct {
    C3D_Tex *tex;
    u32 couleur; // rouge en bas, opacité en haut
    u16 debut, nombre;
    u8 genre;
} Lot;

#define MAX_SOMMETS 1024
#define MAX_LOTS 128
static Sommet *sommets;
static Lot lots[MAX_LOTS];
static int nb_sommets, nb_lots;

static void rectangle(C3D_Tex *tex, int genre, u32 couleur, float x, float y, float w, float h, float haut,
                      float bas, float u, float v, float uw, float vh) {
    if (nb_sommets + 6 > MAX_SOMMETS) return;
    Lot *l = &lots[nb_lots - 1];
    if (!nb_lots || l->tex != tex || l->genre != genre || l->couleur != couleur) {
        if (nb_lots == MAX_LOTS) return;
        l = &lots[nb_lots++];
        *l = (Lot){tex, couleur, nb_sommets, 0, genre};
    }
    // la première rangée d'une texture est tout en haut, à v = 1
    Sommet a = {x, y, haut, u, 1 - v}, b = {x + w, y, haut, u + uw, 1 - v},
           c = {x, y + h, bas, u, 1 - v - vh}, d = {x + w, y + h, bas, u + uw, 1 - v - vh};
    Sommet *s = sommets + nb_sommets;
    s[0] = a, s[1] = b, s[2] = c, s[3] = c, s[4] = b, s[5] = d;
    nb_sommets += 6;
    l->nombre += 6;
}

static u32 gris(int force) { // force : 0 à 16
    u32 g = force * 255 / 16;
    return g | g << 8 | g << 16 | 0xFF000000;
}

static float profondeur_sol(const Relief *r, float y) {
    return r->haut[1] + (r->bas[1] - r->haut[1]) * y / 160;
}

static void ajoute_plan(int p, const Relief *r, float dx, float dy) {
    // la texture se répète : un tour de plus évite les coordonnées négatives
    float u = ((decalage_x + ecart_x[p]) & 255) + 248 - dx, v = ((decalage_y + ecart_y[p]) & 255) - 256 - dy;
    int genre = p == 2 && lumiere ? AJOUTE : OPAQUE;
    rectangle(&tex_plan[p], genre, genre ? gris(lumiere) : ~0u, -8, 0, 256, 160, r->haut[p], r->bas[p],
              u / 256, v / 256, 1, 160 / 256.f);
}

static bool en_volume; // le monde ou le combat est montré en volume : on ne garde du dessin que ce qui flotte devant

// Ce qui reste plat devant une scène en volume : l'interface, le temps qu'il fait, les étincelles, les ondes.
static bool reste_plat(int n) {
    if (scene.genre == SCENE_COMBAT) return !scene3d_combattant(n);
    return n < 8 || (n >= 28 && n < 64);
}

static void ajoute_sprites(int priorite, const Relief *r) {
    for (int n = NB_SPRITES - 1; n >= 0; n--) {
        const Sprite *s = &sprites[n];
        if (!s->actif || s->priorite != priorite || (en_volume && !reste_plat(n))) continue;
        float w = LARGEUR[s->taille], h = HAUTEUR[s->taille];
        float sx = s->x, sy = s->y;
        // une étincelle reste où elle est née, dans le monde comme au combat, quand la caméra bouge
        if (en_volume && (scene.genre == SCENE_MONDE ? n >= 44 : n >= 8)) {
            sx += w / 2, sy += h / 2;
            scene3d_accroche(&sx, &sy);
            sx -= w / 2, sy -= h / 2;
        }
        if (!en_volume && s->actif == 1 && scene3d_portrait_pret(n)) {
            if (nb_lots < MAX_LOTS) lots[nb_lots++] = (Lot){0, 0, n, 0, MODELE};
            continue;
        }
        if (sx <= -w - 24 || sx >= 264 || sy <= -h || sy >= 160) continue;
        int genre = OPAQUE;
        u32 couleur = ~0u;
        if (s->actif == 2) { // une lueur ou une ombre
            int part = lumiere ? lumiere : voile;
            if (!part) continue;
            genre = part > 0 ? AJOUTE : ASSOMBRIT;
            couleur = part > 0 ? gris(part) : (u32)(-part * 255 / 16) << 24;
        }
        float haut = 0, bas = 0; // l'interface reste au niveau de l'écran
        if (genre != OPAQUE && priorite) {
            haut = profondeur_sol(r, s->y); // couchée sur le sol
            bas = profondeur_sol(r, s->y + h);
        } else if (priorite >= 2 || (priorite == 1 && s->taille == 3)) {
            haut = bas = profondeur_sol(r, s->y + h) - r->pieds; // debout
            if (haut < 0) haut = bas = 0;
        } else if (priorite == 1 || relief == RELIEF_COMBAT)
            haut = bas = r->devant;
        prepare_sprite(n);
        int k = n % (CASES * CASES);
        float U = k % CASES * CASE * 8, V = k / CASES * CASE * 8, uw = w * 2 + 2, vh = h * 2 + 2;
        // un demi-pixel de plus tout autour, transparent : les bords sont lissés aussi
        U -= 1, V -= 1;
        if (s->miroir) U += uw, uw = -uw;
        rectangle(&tex_atlas[n / (CASES * CASES)], genre, couleur, sx - .5f, sy - .5f, w + 1, h + 1, haut,
                  bas, U / COTE_ATLAS, V / COTE_ATLAS, uw / COTE_ATLAS, vh / COTE_ATLAS);
    }
}

// Les bandes noires de cinéma vont jusqu'aux bords, comme la scène en volume.
static void prolonge_les_bandes(void) {
    int haut = 0, bas = 0;
    while (haut < 80 && (ecran_ui[(haut >> 3) * 240 + (haut & 7)] & 15) == 15) haut++;
    while (bas < 80 && (ecran_ui[((159 - bas) >> 3) * 240 + ((159 - bas) & 7)] & 15) == 15) bas++;
    u32 c = palette[255], q = 0xFF000000 | (c & 31) << 3 | (c >> 5 & 31) << 11 | (c >> 10 & 31) << 19;
    for (int i = 0; i < 2; i++) {
        if (haut) rectangle(0, UNI, q, i ? 240 : -14, 0, 14, haut, 0, 0, 0, 0, 0, 0);
        if (bas) rectangle(0, UNI, q, i ? 240 : -14, 160 - bas, 14, bas, 0, 0, 0, 0, 0, 0);
    }
}

static void ajoute_interface(const Relief *r) {
    if (en_volume) prolonge_les_bandes();
    rectangle(&tex_ui, OPAQUE, ~0u, 0, 0, 240, 160, 0, 0, 0, 0, 480 / 512.f, 320 / 512.f);
    ajoute_sprites(0, r);
    if (fondu) { // plus large que l'image d'origine : en volume, la scène va jusqu'aux bords
        u32 a = abs(fondu) * 255 / 16;
        rectangle(0, UNI, fondu > 0 ? a << 24 : a << 24 | a << 16 | a << 8 | a, -80, -40, 400, 240, 0, 0, 0, 0, 0,
                  0);
    }
}

static void compose(float curseur) {
    const Relief *r = &RELIEFS[relief];
    nb_sommets = nb_lots = 0;
    if (en_volume) {
        ajoute_sprites(3, r);
        ajoute_sprites(2, r);
        if (scene.genre == SCENE_COMBAT && scene.motif) {
            float x = scene.motif_x, y = scene.motif_y;
            scene3d_accroche(&x, &y);
            ajoute_plan(2, r, x - scene.motif_x, y - scene.motif_y);
        }
        ajoute_sprites(1, r);
        ajoute_interface(r);
        return;
    }
    ajoute_sprites(3, r);
    ajoute_plan(0, r, 0, 0);
    ajoute_plan(1, r, 0, 0);
    ajoute_sprites(2, r);
    ajoute_plan(2, r, 0, 0);
    ajoute_sprites(1, r);
    if (relief == RELIEF_MONDE && curseur > 0) { // la carte s'arrête juste après l'écran : on cache le bord
        float b = r->haut[0] * curseur;
        rectangle(0, UNI, 0xFF000000, 0, 0, b, 160, 0, 0, 0, 0, 0, 0);
        rectangle(0, UNI, 0xFF000000, 240 - b, 0, b, 160, 0, 0, 0, 0, 0, 0);
    }
    ajoute_interface(r);
}

// ---- la puce graphique
#define VERS_ECRAN                                                                                 \
    (GX_TRANSFER_FLIP_VERT(0) | GX_TRANSFER_OUT_TILED(0) | GX_TRANSFER_RAW_COPY(0) |               \
     GX_TRANSFER_IN_FORMAT(GX_TRANSFER_FMT_RGBA8) | GX_TRANSFER_OUT_FORMAT(GX_TRANSFER_FMT_RGB8))
static C3D_RenderTarget *oeil[2];
static shaderProgram_s programme;
static int u_projection, u_cadre;
static C3D_Mtx projection;
static C3D_AttrInfo attributs;
static C3D_BufInfo tampon;
static bool taille_reelle;
static int finesse; // 2 : l'image est calculée deux fois trop haute, puis réduite ; les bords sont lissés

static void prepare_cibles(int f) {
    finesse = f;
    for (int i = 0; i < 2; i++) {
        if (oeil[i]) C3D_RenderTargetDelete(oeil[i]);
        oeil[i] = C3D_RenderTargetCreate(240 * f, 400, GPU_RB_RGBA8, GPU_RB_DEPTH24_STENCIL8); // l'écran est monté couché
        if (!oeil[i] && f > 1) {
            if (i) C3D_RenderTargetDelete(oeil[0]);
            oeil[0] = oeil[1] = 0;
            prepare_cibles(1);
            return;
        }
        C3D_RenderTargetSetOutput(oeil[i], GFX_TOP, i ? GFX_RIGHT : GFX_LEFT,
                                  VERS_ECRAN | GX_TRANSFER_SCALING(f > 1 ? GX_TRANSFER_SCALE_X : GX_TRANSFER_SCALE_NO));
    }
}

static void a_plat(float ox, float oy, float grand, float ecart) { // de quoi dessiner les couches
    C3D_BindProgram(&programme);
    C3D_SetAttrInfo(&attributs);
    C3D_SetBufInfo(&tampon);
    C3D_DepthTest(false, GPU_ALWAYS, GPU_WRITE_COLOR);
    C3D_CullFace(GPU_CULL_NONE);
    C3D_FVUnifMtx4x4(GPU_VERTEX_SHADER, u_projection, &projection);
    C3D_FVUnifSet(GPU_VERTEX_SHADER, u_cadre, ox, oy, grand, ecart);
}

static void dessine_oeil(C3D_RenderTarget *cible, float ecart) {
    float grand = taille_reelle ? 1 : 1.5f, ox = 200 - 120 * grand, oy = 120 - 80 * grand;
    C3D_RenderTargetClear(cible, C3D_CLEAR_ALL, en_volume ? scene3d_fond() : 0x000000FF, 0);
    C3D_FrameDrawOn(cible);
    if (en_volume) {
        C3D_SetScissor(GPU_SCISSOR_DISABLE, 0, 0, 0, 0);
        scene3d_dessine(ecart);
        grand = 1.5f, ox = 20, oy = 0;
    } else
        C3D_SetScissor(GPU_SCISSOR_NORMAL, oy * finesse, ox, (240 - oy) * finesse, 400 - ox);
    a_plat(ox, oy, grand, ecart);
    for (int i = 0; i < nb_lots; i++) {
        const Lot *l = &lots[i];
        if (l->genre == MODELE) {
            scene3d_portrait(l->debut, grand, ecart);
            a_plat(ox, oy, grand, ecart);
            continue;
        }
        C3D_TexEnv *e = C3D_GetTexEnv(0);
        C3D_TexEnvInit(e);
        C3D_TexEnvColor(e, l->couleur);
        if (l->genre == UNI)
            C3D_TexEnvSrc(e, C3D_Both, GPU_CONSTANT, 0, 0);
        else {
            C3D_TexBind(0, l->tex);
            C3D_TexEnvSrc(e, C3D_Both, GPU_TEXTURE0, GPU_CONSTANT, 0);
            C3D_TexEnvFunc(e, C3D_Both, GPU_MODULATE);
        }
        // les couleurs sont déjà multipliées par leur opacité
        C3D_AlphaBlend(GPU_BLEND_ADD, GPU_BLEND_ADD, GPU_ONE,
                       l->genre == AJOUTE ? GPU_ONE : GPU_ONE_MINUS_SRC_ALPHA, GPU_ONE,
                       GPU_ONE_MINUS_SRC_ALPHA);
        C3D_DrawArrays(GPU_TRIANGLES, l->debut, l->nombre);
    }
}

static void prepare_texture(C3D_Tex *t, int cote, GPU_TEXTURE_WRAP_PARAM bord) {
    if (!C3D_TexInit(t, cote, cote, GPU_RGBA5551)) svcBreak(USERBREAK_PANIC);
    memset(t->data, 0, t->size);
    C3D_TexFlush(t);
    C3D_TexSetFilter(t, GPU_LINEAR, GPU_LINEAR);
    C3D_TexSetWrap(t, bord, bord);
}

// ---- le son : l'orchestre stéréo du navigateur, calculé dans un fil qui passe devant le jeu
#define CADENCE 32728 // celle de la puce sonore : rien à convertir
#define PAR_IMAGE (CADENCE / 60)
#define TAMPONS 4
void change_cadence(u32 hz);
float *son_navigateur(int n); // n échantillons à gauche, et 2048 plus loin, n à droite
static ndspWaveBuf tampons[TAMPONS];
static LightEvent son_fini;
static volatile bool son_marche;
static Thread fil_son;

static void son_avance(void *rien) {
    (void)rien;
    LightEvent_Signal(&son_fini);
}

static void joue_le_son(void *rien) {
    (void)rien;
    while (son_marche) {
        for (int i = 0; i < TAMPONS; i++) {
            ndspWaveBuf *t = &tampons[i];
            if (t->status != NDSP_WBUF_DONE && t->status != NDSP_WBUF_FREE) continue;
            const float *s = son_navigateur(PAR_IMAGE);
            for (int k = 0; k < PAR_IMAGE; k++) {
                t->data_pcm16[k * 2] = s[k] * 32000;
                t->data_pcm16[k * 2 + 1] = s[k + 2048] * 32000;
            }
            DSP_FlushDataCache(t->data_pcm16, PAR_IMAGE * 4);
            ndspChnWaveBufAdd(0, t);
        }
        LightEvent_Wait(&son_fini);
    }
}

static bool lance_le_son(void) {
    if (R_FAILED(ndspInit())) return false;
    s16 *m = linearAlloc(TAMPONS * PAR_IMAGE * 4);
    if (!m) return false;
    for (int i = 0; i < TAMPONS; i++) {
        tampons[i].data_pcm16 = m + i * PAR_IMAGE * 2;
        tampons[i].nsamples = PAR_IMAGE;
    }
    change_cadence(CADENCE);
    ndspSetOutputMode(NDSP_OUTPUT_STEREO);
    ndspChnSetFormat(0, NDSP_FORMAT_STEREO_PCM16);
    ndspChnSetRate(0, CADENCE);
    LightEvent_Init(&son_fini, RESET_ONESHOT);
    ndspSetCallback(son_avance, 0);
    son_marche = true;
    s32 rang = 0x30;
    svcGetThreadPriority(&rang, CUR_THREAD_HANDLE);
    fil_son = threadCreate(joue_le_son, 0, 32 * 1024, rang - 1, -2, false);
    return fil_son;
}

// ---- la sauvegarde : un fichier .sav, le même que celui d'un émulateur Game Boy Advance
#define DOSSIER "sdmc:/3ds/echos-de-lueur-3d"
#define AVANT "sdmc:/3ds/echos-de-lueur/echos-de-lueur.sav" // la partie de la version en couches : lue, jamais écrite
#define FICHIER DOSSIER "/echos-de-lueur.sav"
#define TAILLE_SAV 32768

void ecrit_sauvegarde(const void *p, u32 n) {
    static u8 tout[TAILLE_SAV];
    memset(tout, 0, sizeof tout);
    memcpy(tout, p, n);
    mkdir("sdmc:/3ds", 0777);
    mkdir(DOSSIER, 0777);
    // On écrit à côté, puis on remplace : une panne au mauvais moment laisse toujours une partie entière.
    FILE *f = fopen(FICHIER ".neuf", "wb");
    bool bon = f && fwrite(tout, 1, sizeof tout, f) == sizeof tout;
    if (f && fclose(f)) bon = false;
    if (bon) {
        remove(FICHIER);
        bon = !rename(FICHIER ".neuf", FICHIER);
    }
    static const char ECHEC[] = "CARTE SD : \xC9" "CHEC / SD CARD: SAVE FAILED";
    if (!bon)
        avis_console = ECHEC;
    else if (avis_console == ECHEC)
        avis_console = 0;
}

void lit_sauvegarde(void *p, u32 n) {
    memset(p, 0, n);
    FILE *f = fopen(FICHIER, "rb");
    if (!f) f = fopen(FICHIER ".neuf", "rb");
    if (!f) f = fopen(AVANT, "rb");
    if (!f) return;
    if (fread(p, 1, n, f) < n && ferror(f)) memset(p, 0, n);
    fclose(f);
}

// ---- l'écran du bas
u16 bas_pixels[320 * 240];
s16 doigt_x = -1, doigt_y = -1;
const char *avis_console;

void bas_montre(int x, int y, int w, int h) { // l'écran est monté couché : ses rangées sont nos colonnes, de bas en haut
    u16 *f = (u16 *)gfxGetFramebuffer(GFX_BOTTOM, GFX_LEFT, 0, 0);
    for (int i = x; i < x + w; i++) {
        u16 *d = f + i * 240 + 239 - y;
        const u16 *s = bas_pixels + y * 320 + i;
        for (int j = 0; j < h; j++, s += 320) *d-- = *s;
    }
    GSPGPU_FlushDataCache(f + x * 240, w * 480);
}

int lit_plan(int carte, u16 *pixels, int place, int *w, int *h) {
    char nom[32];
    u16 t[2];
    snprintf(nom, sizeof nom, "romfs:/plan%d.bin", carte);
    FILE *f = fopen(nom, "rb");
    if (!f) return 0;
    bool bon = fread(t, 2, 2, f) == 2 && t[0] * t[1] <= place && fread(pixels, 2, t[0] * t[1], f) == (size_t)(t[0] * t[1]);
    fclose(f);
    *w = t[0], *h = t[1];
    return bon;
}

// ---- la console
void console_init(void) {
    osSetSpeedupEnable(true); // les New 3DS vont trois fois plus vite
    gfxInit(GSP_BGR8_OES, GSP_RGB565_OES, false);
    gfxSetDoubleBuffering(GFX_BOTTOM, false);
    gfxSet3D(true);
    C3D_Init(C3D_DEFAULT_CMDBUF_SIZE);
#ifndef FINESSE
#define FINESSE 2 // 1 dans les essais : l'émulateur va plus vite
#endif
    prepare_cibles(FINESSE);
    DVLB_s *code = DVLB_ParseFile((u32 *)n3ds_shbin, n3ds_shbin_size);
    shaderProgramInit(&programme);
    shaderProgramSetVsh(&programme, &code->DVLE[0]);
    C3D_BindProgram(&programme);
    u_projection = shaderInstanceGetUniformLocation(programme.vertexShader, "projection");
    u_cadre = shaderInstanceGetUniformLocation(programme.vertexShader, "cadre");
    Mtx_OrthoTilt(&projection, 0, 400, 240, 0, 1, -1, true);
    sommets = linearAlloc(MAX_SOMMETS * sizeof(Sommet));
    AttrInfo_Init(&attributs);
    AttrInfo_AddLoader(&attributs, 0, GPU_FLOAT, 3);
    AttrInfo_AddLoader(&attributs, 1, GPU_FLOAT, 2);
    BufInfo_Init(&tampon);
    BufInfo_Add(&tampon, sommets, sizeof(Sommet), 2, 0x10);
    for (int i = 0; i < 3; i++) prepare_texture(&tex_plan[i], COTE_PLAN, GPU_REPEAT);
    prepare_texture(&tex_ui, COTE_PLAN, GPU_CLAMP_TO_EDGE);
    for (int i = 0; i < 2; i++) prepare_texture(&tex_atlas[i], COTE_ATLAS, GPU_CLAMP_TO_EDGE);
    if (!scene3d_init()) avis_console = "Mod\xE8" "les 3D absents / no 3D models";
    if (!lance_le_son()) avis_console = "Pas de son : L + Bas + SELECT, Miscellaneous, Dump DSP firmware";
}

#ifdef TEST // sur l'écran du bas : où en est le robot, et le temps de calcul d'une image (16,7 ms au plus)
extern volatile u32 bilan[256];

#ifdef POSE
#define PAUSE POSE
#else
#define PAUSE 300
#endif
static void mesure(u64 debut, u64 fin) {
    static u64 avant;
    static u32 pire_jeu, pire_dessin, somme_jeu, somme_dessin, lentes, n;
    u32 jeu = avant ? (debut - avant) / (CPU_TICKS_PER_MSEC / 100) : 0,
        dessin = (fin - debut) / (CPU_TICKS_PER_MSEC / 100); // en centièmes de milliseconde
    if (jeu > pire_jeu) pire_jeu = jeu;
    if (dessin > pire_dessin) pire_dessin = dessin;
    somme_jeu += jeu, somme_dessin += dessin, lentes += jeu + dessin > 1670;
    if (++n == PAUSE) {
        static char t[100];
        snprintf(t, sizeof t, "%lu/%lu %lu/%lu im %lu tri %lu but %lu c %lu cb %lu es %lu an %lx/%lu %lx", somme_jeu / n,
                 pire_jeu, somme_dessin / n, pire_dessin, numero_image, scene3d_triangles, bilan[2],
                 bilan[4], bilan[8], bilan[13], bilan[14], bilan[15], bilan[10]);
        avis_console = t;
        pire_jeu = pire_dessin = somme_jeu = somme_dessin = lentes = n = 0;
    }
    avant = svcGetSystemTick();
}
#endif

static void quitte(void) {
    if (fil_son) {
        son_marche = false;
        LightEvent_Signal(&son_fini);
        threadJoin(fil_son, U64_MAX);
        ndspExit();
    }
    C3D_Fini();
    gfxExit();
    exit(0);
}

// Le stick sert tel quel à marcher ; dans les menus, il devient une seule direction franche, la plus poussée.
static void lit_le_stick(void) {
    static bool tenu, debout;
    circlePosition s;
    hidCircleRead(&s);
    stick_x = s.dx * 100 / 145; // la butée est vers 150
    stick_y = -s.dy * 100 / 145;
    int ax = abs(stick_x), ay = abs(stick_y), fort = ax > ay ? ax : ay;
    bool avant = tenu;
    tenu = fort > (tenu ? 35 : 50); // pour lâcher, il faut revenir plus près du centre : pas de sursaut
    if (!tenu) return;
    if (!avant)
        debout = ay > ax;
    else if (debout ? ax * 2 > ay * 3 : ay * 2 > ax * 3)
        debout = !debout;
    touches |= debout ? stick_y < 0 ? T_HAUT : T_BAS : stick_x < 0 ? T_GAUCHE : T_DROITE;
}

void console_image(void) {
    if (!aptMainLoop()) quitte();
#ifdef SAUTE // pour les essais longs : le jeu avance, mais on ne montre qu'une image sur SAUTE
    static u32 cachees;
    if (++cachees % SAUTE) {
        hidScanInput();
        touches = hidKeysHeld() & 0x3FF; // sinon le robot garde la touche d'avant, et file droit jusqu'au mur
        return;
    }
#endif
    float curseur = osGet3DSliderState(), gauche = -curseur;
#ifdef TEST // L ou R : l'écran de gauche montre ce que voit un seul œil, relief au plus fort
    if (hidKeysHeld() & (KEY_L | KEY_R)) curseur = 1, gauche = hidKeysHeld() & KEY_L ? -1 : 1;
#endif
#ifdef TEST
    u64 debut = svcGetSystemTick();
#endif
    if (finesse > 1 && scene3d_peine) prepare_cibles(1), scene3d_peine = false;
    C3D_FrameBegin(C3D_FRAME_SYNCDRAW); // attend l'écran, et que la puce ait fini : ses textures sont à nous
#ifdef TEST
    u64 attente = svcGetSystemTick() - debut;
#endif
    numero_image++;
    prepare_couleurs();
    for (int i = 0; i < 3; i++) prepare_plan(i);
    prepare_ui();
    en_volume = scene3d_prepare();
    compose(curseur);
    GSPGPU_FlushDataCache(sommets, nb_sommets * sizeof(Sommet));
    dessine_oeil(oeil[0], gauche);
    if (curseur > 0) dessine_oeil(oeil[1], curseur);
    C3D_FrameEnd(0);
#ifdef TEST
    mesure(debut, svcGetSystemTick() - attente);
#endif
    plans_changes = 0;
    hidScanInput();
    u32 k = hidKeysHeld();
    if (hidKeysDown() & KEY_X) taille_reelle = !taille_reelle;
    touchPosition doigt;
    hidTouchRead(&doigt);
    doigt_x = k & KEY_TOUCH ? doigt.px : -1;
    doigt_y = k & KEY_TOUCH ? doigt.py : -1;
    touches = k & 0x3FF; // les dix boutons de la Game Boy Advance portent les mêmes numéros
    lit_le_stick();
}

void jeu(void);

int main(void) {
    jeu();
    return 0;
}
