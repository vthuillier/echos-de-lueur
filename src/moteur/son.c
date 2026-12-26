// Le son : un petit orchestre logiciel, le même sur la console et dans le navigateur.
//
// tools/instruments.py fabrique les instruments et tools/musique.py écrit les partitions. Ici, on les joue. Une
// partition est une suite d'évènements ; chaque note prend une voix ; le mélangeur additionne les voix.
//
// Soixante fois par seconde, un_battement() fait avancer la partition, les bruitages et le volume de chaque voix, puis
// un mélangeur calcule le son de cette image. Il y en a deux : celui de la console, mono et en nombres entiers, et
// celui du navigateur, en stéréo avec une vraie réverbération.
//
// Sur la console, tout cela tourne pendant une interruption : la musique ne ralentit jamais, même si le jeu peine.
// Le reste du jeu ne touche donc aux voix qu'à travers joue_musique, joue_ambiance, joue_son et joue_bruit.

#ifdef PETITE_CONSOLE
#define NB_VOIX 12
#elif defined __3DS__
#define NB_VOIX 24
#else
#define NB_VOIX 40
#endif
#define PERCUSSION 255 // à la place d'un instrument : la note est alors un numéro de frappe (BAT_*)

enum { LIBRE, MONTE, TIENT, LACHE };

typedef struct {
    const s8 *ech;
    u32 fin, boucle;        // longueurs, en échantillons ; boucle 0 : la voix s'arrête à la fin
    u32 pos, pas;           // position et vitesse, 65536 par échantillon
    s32 hauteur;            // en soixante-quatrièmes de demi-ton, par rapport à l'échantillon
    s16 glisse;             // ce que la hauteur gagne à chaque image
    u16 reste;              // images avant de lâcher la note
    u16 niveau;             // volume de l'instant : il monte, retombe, s'éteint
    u16 age;                // images depuis l'attaque
    u8 etat, volume, place; // place : 0 à gauche, 64 au milieu, 127 à droite
    u8 bruitage;            // 1 : un bruitage, que la musique n'a pas le droit d'interrompre
    const Instrument *ins;  // 0 : une frappe de batterie
    float g[2];             // volumes gauche et droit de l'image précédente (navigateur)
} Note;

static Note voix[NB_VOIX];
static u32 image_du_son;
static u8 nuit_du_son; // certaines pistes ne jouent que le jour, ou que la nuit

// ---- les voix

// Vitesse de lecture pour une hauteur donnée.
static u32 vitesse_pour(s32 h) {
    int octave = 0;
    while (h < 0) h += 768, octave--;
    while (h >= 768) h -= 768, octave++;
    u32 v = PUISSANCES[h] << 1;
    return octave < 0 ? v >> -octave : v << octave;
}

// Une voix libre, ou à défaut celle qui manquera le moins.
static Note *prend_voix(int bruitage) {
    Note *pire = 0;
    u32 moindre = ~0u;
    for (int i = 0; i < NB_VOIX; i++) {
        Note *v = &voix[i];
        if (v->etat == LIBRE) return v;
        if (v->bruitage && !bruitage) continue;
        u32 poids = (v->niveau >> 4) * v->volume;
        if (v->etat != LACHE) poids += 1 << 20;
        if (v->bruitage) poids += 1 << 21;
        if (poids < moindre) moindre = poids, pire = v;
    }
    return pire;
}

