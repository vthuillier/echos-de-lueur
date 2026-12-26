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
    u8 rayon, lueur; // où il est rangé, et la Lueur qui le fait venir au Marché (5 : après la fin)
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
    s16 voix;     // début de ses paroles dans VOIX, ou -1
    s16 causerie; // sa conversation dans CAUSERIES, ou -1
    const char *texte;
    void (*action)(void);
} Personnage;

// Une conversation : une question, trois réponses possibles (tools/causeries.py, histoire/causeries.c).
typedef struct {
    const char *question;

    struct {
        const char *texte, *suite[2],
            *souvenir; // ta réponse, une ou deux réactions, ce qu'on t'en dira plus tard
        u8 saute;      // un bit par réaction qui fait sauter sur place
    } reponse[3];

    u8 drapeau; // elle attend que ce drapeau soit levé ; 0 : tout de suite
} Causerie;

// Une parole d'habitant, à partir du moment où un drapeau de l'histoire est levé.
typedef struct {
    u8 drapeau;
    const char *texte;
} Voix;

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

// ---- le son (voir moteur/son.c)
typedef struct {
    const s8 *ech;
    u32 longueur, boucle; // la fin de l'échantillon se répète, sur cette longueur
    s16 hauteur;          // sa hauteur réelle, en soixante-quatrièmes de demi-ton
    u8 haut;              // la plus haute note qu'il sert
} Zone;

typedef struct {
    u8 zone, montee, chute, tenue, relache; // première zone, puis l'enveloppe : voir tools/instruments.py
    u8 vibre_force, vibre_vitesse, vibre_retard, echo;
} Instrument;

typedef struct {
    const s8 *ech;
    u32 longueur;
} Frappe;

typedef struct {
    u8 instrument, volume, place, quand; // quand : 0 toujours, 1 le jour, 2 la nuit
} Piste;

typedef struct {
    const u8 *evenements;
    const Piste *pistes;
    u32 boucle;           // où reprendre, une fois au bout
    u32 tics_image;       // avance par image, 65536 par tic
    u16 images_tic;       // l'inverse, 256 par image
    u8 salle, se_reprend; // force de l'écho ; reprend après un combat au lieu de recommencer
    u8 volume;            // 128 : normal
} Morceau;

typedef struct {
    u8 retard, instrument, note, duree, volume;
    s8 glisse;
} Bruit;

typedef struct {
    u8 espece, niveau, talent, capacites[4]; // capacité 255 : emplacement vide
    u8 iris;                                 // 1 si irisé (couleurs rares)
    u16 pv, xp;
    char mot[10];            // le mot dont il est né, vide sinon
    u16 souvenirs;           // un bit par souvenir (annexe/souvenirs.c)
    u8 lieu, niveau_origine; // où vous vous êtes connus : numéro de carte + 1, et à quel niveau
    u8 au_repos;             // promis au repos (annexe/promesses.c)
    u8 porte;                // objet donné, plus 1 ; 0 : rien
} Echo;

// L'Écho des versions 1 à 3 de la sauvegarde.
typedef struct {
    u8 espece, niveau, talent, capacites[4], iris;
    u16 pv, xp;
} EchoV3;

typedef struct {
    u32 magie, controle, temps;
    char nom[10];
    u8 carte, x, y, dir, retour_carte, retour_x, retour_y, soin_carte, soin_x, soin_y, soin_retour[3], depart,
        nb_equipe, nb_refuge;
    u8 objets[8];
    u16 lumens, sort_miroir;
    u8 drapeau[16], vus[4], accordes[4];
    EchoV3 equipe[6], refuge[30];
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
    // ajouté en version 4
    u8 promesse[6], promesse_fait[6]; // état et progression (annexe/promesses.c)
    u16 promesse_jour, jour_mot, mots_nes, paix;
    u32 mensonge_pas; // nombre de pas auquel un mensonge se saura, 0 sinon
    s8 reputation;
    u8 vide[3];
    // ajouté en version 6
    u8 drapeau_suite[8]; // drapeaux 192 à 255
    u8 veillee[16];      // réponse donnée à chaque veillée, plus 1 (histoire/veillees.c)
    u8 lettre[4];        // brouillons de Noé : 1 rangé sans le lire, 2 lu (histoire/trouvailles.c)
    u16 reponses;        // un bit par ville qui a répondu à la question de Lila (annexe/question.c)
    u8 objets_suite[14]; // objets 16 à 29 : les autres sont dans objets et objets_plus
    u32 veillee_pas;     // pas avant lequel on ne propose plus de s'arrêter
    u32 sommeil; // secondes dormies au coin du feu : elles comptent pour l'heure, pas pour le temps de jeu
    // ajouté en version 7
    u8 objets_plus[64]; // objets 30 et suivants
    // ajouté en version 8
    u16 record_tour;    // plus haut étage de la Tour sans fin
    u16 tours_montees;  // nombre d'ascensions
    u16 peches;         // poissons ferrés
    u8 canne;           // 1 quand on a la canne à pêche
    u8 legende_etat[6]; // par humeur : 0 rien, 1 énigme commencée, 2 résolue, 3 l'Écho a été accordé
    u8 legende_pas[6];  // avancement propre à chaque énigme
    u8 prises[8];       // réservé à la pêche
    u8 causeries[24];   // deux bits par conversation : la réponse donnée, 0 si elle n'a pas eu lieu
    u8 libre[16];       // pour plus tard, à zéro
} Partie;

