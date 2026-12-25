// Version Game Boy Advance : registres réels.
#include "hal.h"
#define R16(a) (*(volatile u16 *)(0x04000000 + (a)))
#define R32(a) (*(volatile u32 *)(0x04000000 + (a)))
#define VRAM 0x06000000
#define AL __attribute__((aligned(4))) // la DMA 32 bits exige des adresses multiples de 4
AL u16 palette[512];
s32 fondu;
MEM_RAPIDE u32 ecran_ui[4800];
u8 ui_change;
AL u16 plans[3][1024];
u8 plans_changes;
s16 decalage_x, decalage_y, ecart_x[3], ecart_y[3];
u8 lumiere;
s8 voile;
MEM_RAPIDE Sprite sprites[NB_SPRITES];
u16 touches;
MEM_RAPIDE static u16 palout[512];
AL static u16 oam[512];
__attribute__((used)) static const char save_id[] __attribute__((aligned(4))) = "SRAM_V113\0\0";
extern void isr(void);

static void dma(const void *s, u32 d, u32 words) {
    R32(0xD4) = (u32)s;
    R32(0xD8) = d;
    R32(0xDC) = words | 0x84000000;
}

void charge_decor(const u32 *s, u32 n) { dma(s, VRAM, n); }

void charge_decor_en(u32 t, const u32 *s, u32 n) { dma(s, VRAM + t * 32, n); }

// Dessins de sprites en attente. La mémoire vidéo change tout de suite, la place et le sens des sprites seulement à
// l'image suivante : sans attendre, un personnage montre pendant une image son nouveau dessin à son ancienne place.
#define ATTENTE_MAX 24
static struct {
    const u32 *s;
    u16 t, n;
} attente[ATTENTE_MAX];
static u8 en_attente;

static void charge_attente(void) {
    for (int i = 0; i < en_attente; i++) dma(attente[i].s, VRAM + 0x10000 + attente[i].t * 32, attente[i].n);
    en_attente = 0;
}

void charge_sprites(u32 t, const u32 *s, u32 n) {
    charge_attente(); // l'ordre des demandes est respecté
    dma(s, VRAM + 0x10000 + t * 32, n);
}

void charge_sprites_avec(u32 t, const u32 *s, u32 n) {
    if (en_attente == ATTENTE_MAX) charge_attente();
    attente[en_attente].s = s;
    attente[en_attente].t = t;
    attente[en_attente++].n = n;
}

void console_init(void) {
    R16(0x204) = 0x4317;
    R16(0) = 0x80;
    for (u32 i = 0; i < 600; i++) ((volatile u16 *)(VRAM + 0xF800))[i + (i / 30) * 2] = i | 0xF000;
    R16(0x08) = 0 | (2 << 2) | (31 << 8);
    R16(0x0A) = 1 | (30 << 8);
    R16(0x0C) = 2 | (29 << 8);
    R16(0x0E) = 3 | (28 << 8);
    *(volatile u32 *)0x03007FFC = (u32)isr;
    R16(0x84) = 0x80;
    R16(0x80) = 0;
    R16(0x82) = 0x0B04; // la voie A au volume maximum, des deux côtés, au rythme de l'horloge 0
    R16(0x88) = 0x4200;
    R16(0x100) = 65536 - 924; // 16777216 / 924 = 18157 échantillons par seconde
    R16(4) = 0x28 | (2 << 8); // interruptions : fin de l'écran, et ligne 2
    R16(0x200) = 5;
    R16(0x208) = 1;
    __asm__ volatile("swi 5" ::: "r0", "r1", "r2", "r3", "memory");
    R16(0x102) = 0x80;
}

// Le son : la DMA envoie seule les échantillons au haut-parleur, 304 par image exactement. Le tampon contient huit
// images de son et se rejoue en boucle. On garde deux images d'avance : un émulateur peu précis peut prendre du retard
// ou oublier une interruption sans que la musique hache. crt0.s appelle « interruption » à chaque interruption.
#define PAR_IMAGE 304
#define IMAGES_SON 8
#define AVANCE 2
static AL s8
    tampon_son[PAR_IMAGE * (IMAGES_SON + 1)]; // la dernière image répète la première : relance en retard
static u8 image_jouee = IMAGES_SON - 1, images_pretes; // prêtes : celle qui joue comprise

static void prepare_son(void) {
    u32 n = (image_jouee + images_pretes) % IMAGES_SON;
    son_console(tampon_son + n * PAR_IMAGE);
    if (!n) memcpy(tampon_son + IMAGES_SON * PAR_IMAGE, tampon_son, PAR_IMAGE);
    images_pretes++;
}

__attribute__((used)) void interruption(u32 causes) {
    if (causes & 1) { // l'écran vient de finir : l'image de son suivante commence
        image_jouee = (image_jouee + 1) % IMAGES_SON;
        if (!image_jouee) {
            R32(0xC4) = 0;
            R32(0xBC) = (u32)tampon_son;
            R32(0xC0) = 0x040000A0;
            R32(0xC4) = 0xB6400000;
        }
        if (images_pretes) images_pretes--;
        if (images_pretes < 2) prepare_son(); // l'autre interruption n'est pas venue : on n'attend plus
    }
    if (causes & 4) // l'écran commence : le moment tranquille pour calculer la suite
        while (images_pretes <= AVANCE) prepare_son();
}