// Fait sonner une note. duree : en images. volume : 0 à 127.
static Note *sonne(int instrument, int note, int duree, int volume, int place, int bruitage) {
    Note *v = prend_voix(bruitage);
    if (!v) return 0;
    v->etat = LIBRE;
    v->pos = v->age = v->glisse = 0;
    v->reste = duree ? duree : 1;
    v->volume = volume;
    v->place = place;
    v->bruitage = bruitage;
    v->g[0] = v->g[1] = -1;
    if (instrument == PERCUSSION) {
        v->ins = 0;
        v->ech = BATTERIE[note].ech;
        v->fin = BATTERIE[note].longueur;
        v->boucle = 0;
        v->hauteur = 0;
        v->pas = 65536;
        v->niveau = 0xFF00;
        v->etat = TIENT;
        return v;
    }
    const Instrument *ins = &INSTRUMENTS[instrument];
    const Zone *z = &ZONES[ins->zone];
    while (note > z->haut) z++;
    v->ins = ins;
    v->ech = z->ech;
    v->fin = z->longueur;
    v->boucle = z->boucle;
    v->hauteur = note * 64 - z->hauteur;
    v->pas = vitesse_pour(v->hauteur);
    v->niveau = 0;
    v->etat = MONTE;
    return v;
}

// Fait vivre une voix d'une image : attaque, tenue, extinction, vibrato, glissement.
static void vieillit(Note *v) {
    const Instrument *ins = v->ins;
    v->age++;
    v->hauteur += v->glisse;
    if (ins && v->etat == MONTE) {
        u32 n = v->niveau + (ins->montee << 8);
        if (n >= 0xFF00) {
            n = 0xFF00;
            v->etat = TIENT;
        }
        v->niveau = n;
    } else if (ins && v->etat == TIENT && ins->chute < 255 && v->niveau > ins->tenue << 8)
        v->niveau = v->niveau * ins->chute >> 8;
    if (v->etat == LACHE) {
        v->niveau = v->niveau * (ins ? ins->relache : 200) >> 8;
        if (v->niveau < 0x140) v->etat = LIBRE;
    } else if (ins && !--v->reste)
        v->etat = LACHE;
    s32 h = v->hauteur;
    if (ins && ins->vibre_force && v->age > ins->vibre_retard) {
        int t = (v->age - ins->vibre_retard) * ins->vibre_vitesse & 127; // un triangle arrondi
        t = t < 64 ? t * (64 - t) : -(t - 64) * (128 - t);
        h += t * ins->vibre_force >> 10;
    } else if (!v->glisse)
        return;
    v->pas = vitesse_pour(h);
}

// ---- la partition
static struct {
    const u8 *p;       // prochain évènement : piste, note, durée, force, puis l'attente avant le suivant
    u8 attente;        // en tics ; il y en a 6 par double-croche
    u32 tics;          // fraction de tic déjà écoulée
    s16 niveau;        // volume général, 0 à 256
    u8 numero, voulue; // 255 : silence
    u8 reprise;        // morceau mis de côté pendant un combat
    const u8 *reprise_p;
    u8 reprise_attente;
} orchestre = {.numero = 255, .voulue = 255, .reprise = 255};

#ifdef TEST
static int piste_seule = -1; // pour écouter une piste à la fois
#endif
static volatile u16 sourdine; // images pendant lesquelles un petit air passe devant la musique

static void un_tic(const Morceau *m) {
    if (orchestre.attente && --orchestre.attente) return;
    do {
        const u8 *e = orchestre.p;
        if (e[0] == 255) {
            orchestre.p = m->evenements + m->boucle;
            continue;
        }
        if (e[0] != 254) {
            const Piste *q = &m->pistes[e[0]];
#ifdef TEST
            if (piste_seule >= 0 && piste_seule != e[0]) goto suite;
#endif
            if (!q->quand || (q->quand == 2) == nuit_du_son)
                sonne(q->instrument, e[1], e[2] * m->images_tic >> 8, e[3] * q->volume >> 7, q->place, 0);
        }
#ifdef TEST
    suite:
#endif
        orchestre.attente = e[4];
        orchestre.p = e + 5;
    } while (!orchestre.attente);
}