typedef struct {
    u32 magie, controle, temps;
    char nom[10];
    u8 carte, x, y, dir, retour_carte, retour_x, retour_y, soin_carte, soin_x, soin_y, soin_retour[3], depart,
        nb_equipe, nb_refuge, difficulte, chapitre, encens;
    u8 objets[16], visitees[16];
    u16 lumens, sort_miroir;
    u8 drapeau[24], vus[32], accordes[32];
    EchoV3 equipe[6], refuge[PLACES_REFUGE];
    u8 options, misc, annonce, annonce_objet, annonce_but, annonce_fait, triches;
    u8 medailles[8], iris[32];
    u16 annonces_reussies, victoires, captures, evolutions, record_club;
    u32 pas;
} PartieV3; // versions 2 (jusqu'à options) et 3

static Partie partie;
// objets dans le sac
#define nombre_de(i)                               \
    (*((i) < 16   ? &partie.objets[i]              \
       : (i) < 30 ? &partie.objets_suite[(i) - 16] \
                  : &partie.objets_plus[(i) - 30]))
#define TAILLE_V5 __builtin_offsetof(Partie, drapeau_suite) // les versions 4 et 5 s'arrêtaient là
#define TAILLE_V6 __builtin_offsetof(Partie, objets_plus)
#define TAILLE_V7 __builtin_offsetof(Partie, record_tour)
_Static_assert(sizeof(Partie) <= 32768, "la sauvegarde dépasse la SRAM");
_Static_assert(TAILLE_V7 % 4 == 0, "la version 7 finissait sur un mot");
#define TAILLE_V2 ((__builtin_offsetof(PartieV3, options) + 3) & ~3u) // taille d'une sauvegarde de version 2

enum { OPT_FAST = 1, OPT_NOANIM = 2, OPT_NOAUTO = 4, OPT_RUN = 8, OPT_MUTE = 16, OPT_ANGLAIS = 32 };

enum { MISC_NUIT = 1 };

// 0-127 histoire, 128-191 dresseurs battus, 192-255 suite de l'histoire
#define octet_drapeau(f) (*((f) < 192 ? &partie.drapeau[(f) >> 3] : &partie.drapeau_suite[((f) - 192) >> 3]))
#define drapeau(f) ((octet_drapeau(f) >> ((f) & 7)) & 1)
#define leve(f) (octet_drapeau(f) |= 1 << ((f) & 7))
#define DRAPEAU_DRESSEUR(t) (128 + (t))

// ---- l'écran tactile de la 3DS (src/bas/ecran_bas.c). Ailleurs, il n'y en a pas : ces appels ne font rien.
#ifdef __3DS__
enum {
    BAS_AUTO,
    BAS_LISTE,
    BAS_ACTIONS,
    BAS_CAPACITES,
    BAS_EQUIPE,
    BAS_SAC,
    BAS_CLAVIER,
    BAS_PLAN,
    BAS_DUEL,
    BAS_MANETTE,
    BAS_TITRE
};

static struct {
    int page, curseur, n, annule;
    int touche;  // ce que le doigt a choisi, -1 si rien
    int demande; // le menu demandé en promenade, plus 1
    u32 promenade;
    const char *const *options;
    const char *lettres;
    const u8 *objets; // le rayon ouvert, au Sac ou au Marché
    int rayon, prix;
} bas = {.touche = -1};

static void annonce_au_bas(int page, int curseur);
static void bas_liste(const char *const *o, int n, int annule);
static void bas_lettres(const char *l);
static void bas_etagere(const u8 *id, int n, int curseur, int rayon, int prix);
static int bas_fin(void);
static void bas_image(void);
static void bas_doigt(void);
static int bas_ouvre_menu(void);
#else
#define annonce_au_bas(page, curseur)
#define bas_liste(o, n, annule)
#define bas_lettres(l)
#define bas_etagere(id, n, curseur, rayon, prix)
#define bas_fin() (-1)
#define bas_ouvre_menu() 0
#endif
