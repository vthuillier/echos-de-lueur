// Version WebAssembly : la même console, dessinée en logiciel dans une image 240x160.
#include "hal.h"
#define EXP(n) __attribute__((export_name(#n)))
__attribute__((import_module("env"), import_name("frame"))) void js_frame(void);
__attribute__((import_module("env"), import_name("note"))) void js_note(u32, u32, u32, u32);
__attribute__((import_module("env"), import_name("save"))) void js_save(const void *, u32);
__attribute__((import_module("env"), import_name("load"))) void js_load(void *, u32);
u16 palette[512];
s32 fondu;
u32 ecran_ui[4800];
u8 ui_change;
u16 plans[3][1024];
u8 plans_changes;
s16 decalage_x, decalage_y;
Sprite sprites[NB_SPRITES];
u16 touches;
static u32 bgt[8192], obt[8192], fb[240 * 160];
static u8 stack_async[65536] __attribute__((aligned(16)));

EXP(fb) u32 *w_fb(void) { return fb; }

EXP(astack) u8 *w_as(void) { return stack_async; }

static u16 inkeys;

EXP(input) void w_in(u32 k) { inkeys = k; }

void console_init(void) {}

void charge_decor(const u32 *s, u32 n) { memcpy(bgt, s, n * 4); }

void charge_sprites(u32 t, const u32 *s, u32 n) { memcpy(obt + t * 8, s, n * 4); }

void joue_note(u32 c, u32 h, u32 v, u32 d) { js_note(c, h, v, d); }

void ecrit_sauvegarde(const void *p, u32 n) { js_save(p, n); }

void lit_sauvegarde(void *p, u32 n) { js_load(p, n); }

static u32 rgba[512];
static u16 line[240];

static void bgline(const u16 *m, s32 y, s32 sx, s32 sy) {
    s32 Y = (y + sy) & 255;
    const u16 *row = m + (Y >> 3) * 32;
    for (s32 x = -(sx & 7), c = (sx >> 3); x < 240; x += 8, c++) {
        u32 e = row[c & 31], t = bgt[(e & 1023) * 8 + (Y & 7)];
        if (!t) continue;
        for (s32 i = 0; i < 8; i++, t >>= 4)
            if ((t & 15) && x + i >= 0 && x + i < 240) line[x + i] = (e >> 12) * 16 + (t & 15);
    }
}

static void ligne_sprites(s32 y, int prio) {
    static const u8 W[4] = {16, 16, 32, 64}, H[4] = {16, 32, 32, 64};
    for (int n = NB_SPRITES - 1; n >= 0; n--) {
        Sprite *s = &sprites[n];
        if (!s->actif || s->priorite != prio) continue;
        s32 v = y - s->y, w = W[s->taille];
        if (v < 0 || v >= H[s->taille]) continue;
        for (s32 i = 0; i < w; i++) {
            s32 X = s->x + i;
            if (X < 0 || X >= 240) continue;
            s32 u = s->miroir ? w - 1 - i : i;
            u32 p =
                (obt[((s->tuile + (v >> 3) * (w >> 3) + (u >> 3)) & 1023) * 8 + (v & 7)] >> ((u & 7) * 4)) &
                15;
            if (p) line[X] = 256 + s->pal * 16 + p;
        }
    }
}

void console_image(void) {
    for (int i = 0; i < 512; i++) {
        s32 c = palette[i], r = (c & 31), g = (c >> 5) & 31, b = (c >> 10) & 31;
        r = r << 3 | r >> 2;
        g = g << 3 | g >> 2;
        b = b << 3 | b >> 2;
        if (fondu > 0) {
            r = r * (16 - fondu) >> 4;
            g = g * (16 - fondu) >> 4;
            b = b * (16 - fondu) >> 4;
        } else if (fondu < 0) {
            r += (255 - r) * -fondu >> 4;
            g += (255 - g) * -fondu >> 4;
            b += (255 - b) * -fondu >> 4;
        }
        rgba[i] = 0xFF000000u | b << 16 | g << 8 | r;
    }
    for (s32 y = 0; y < 160; y++) {
        memset(line, 0, 480);
        ligne_sprites(y, 3);
        bgline(plans[0], y, decalage_x, decalage_y);
        bgline(plans[1], y, decalage_x, decalage_y);
        ligne_sprites(y, 2);
        bgline(plans[2], y, decalage_x, decalage_y);
        ligne_sprites(y, 1);
        for (s32 c = 0; c < 30; c++) {
            u32 t = ecran_ui[((y >> 3) * 30 + c) * 8 + (y & 7)];
            if (t)
                for (int i = 0; i < 8; i++, t >>= 4)
                    if (t & 15) line[c * 8 + i] = 240 + (t & 15);
        }
        ligne_sprites(y, 0);
        for (s32 x = 0; x < 240; x++) fb[y * 240 + x] = rgba[line[x]];
    }
    js_frame();
    touches = inkeys;
}

void *memcpy(void *d, const void *s, __SIZE_TYPE__ n) { return __builtin_memcpy(d, s, n); }

void *memset(void *d, int c, __SIZE_TYPE__ n) { return __builtin_memset(d, c, n); }

void jeu(void);

EXP(main) void w_main(void) { jeu(); }