// Change de morceau en douceur : l'ancien s'éteint, le nouveau commence.
static void change_de_morceau(void) {
    if (orchestre.numero != 255 && orchestre.niveau > 0) {
        orchestre.niveau = orchestre.niveau > 14 ? orchestre.niveau - 14 : 0;
        return;
    }
    for (int i = 0; i < NB_VOIX; i++)
        if (!voix[i].bruitage) voix[i].etat = LIBRE;
    if (orchestre.numero != 255 && MORCEAUX[orchestre.numero].se_reprend) {
        orchestre.reprise = orchestre.numero;
        orchestre.reprise_p = orchestre.p;
        orchestre.reprise_attente = orchestre.attente;
    }
    orchestre.numero = orchestre.voulue;
    orchestre.tics = 0;
    if (orchestre.numero == 255) return;
    orchestre.p = MORCEAUX[orchestre.numero].evenements;
    orchestre.attente = 0;
    orchestre.niveau = 256;
    if (orchestre.numero == orchestre.reprise) { // la balade continue là où le combat l'a coupée
        orchestre.p = orchestre.reprise_p;
        orchestre.attente = orchestre.reprise_attente;
        orchestre.niveau = 0;
    }
}

static void avance_partition(void) {
    if (orchestre.numero != orchestre.voulue) {
        change_de_morceau();
        if (orchestre.numero != orchestre.voulue) return;
    }
    if (orchestre.numero == 255) return;
    int but = partie.options & OPT_MUTE ? 0 : sourdine ? 90 : 256;
    if (sourdine) sourdine--;
    if (orchestre.niveau < but) orchestre.niveau = orchestre.niveau + 6 > but ? but : orchestre.niveau + 6;
    if (orchestre.niveau > but) orchestre.niveau = orchestre.niveau - 14 < but ? but : orchestre.niveau - 14;
    const Morceau *m = &MORCEAUX[orchestre.numero];
    for (orchestre.tics += m->tics_image; orchestre.tics >= 65536; orchestre.tics -= 65536) un_tic(m);
}

// Lance une musique (SONG_*). Sans effet si elle joue déjà.
static void joue_musique(u32 s) { orchestre.voulue = s; }

// ---- la nature : une seule boucle à la fois, qui monte et descend doucement
static struct {
    u8 numero, voulue, volume, but; // AMB_* + 1, 0 : rien
    u32 pos;
    float g;
} nature;

// Installe un fond sonore (AMB_*, ou -1 pour le silence).
static void joue_ambiance(int n, int volume) {
    nature.voulue = n + 1;
    nature.but = n < 0 ? 0 : volume;
}

static void avance_nature(void) {
    int but = nature.numero == nature.voulue ? nature.but : 0;
    if (nature.volume < but && image_du_son & 1) nature.volume++;
    if (nature.volume > but) nature.volume--;
    if (!nature.volume && nature.numero != nature.voulue) {
        nature.numero = nature.voulue;
        nature.pos = 0;
    }
}

// ---- les bruitages
#define FILE_BRUITS 40

static struct {
    Bruit b;
    u8 attente;
    volatile u8 pret;
} file_bruits[FILE_BRUITS];

static void range_bruit(const Bruit *b, int attente) {
    for (int i = 0; i < FILE_BRUITS; i++)
        if (!file_bruits[i].pret) {
            file_bruits[i].b = *b;
            file_bruits[i].attente = attente;
            file_bruits[i].pret = 1; // en dernier : l'interruption peut passer à tout moment
            return;
        }
}

// Lance un bruitage (SON_*) par-dessus la musique. S'il est long, la musique baisse un peu le temps qu'il passe.
static void joue_son(const Bruit *b) {
    int t = 0;
    for (; b->volume; b++) range_bruit(b, t += b->retard);
    if (t > 14) sourdine = t + 24;
}

// Une seule note, tout de suite.
static void joue_bruit(int instrument, int note, int duree, int volume, int glisse) {
    Bruit b = {0, instrument, note, duree, volume, glisse};
    range_bruit(&b, 0);
}