RAPIDE static u32 mixc(u32 c, s32 f) {
    u32 r = c & 31, g = (c >> 5) & 31, b = (c >> 10) & 31;
    if (f > 0) {
        r = r * (16 - f) >> 4;
        g = g * (16 - f) >> 4;
        b = b * (16 - f) >> 4;
    } else {
        r += (31 - r) * -f >> 4;
        g += (31 - g) * -f >> 4;
        b += (31 - b) * -f >> 4;
    }
    return r | g << 5 | b << 10;
}

RAPIDE static void prepare(void) {
    static const u16 shp[4] = {0, 0x8000, 0, 0}, siz[4] = {0x4000, 0x8000, 0x8000, 0xC000};
    for (int i = 0; i < 128; i++) oam[i * 4] = 0x200;
    for (int i = 0; i < NB_SPRITES; i++) {
        Sprite *s = &sprites[i];
        if (!s->actif || s->x <= -64 || s->x >= 240 || s->y <= -64 || s->y >= 160) continue;
        oam[i * 4] = (s->y & 255) | shp[s->taille] | (s->actif == 2 ? 0x400 : 0);
        oam[i * 4 + 1] = (s->x & 511) | siz[s->taille] | (s->miroir ? 0x1000 : 0);
        oam[i * 4 + 2] = s->tuile | (s->priorite << 10) | (s->pal << 12);
    }
    if (fondu)
        for (int i = 0; i < 512; i++) palout[i] = mixc(palette[i], fondu);
    else
        memcpy(palout, palette, 1024);
}

void console_image(void) {
    prepare();
    __asm__ volatile("swi 5" ::: "r0", "r1", "r2", "r3", "memory");
    dma(palout, 0x05000000, 256);
    dma(oam, 0x07000000, 256);
    charge_attente();
    for (int i = 0; i < 3; i++) { // le plan 0 est derrière : c'est le dernier calque de la console
        R16(0x1C - i * 4) = decalage_x + ecart_x[i];
        R16(0x1E - i * 4) = decalage_y + ecart_y[i];
    }
    R16(0x50) = lumiere ? 0x3C42 : 0x3E00; // le plan 2 s'ajoute aux plans 0 et 1, aux sprites et au fond
    R16(0x52) = lumiere ? 0x1000 | lumiere : voile > 0 ? 0x1000 | voile : (16 + voile) << 8;
    R16(0) = 0x1F40;
    if (plans_changes) {
        dma(plans[0], VRAM + 0xE000, 512);
        dma(plans[1], VRAM + 0xE800, 512);
        dma(plans[2], VRAM + 0xF000, 512);
        plans_changes = 0;
    }
    if (ui_change) {
        dma(ecran_ui, VRAM + 0x8000, 4800);
        ui_change = 0;
    }
    touches = ~R16(0x130) & 0x3FF;
}

void ecrit_sauvegarde(const void *p, u32 n) {
    for (u32 i = 0; i < n; i++) ((volatile u8 *)0x0E000000)[i] = ((const u8 *)p)[i];
}

void lit_sauvegarde(void *p, u32 n) {
    for (u32 i = 0; i < n; i++) ((u8 *)p)[i] = ((volatile u8 *)0x0E000000)[i];
}

__attribute__((used)) RAPIDE void *memcpy(void *d, const void *s, __SIZE_TYPE__ n) {
    if (!(((u32)d | (u32)s | n) & 3)) {
        volatile u32 *a = d;
        const u32 *b = s;
        for (n >>= 2; n; n--) *a++ = *b++;
    } else {
        volatile u8 *a = d;
        const u8 *b = s;
        while (n--) *a++ = *b++;
    }
    return d;
}

__attribute__((used)) RAPIDE void *memset(void *d, int c, __SIZE_TYPE__ n) {
    if (!(((u32)d | n) & 3)) {
        volatile u32 *w = d;
        u32 v = (c & 255) * 0x01010101u;
        for (n >>= 2; n >= 8; n -= 8, w += 8) {
            w[0] = v;
            w[1] = v;
            w[2] = v;
            w[3] = v;
            w[4] = v;
            w[5] = v;
            w[6] = v;
            w[7] = v;
        }
        while (n--) *w++ = v;
        return d;
    }
    volatile u8 *a = d;
    while (n--) *a++ = c;
    return d;
}

__attribute__((used)) void __aeabi_memcpy(void *d, const void *s, u32 n) { memcpy(d, s, n); }

__attribute__((used)) void __aeabi_memcpy4(void *d, const void *s, u32 n) { memcpy(d, s, n); }

__attribute__((used)) void __aeabi_memset(void *d, u32 n, int c) { memset(d, c, n); }

__attribute__((used)) void __aeabi_memclr(void *d, u32 n) { memset(d, 0, n); }

__attribute__((used)) void __aeabi_memclr4(void *d, u32 n) { memset(d, 0, n); }
