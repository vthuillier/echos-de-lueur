#pragma once
#include "plateforme/hal.h"

typedef struct {
    const char *nom;
    u8 type, puissance, precision, cout, effet;
} Capacite;

typedef struct {
    const char *nom, *description;
    u8 type, base[4], evolue_a, facilite;
    const u8 *apprend;
} Espece;

typedef struct {
    const char *nom;
    u16 prix;
    const char *description;
} Objet;

typedef struct {
    const char *nom, *avant, *apres;
    s8 portrait;
    u16 lumens;
    u8 n;

    struct {
        u8 espece, niveau;
    } equipe[6];
} Dresseur;

typedef struct {
    u8 x, y;
    u16 apparence;
    u8 dir, vue;
    s16 dresseur;
    u8 cache_si, visible_si;
    s16 objets;
    const char *texte;
    void (*action)(void);
} Personnage;

typedef struct {
    u8 x, y, to, tx, ty, dir, genre, drapeau;
    const char *message;
} Passage;

typedef struct {
    u8 x, y;
    const char *texte;
} Panneau;

typedef struct {
    u8 espece, lo, hi, w;
} Sauvage;

typedef struct {
    const char *nom;
    u8 w, h, ambiance, musique, nb_personnages, nb_passages, nb_panneaux, sombre;
    const u16 *carte;
    const Personnage *personnages;
    const Passage *passages;
    const Panneau *panneaux;
    const Sauvage *sauvages;
} Carte;

typedef struct {
    u8 tempo;
    const u8 *voies[4];
} Musique;

typedef struct {
    u8 espece, niveau, talent, capacites[4], iris;
    u16 pv, xp;
} Echo; // iris : 1 si irisé (couleurs rares)

typedef struct {
    u32 magie, controle, temps;
    char nom[10];
    u8 carte, x, y, dir, retour_carte, retour_x, retour_y, soin_carte, soin_x, soin_y, soin_retour[3], depart,
        nb_equipe, nb_refuge;
    u8 objets[8];
    u16 lumens, sort_miroir;
    u8 drapeau[16], vus[4], accordes[4];
    Echo equipe[6], refuge[30];
} PartieV1; // première version du jeu : encore lue, puis convertie

#define PLACES_REFUGE 180

typedef struct {
    u32 magie, controle, temps;
    char nom[10];
    u8 carte, x, y, dir, retour_carte, retour_x, retour_y, soin_carte, soin_x, soin_y, soin_retour[3], depart,
        nb_equipe, nb_refuge, difficulte, chapitre, encens;
    u8 objets[16], visitees[16];
    u16 lumens, sort_miroir;
    u8 drapeau[24], vus[32], accordes[32];
    Echo equipe[6], refuge[PLACES_REFUGE];
    // ajouté en version 3, toujours à la fin : les parties plus anciennes y lisent des zéros
    u8 options, misc, annonce, annonce_objet, annonce_but, annonce_fait, triches;
    u8 medailles[8], iris[32];
    u16 annonces_reussies, victoires, captures, evolutions, record_club;
    u32 pas;
} Partie;

static Partie partie;
#define TAILLE_V2 ((__builtin_offsetof(Partie, options) + 3) & ~3u) // taille d'une sauvegarde de version 2

enum { OPT_FAST = 1, OPT_NOANIM = 2, OPT_NOAUTO = 4, OPT_RUN = 8, OPT_MUTE = 16 };

enum { MISC_NUIT = 1 };

#define drapeau(f) ((partie.drapeau[(f) >> 3] >> ((f) & 7)) & 1)
#define leve(f) (partie.drapeau[(f) >> 3] |= 1 << ((f) & 7))
#define DRAPEAU_DRESSEUR(t) (128 + (t)) // 0-127 histoire, 128-191 dresseurs battus