static void avance_bruits(void) {
    for (int i = 0; i < FILE_BRUITS; i++) {
        if (!file_bruits[i].pret) continue;
        if (file_bruits[i].attente) {
            file_bruits[i].attente--;
            continue;
        }
        const Bruit *b = &file_bruits[i].b;
        Note *v = sonne(b->instrument, b->note, b->duree, b->volume, 64, 1);
        if (v) v->glisse = b->glisse;
        file_bruits[i].pret = 0;
    }
}

static void un_battement(void) {
    image_du_son++;
    avance_partition();
    avance_nature();
    avance_bruits();
    for (int i = 0; i < NB_VOIX; i++)
        if (voix[i].etat != LIBRE) vieillit(&voix[i]);
}

// Volume d'une voix à cet instant, sur 65536.
static u32 force_de(const Note *v) {
    u32 f = v->niveau * v->volume >> 7;
    if (v->bruitage || orchestre.numero == 255) return f;
    return (f * orchestre.niveau >> 8) * MORCEAUX[orchestre.numero].volume >> 7;
}

#ifdef PETITE_CONSOLE
// ---- le mélangeur de la console : 304 échantillons mono de 8 bits par image
#define PAR_IMAGE 304
#define SALLE 2048
MEM_RAPIDE static u32 somme_son[PAR_IMAGE / 2]; // deux échantillons de 16 bits par mot
static s16 salle[SALLE];                        // le son des dernières images, pour l'écho

// Ajoute une voix. Rend 0 quand elle est finie. ajoute_blocs, dans gba_rapide.s, avance par blocs de 8 échantillons tant que
// la fin est loin ; autour d'elle, on regarde après chaque échantillon s'il faut reprendre la boucle.
RAPIDE static int ajoute_voix(Note *v, u32 force) {
    const s8 *e = v->ech;
    u32 p = v->pos, q = v->pas, fin = v->fin << 16, tour = v->boucle << 16, *s = somme_son;
    int blocs = PAR_IMAGE / 8;
    for (;;) {
        int n = p + q * 8 * blocs < fin ? blocs : p + q * 8 < fin ? (int)((fin - 1 - p) / (q * 8)) : 0;
        if (n) {
            p = ajoute_blocs(e, p, q, force, s, n);
            s += n * 4;
            blocs -= n;
            if (!blocs) break;
        }
        for (int k = 0; k < 4; k++) {
            u32 a = e[p >> 16];
            p += q;
            if (p >= fin) {
                if (!tour) return 0;
                p -= tour;
            }
            a += (u32)e[p >> 16] << 16;
            p += q;
            if (p >= fin) {
                if (!tour) return 0;
                p -= tour;
            }
            *s++ += a * force;
        }
        if (!--blocs) break;
    }
    v->pos = p;
    return 1;
}

// L'écho : trois retards qui se renvoient le son. On avance d'un trait jusqu'à ce que l'un d'eux revienne au début.
RAPIDE static void ajoute_salle(int debut, int force) {
    s16 *s = (s16 *)somme_son, *f = s + PAR_IMAGE;
    int i = debut & (SALLE - 1), j = (debut + 829) & (SALLE - 1), k = (debut + 1373) & (SALLE - 1);
    while (s < f) {
        int loin = i > j ? i : j, n = f - s;
        if (k > loin) loin = k;
        if (n > SALLE - loin) n = SALLE - loin;
        s16 *a = salle + i, *b = salle + j, *c = salle + k;
        i = (i + n) & (SALLE - 1);
        j = (j + n) & (SALLE - 1);
        k = (k + n) & (SALLE - 1);
        do {
            s32 x = *s, ab = *a + *b++;
            *a++ = (x >> 1) + (ab * 3 >> 3);
            *s++ = x + ((ab + *c++) * force >> 8);
        } while (--n);
    }
}

