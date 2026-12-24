// Les Échos nés d'un mot. Le mot décide de tout : humeur, silhouette, couleurs, valeurs, voix.
// Le même mot donne donc toujours le même Écho, sur n'importe quelle machine.

#define NE_D_UN_MOT(m) ((m)->espece >= NB_ESPECES)

// Une lettre sans son accent : « Été » et « ETE » sont le même mot.
static u8 sans_accent(u8 c) {
    if ((c >= 'a' && c <= 'z') || c >= 0xE0) c -= 32;
    return c == 0xC9 || c == 0xC8 ? 'E' : c == 0xC7 ? 'C' : c;
}

// L'empreinte du mot : un grand nombre qui ne dépend que de ses lettres.
static u32 empreinte(const char *mot) {
    u32 h = 2166136261u;
    while (*mot) h = (h ^ sans_accent(*mot++)) * 16777619u;
    h ^= h >> 15;
    h *= 0x85EBCA6Bu;
    return h ^ h >> 13;
}

// Humeur d'un mot : selon son sens s'il est dans le lexique, sinon selon ses lettres.
static int humeur_du_mot(const char *mot) {
    for (int t = 0; t < 6; t++)
        for (const char *l = LEXIQUE[t]; *l; l++) {
            if (l[0] != ' ') continue;
            int i = 0;
            while (mot[i] && l[i + 1] == (char)sans_accent(mot[i])) i++;
            if (!mot[i] && l[i + 1] == ' ') return t;
        }
    return empreinte(mot) % 6;
}

// Le nom à afficher : le mot, ou l'espèce.
static const char *nom_de(const Echo *m) {
    static u8 k;
    if (!NE_D_UN_MOT(m)) return ESPECES[m->espece].nom;
    k = (k + 1) & 3; // copié à part : un mot du joueur ne se traduit pas
    return memcpy(mots_affiches[k], m->mot, sizeof m->mot);
}

// Valeur de base k (0 PV, 1 attaque, 2 défense, 3 vitesse). Un mot la déplace de 15 points au plus.
static int base_de(const Echo *m, int k) {
    int b = ESPECES[m->espece].base[k];
    return NE_D_UN_MOT(m) ? b + (int)(empreinte(m->mot) >> (k * 5) & 31) - 15 : b;
}

// Humeur d'une capacité. Celles qui viennent d'un souvenir prennent l'humeur de l'Écho.
static int humeur_capacite(int k, const Echo *m) {
    return CAPACITES[k].type == 7 ? ESPECES[m->espece].type : CAPACITES[k].type;
}

// Les seize couleurs d'un Écho.
static const u16 *couleurs_de(const Echo *m) {
    if (NE_D_UN_MOT(m)) return mot_pal + ((m->espece - NB_ESPECES) * 8 + (empreinte(m->mot) >> 20 & 7)) * 16;
    return (m->iris ? iris_pal : mon_pal) + m->espece * 16;
}

enum { VUE_FACE, VUE_DOS, VUE_ICONE };

// Pose un morceau par-dessus la toile : les pixels vides (couleur 0) laissent voir dessous.
static void pose_morceau(u32 *toile, const u32 *m, int n) {
    for (int i = 0; i < n; i++) {
        u32 s = m[i], plein = (s | s >> 1 | s >> 2 | s >> 3) & 0x11111111;
        toile[i] = (toile[i] & ~(plein * 15)) | s;
    }
}

#ifdef __3DS__
// Le modèle en volume d'un Écho, et ses couleurs.
static Combattant volume_de(const Echo *m) {
    Combattant c = {.echo = m->espece, .couleurs = mon_pal + m->espece * 16, .teintes = couleurs_de(m)};
    if (NE_D_UN_MOT(m)) { // les mêmes morceaux que dans charge_dessin()
        u32 h = empreinte(m->mot);
        c.echo = MODELE_MOT | (h & 3) | (h >> 2 & 63) % 5 << 2 | (h >> 8 & 63) % 5 << 5 | (h >> 14 & 63) % 6 << 8 |
                 (h >> 23 & 63) % 5 << 11;
        c.couleurs = mot_reperes;
    }
    return c;
}
#endif

// Le dessin d'un Écho. Pour un mot, il est assemblé à partir de cinq morceaux.
static const u32 *tuiles_de(const Echo *m, int vue) {
    int n = vue == VUE_ICONE ? 128 : 512;
    if (!NE_D_UN_MOT(m)) {
        const u32 *d = vue == VUE_FACE ? mon_front : vue == VUE_DOS ? mon_back : mon_icon;
        return d + m->espece * n;
    }
    static u32 toile[512];
    const u32 *d = vue == VUE_FACE ? mot_front : vue == VUE_DOS ? mot_back : mot_icon;
    u32 h = empreinte(m->mot);
    int corps = h & 3, tete = 4 + (h >> 2 & 63) % 5, visage = 9 + (h >> 8 & 63) % 5,
        ornement = 14 + (h >> 14 & 63) % 6, dos = 20 + (h >> 23 & 63) % 5;
    memset(toile, 0, sizeof toile);
    if (vue != VUE_DOS) pose_morceau(toile, d + dos * n, n);
    pose_morceau(toile, d + corps * n, n);
    pose_morceau(toile, d + tete * n, n);
    if (vue != VUE_DOS) pose_morceau(toile, d + visage * n, n);
    pose_morceau(toile, d + ornement * n, n);
    if (vue == VUE_DOS) pose_morceau(toile, d + dos * n, n); // de dos, les ailes passent devant
    return toile;
}

static void charge_dessin(int tuile, const Echo *m, int vue) {
    charge_sprites(tuile, tuiles_de(m, vue), vue == VUE_ICONE ? 128 : 512);
#ifdef __3DS__
    if (vue == VUE_FACE) scene.dessins[tuile >> 6 & 15] = volume_de(m); // après : charger des tuiles l'efface
#endif
}

// La voix d'un Écho.
static void cri_de(const Echo *m) {
    cri(NE_D_UN_MOT(m) ? 200 + empreinte(m->mot) % 5000 : m->espece, base_de(m, 0));
}
