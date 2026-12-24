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
extern s16 stick_x, stick_y; // le stick, de -100 à 100, y vers le bas ; ailleurs que sur 3DS, il n'existe pas
extern u16 touches;
#ifdef __3DS__
// Ce que la 3DS montre en volume. Le jeu remplit cette fiche avant chaque image (monde/vue3d.c).
enum { SCENE_PLATE, SCENE_MONDE, SCENE_COMBAT };

typedef struct {
    float px, py;
    s16 echo; // position en pixels de la carte ; echo : -1 pour une personne ou un objet
    u8 numero, dir, anim, apparence, genre; // genre 0 personne, 1 objet, 2 lanterne
} Acteur;

typedef struct {
    s32 echo; // numéro du modèle, -1 : aucun ; à partir de MODELE_MOT, cinq morceaux assemblés
    u8 elan;  // images qui restent à son bond
    u8 tombe; // il n'a plus de forces : il bascule à mesure que son sprite descend
    u8 choc;  // et au coup qu'il vient de prendre
    u8 blanc; // 0 ses vraies couleurs, 16 une silhouette de la couleur « lumiere »
    u16 lumiere;
    const u16 *couleurs, *teintes; // celles du modèle, et les siennes
} Combattant;

#define MODELE_MOT 0x10000 // plus corps | tête << 2 | visage << 5 | ornement << 8 | dos << 11

typedef struct {
    u8 genre, carte, ambiance, nb_acteurs, bulle; // bulle : numéro d'acteur + 1
    u8 combat_pret, motif;                        // décor de combat en place ; une onde de lumière passe
    u8 teinte[3];                                 // 32 : pleine lumière
    float vue_x, vue_y;
    s16 cap_x, cap_y; // où le héros se tourne quand il marche au stick ; 0, 0 : selon sa direction
    u32 image;
    Acteur acteurs[18];
    Combattant camps[2];
    Combattant dessins[16]; // l'Écho vu de face que contient chaque bloc de 64 tuiles, à montrer en volume
    u8 regard, regard_duree; // en combat, la caméra se tourne vers ce camp (1 ou 2), le temps donné
    u16 lumiere_choc;
    s16 motif_x, motif_y; // centre de l'onde de lumière
} Scene;

extern Scene scene;

// L'écran tactile, voir src/bas/ecran_bas.c
extern u16 bas_pixels[320 * 240];             // rouge 5 bits, vert 6, bleu 5
extern s16 doigt_x, doigt_y;                  // -1 : pas de doigt
extern const char *avis_console;              // un ennui à signaler, 0 si tout va bien
void bas_montre(int x, int y, int w, int h);  // affiche ce rectangle de bas_pixels
int lit_plan(int carte, u16 *pixels, int place, int *w, int *h); // l'image d'une carte vue de haut ; 0 si elle manque

enum { RELIEF_TABLEAU, RELIEF_MONDE, RELIEF_COMBAT, RELIEF_MENU };

extern u8 relief; // ce qu'on regarde : la 3DS en déduit la profondeur de chaque plan
#endif
void console_init(void);
void console_image(void); // affiche puis attend l'image suivante
void charge_decor(const u32 *src, u32 words);
void charge_decor_en(u32 tile, const u32 *src, u32 words);
void charge_sprites(u32 tile, const u32 *src, u32 words);
void son_console(s8 *sortie); // écrite par moteur/son.c, appelée par la console : 304 échantillons
void ecrit_sauvegarde(const void *p, u32 n);
void lit_sauvegarde(void *p, u32 n);
void *memcpy(void *, const void *, __SIZE_TYPE__);
void *memset(void *, int, __SIZE_TYPE__);