// Ramène la somme à 8 bits. Quatre échantillons à la fois : la mémoire du tampon est lente.
RAPIDE static void sort_le_son(s8 *sortie) {
    const s16 *s = (const s16 *)somme_son;
    u32 *o = (u32 *)sortie;
    for (int i = PAR_IMAGE / 4; i; i--) {
        u32 mot = 0;
        for (int k = 0; k < 4; k++) {
            s32 x = *s++ >> 7;
            if (x + 128 & ~255) x = x < 0 ? -128 : 127;
            mot = mot >> 8 | (u32)x << 24;
        }
        *o++ = mot;
    }
}

// Appelée par la console, avec un peu d'avance : prépare le son d'une image.
void son_console(s8 *sortie) {
    static u16 ou;
    un_battement();
    memset(somme_son, 0, sizeof somme_son);
    for (int tour = 0; tour < 2; tour++) { // d'abord ce qui résonne, puis l'écho, puis ce qui reste sec
        for (int i = 0; i < NB_VOIX; i++) {
            Note *v = &voix[i];
            if (v->etat == LIBRE || (v->ins && v->ins->echo >= 60) == tour) continue;
            u32 f = force_de(v) >> 10;
            if (f && !ajoute_voix(v, f)) v->etat = LIBRE;
        }
        if (!tour) ajoute_salle(ou, orchestre.numero == 255 ? 60 : MORCEAUX[orchestre.numero].salle);
    }
    ou = (ou + PAR_IMAGE) & (SALLE - 1);
    if (nature.numero && nature.volume) {
        const Frappe *a = &AMBIANCES[nature.numero - 1];
        Note v = {.ech = a->ech, .fin = a->longueur, .boucle = a->longueur, .pos = nature.pos, .pas = 32768};
        ajoute_voix(&v, nature.volume >> 1);
        nature.pos = v.pos;
    }
    sort_le_son(sortie);
}
#else
// ---- le mélangeur du navigateur et de la 3DS : stéréo, à la cadence de la machine
#ifdef __wasm__
#define EXPORTE(n) __attribute__((export_name(#n)))
#else
#define EXPORTE(n)
#endif
#define MAX_SON 2048
#define MAX_RETARD 3800
static float sortie[2][MAX_SON], envoi[MAX_SON];
static u32 cadence = 44100;

// La réverbération : huit retards bouclés par oreille, puis quatre qui les brouillent (d'après Schroeder et Moorer).
static const u16 RETARDS[8] = {1116, 1188, 1277, 1356, 1422, 1491, 1557, 1617},
                 BROUILLE[4] = {556, 441, 341, 225};

static struct {
    float t[MAX_RETARD], sourd;
    u32 i;
} peignes[2][8], passes[2][4];

static void reverbere(int n, float gain) {
    for (int o = 0; o < 2; o++)
        for (int k = 0; k < n; k++) {
            float x = envoi[k] * 0.03f + 1e-18f, y = 0;
            for (int j = 0; j < 8; j++) {
                u32 l = (RETARDS[j] + o * 23) * (cadence / 100) / 441;
                float s = peignes[o][j].t[peignes[o][j].i];
                y += s;
                peignes[o][j].sourd = s * 0.68f + peignes[o][j].sourd * 0.32f;
                peignes[o][j].t[peignes[o][j].i] = x + peignes[o][j].sourd * 0.835f;
                if (++peignes[o][j].i >= l) peignes[o][j].i = 0;
            }
            for (int j = 0; j < 4; j++) {
                u32 l = (BROUILLE[j] + o * 23) * (cadence / 100) / 441;
                float s = passes[o][j].t[passes[o][j].i];
                passes[o][j].t[passes[o][j].i] = y + s * 0.5f;
                y = s - y;
                if (++passes[o][j].i >= l) passes[o][j].i = 0;
            }
            sortie[o][k] += y * gain;
        }
}

// Lit une voix à une position, en lissant entre deux échantillons.
static inline float lit(const s8 *e, u32 p) {
    float f = (p & 65535) * (1 / 65536.f);
    p >>= 16;
    return e[p] + (e[p + 1] - e[p]) * f;
}

