// Le coeur qui bat : hasard, musique, bruitages, et l'attente de l'image suivante (60 par seconde).

#ifdef TEST
static u16 touches_robot(void);
static int choix_force(const char *const *o, int n);
#endif
static void avance_etincelles(void);
static void (*scene_vivante)(void); // ce qui bouge à chaque image, même pendant un dialogue (cinéma)
static u8 film, film_passe;         // une cinématique est en cours ; le joueur a pressé START pour la passer
static u32 image, graine = 0x1234567;
static u16 touches_neuves, touches_avant;
static u8 repetition;

// Nombre au hasard entre 0 et n-1.
static u32 hasard(u32 n) {
    graine ^= graine << 13;
    graine ^= graine >> 17;
    graine ^= graine << 5;
    return (graine >> 8) % n;
}

// ---- son
static struct {
    const u8 *p, *s;
    u16 t;
} pistes[4];

static u8 musique_en_cours = 255, son_duree;
static const u16 *son_en_cours;

// Lance une musique (SONG_*). Sans effet si elle joue déjà.
static void joue_musique(u32 s) {
    if (musique_en_cours == s) return;
    musique_en_cours = s;
    for (int i = 0; i < 4; i++) {
        pistes[i].p = pistes[i].s = MUSIQUES[s].voies[i];
        pistes[i].t = 1;
        joue_note(i, 0, 0, 0);
    }
}

static const u16 SON_OK[] = {988, 2, 1319, 4, 0}, SON_BOUGE[] = {784, 2, 0}, SON_NON[] = {196, 4, 165, 6, 0},
                 SON_COUP[] = {220, 2, 160, 2, 110, 3, 0},
                 SON_MONTE[] = {523, 4, 659, 4, 784, 4, 1047, 10, 0},
                 SON_OBTENU[] = {784, 5, 988, 5, 1175, 5, 1568, 14, 0},
                 SON_SOIN[] = {659, 6, 784, 6, 1047, 6, 1319, 14, 0}, SON_PORTE[] = {294, 3, 392, 4, 0},
                 SON_BAISSE[] = {392, 6, 330, 6, 262, 12, 0}, SON_REPERE[] = {1047, 4, 1047, 4, 1397, 10, 0},
                 SON_CHOC[] = {130, 3, 0};

// Lance un bruitage (SON_*) par-dessus la musique.
static void joue_son(const u16 *p) {
    son_en_cours = p;
    son_duree = 0;
}

// Fait avancer musique et bruitage d'une image.
static void avance_son(void) {
    for (int i = 0; i < 4; i++) {
        if (musique_en_cours == 255) break;
        if (--pistes[i].t == 0) {
            const u8 *p = pistes[i].p;
            if (p[0] == 255) p = pistes[i].s;
            u32 n = p[0], d = p[1];
            pistes[i].p = p + 2;
            pistes[i].t = d * MUSIQUES[musique_en_cours].tempo;
            if (i == 1 && son_en_cours) continue;
            if (partie.options & OPT_MUTE) continue;
            if (!n) {
                if (i < 3) joue_note(i, 0, 0, 0);
                continue;
            }
            if (i == 3) {
                joue_note(3, n == 1 ? 0x66 : n == 2 ? 0x11 : 0x33, n == 1 ? 9 : n == 2 ? 3 : 6, 1);
                continue;
            }
            joue_note(i, note_hz[n < 108 ? n : 107],
                      i == 0   ? 11
                      : i == 1 ? 6
                               : 12,
                      i == 0   ? (d > 4 ? 5 : 3)
                      : i == 1 ? 2
                               : 0);
        }
    }
    if (son_en_cours) {
        if (son_duree) son_duree--;
        if (!son_duree) {
            if (!son_en_cours[0]) {
                son_en_cours = 0;
                joue_note(1, 0, 0, 0);
            } else {
                joue_note(1, son_en_cours[0], 12, 2);
                son_duree = son_en_cours[1];
                son_en_cours += 2;
            }
        }
    }
}

// Cri d'un Écho : quatre notes tirées de son numéro de voix, plus graves s'il a beaucoup de PV.
static void cri(int sp, int pv) {
    static u16 b[9];
    u32 h = (sp + 1) * 2654435761u;
    int f = 1250 - pv * 6;
    if (f < 220) f = 220;
    for (int i = 0; i < 4; i++) {
        b[i * 2] = f + (int)((h >> (i * 6)) & 63) * f / 96;
        b[i * 2 + 1] = 2 + ((h >> (26 + i)) & 3);
    }
    b[8] = 0;
    joue_son(b);
}

// Affiche l'image, attend la suivante, puis lit les touches. Tout le jeu passe par ici.
static void image_suivante(void) {
    avance_son();
    if (scene_vivante) scene_vivante();
    avance_etincelles();
    console_image();
    image++;
#if defined TEST && !defined VITRINE
    touches = touches_robot();
#endif
    graine += touches * 31 + 1;
    if (!graine) graine = 7;
    if (image % 60 == 0) partie.temps++;
    touches_neuves = touches & ~touches_avant;
    if (touches & 0xF0 && touches == touches_avant) {
        if (++repetition > 18) {
            repetition = 14;
            touches_neuves |= touches & 0xF0;
        }
    } else
        repetition = 0;
    touches_avant = touches;
    if (film && touches_neuves & T_START) film_passe = 1;
}

// Attend n images.
static void attend(int n) {
    while (n--) image_suivante();
}

// Fondu progressif : 16 noir, 0 normal, -16 blanc.
static void fondu_vers(int t) {
    while (fondu != t) {
        fondu += fondu < t ? 2 : -2;
        image_suivante();
    }
}
