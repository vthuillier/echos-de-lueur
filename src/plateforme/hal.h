// Couche matérielle commune : la GBA, le web et la 3DS présentent la même "console" au jeu.
#pragma once
// RAPIDE : fonction copiée dans la mémoire rapide de la GBA (32 Ko internes) et compilée en ARM 32 bits.
// La 3DS a aussi un processeur ARM, mais assez rapide pour s'en passer.
#if defined __arm__ && !defined __3DS__
#define PETITE_CONSOLE // la GBA : on y compte chaque cycle
#define RAPIDE __attribute__((section(".iwram"), target("arm"), noinline))
#define MEM_RAPIDE __attribute__((section(".iwbss"), aligned(4)))
#else
#define RAPIDE
#define MEM_RAPIDE
#endif
#ifdef __3DS__
#include <3ds/types.h>
#else
typedef unsigned char u8;
typedef signed char s8;
typedef unsigned short u16;
typedef short s16;
typedef unsigned int u32;
typedef int s32;
typedef unsigned long long u64;
#endif

enum {
    T_A = 1,
    T_B = 2,
    T_SELECT = 4,
    T_START = 8,
    T_DROITE = 16,
    T_GAUCHE = 32,
    T_HAUT = 64,
    T_BAS = 128,
    T_R = 256,
    T_L = 512
};

typedef struct {
    s16 x, y;
    u16 tuile;
    u8 taille, pal, miroir, priorite;
    u8 actif; // 0 caché, 1 normal, 2 transparent : une lueur ou une ombre, selon « voile »
} Sprite;     // taille 0:16x16 1:16x32 2:32x32 3:64x64

#define NB_SPRITES 80
extern u16 palette[512];   // 0-255 décor, 256-511 sprites
extern s32 fondu;          // 0 normal, 16 noir, -16 blanc
extern u32 ecran_ui[4800]; // calque interface 240x160, 4 bits par pixel, en tuiles
extern u8 ui_change;
extern u16 plans[3][1024]; // 0 sol, 1 objets, 2 premier plan
extern u8 plans_changes;
extern s16 decalage_x, decalage_y;
extern s16 ecart_x[3], ecart_y[3]; // glissement propre à chaque plan, en plus du décalage commun
extern u8 lumiere; // 0 : plan 2 normal. 1 à 16 : ses couleurs s'ajoutent à ce qu'il y a derrière
extern s8
    voile; // sprites transparents. 1 à 16 : leurs couleurs s'ajoutent au décor. -1 à -16 : ils l'assombrissent
extern Sprite sprites[NB_SPRITES];
extern u16 touches;
#ifdef __3DS__
enum { RELIEF_TABLEAU, RELIEF_MONDE, RELIEF_COMBAT, RELIEF_MENU };

extern u8 relief; // ce qu'on regarde : la 3DS en déduit la profondeur de chaque plan
#endif
void console_init(void);
#ifdef PETITE_CONSOLE // écrites à la main dans gba_rapide.s
void remplit_mots(u32 *ou, u32 valeur, u32 combien);
u32 ajoute_blocs(const s8 *son, u32 pos, u32 pas, u32 force, u32 *somme, u32 blocs);
#endif
void console_image(void); // affiche puis attend l'image suivante
void charge_decor(const u32 *src, u32 words);
void charge_decor_en(u32 tile, const u32 *src, u32 words);
void charge_sprites(u32 tile, const u32 *src, u32 words);
void charge_sprites_avec(u32 tile, const u32 *src, u32 words); // la même chose, mais visible en même temps que la
                                                               // prochaine image. src doit rester en mémoire
void son_console(s8 *sortie); // écrite par moteur/son.c, appelée par la console : 304 échantillons
void ecrit_sauvegarde(const void *p, u32 n);
void lit_sauvegarde(void *p, u32 n);
void *memcpy(void *, const void *, __SIZE_TYPE__);
void *memset(void *, int, __SIZE_TYPE__);