static void ajoute_voix(Note *v, int n) {
    float f = force_de(v) * (1 / 65536.f) * (0.42f / 127), a = v->place * (1 / 127.f);
    float but[2] = {f * __builtin_sqrtf(1 - a), f * __builtin_sqrtf(a)}, pas[2], g[2];
    for (int o = 0; o < 2; o++) {
        g[o] = v->g[o] < 0 ? (v->ins && v->ins->montee < 255 ? 0 : but[o]) : v->g[o];
        pas[o] = (but[o] - g[o]) / n;
        v->g[o] = but[o];
    }
    u32 p = v->pos, q = (u64)v->pas * 18157 / cadence, fin = v->fin << 16, tour = v->boucle << 16;
    float echo = v->ins ? v->ins->echo * (1 / 128.f) : 0.12f;
    int large =
        v->boucle == v->fin; // cordes et choeurs : chaque oreille entend un autre endroit de la boucle
    for (int k = 0; k < n; k++) {
        float x = lit(v->ech, p), y = x;
        if (large) {
            u32 r = p + tour / 2;
            y = lit(v->ech, r >= fin || r < p ? r - tour : r);
        }
        sortie[0][k] += x * g[0];
        sortie[1][k] += y * g[1];
        envoi[k] += (x * g[0] + y * g[1]) * echo;
        g[0] += pas[0];
        g[1] += pas[1];
        p += q;
        if (p >= fin) {
            if (!tour) {
                v->etat = LIBRE;
                break;
            }
            p -= tour;
        }
    }
    v->pos = p;
}

static void ajoute_nature(int n) {
    if (!nature.numero) return;
    const Frappe *a = &AMBIANCES[nature.numero - 1];
    float but = nature.volume * (0.42f / 127 / 127), pas = (but - nature.g) / n;
    u32 q = 32768ull * 18157 / cadence, fin = a->longueur << 16;
    for (int k = 0; k < n; k++) {
        u32 r = nature.pos + fin / 2;
        sortie[0][k] += lit(a->ech, nature.pos) * nature.g;
        sortie[1][k] += lit(a->ech, r >= fin || r < nature.pos ? r - fin : r) * nature.g;
        nature.g += pas;
        nature.pos += q;
        if (nature.pos >= fin) nature.pos -= fin;
    }
}

#ifdef TEST
// Pour tools/ecoute.mjs : un morceau tout de suite, sans lancer le jeu.
EXPORTE(ecoute) void ecoute(int morceau) {
    orchestre.voulue = morceau;
    orchestre.reprise = 255;
    orchestre.niveau = 0;
}

EXPORTE(seule) void seule(int piste) { piste_seule = piste; }
#endif

EXPORTE(cadence) void change_cadence(u32 hz) { cadence = hz > 96000 ? 96000 : hz; }

// Calcule un soixantième de seconde de son : n échantillons à gauche, puis MAX_SON plus loin, n à droite.
EXPORTE(son) float *son_navigateur(int n) {
    un_battement();
    memset(sortie, 0, sizeof sortie);
    memset(envoi, 0, sizeof envoi);
    for (int i = 0; i < NB_VOIX; i++)
        if (voix[i].etat != LIBRE) ajoute_voix(&voix[i], n);
    reverbere(n, (orchestre.numero == 255 ? 90 : MORCEAUX[orchestre.numero].salle) * (1 / 200.f));
    ajoute_nature(n);
    for (int o = 0; o < 2; o++)
        for (int k = 0; k < n; k++) { // si tout le monde joue fort, on arrondit au lieu de saturer
            float x = sortie[o][k] * 1.6f;
            x = x > 3 ? 3 : x < -3 ? -3 : x;
            sortie[o][k] = x * (27 + x * x) / (27 + 9 * x * x);
        }
    return sortie[0];
}
#endif
