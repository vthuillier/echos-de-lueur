// Naître d'un mot : au phare de Port-Question, un mot écrit par le joueur devient un Écho.

// Prépare l'Écho d'un mot, au niveau demandé.
static Echo echo_du_mot(const char *mot, int niveau) {
    Echo m = nouvel_echo(NB_ESPECES + humeur_du_mot(mot), niveau);
    memcpy(m.mot, mot, sizeof m.mot);
    u32 h = empreinte(mot);
    m.talent = 12 + (h >> 17 & 15);
    if (niveau >= 15) { // une capacité d'une autre humeur, choisie par les lettres
        static const u8 AUTRES[6] = {6, 10, 14, 18, 22, 26};
        int k = AUTRES[(h >> 11 & 63) % 6], connue = 0;
        for (int i = 0; i < 4; i++) connue |= m.capacites[i] == k;
        if (!connue) m.capacites[3] = k;
    }
    m.souvenirs = 1 << S_MOT;
    m.pv = pv_max(&m);
    return m;
}

// Le mot s'écrit, la flamme blanchit, et quelqu'un est là.
static void scene_naissance(Echo *m) {
    fondu_vers(16);
    en_combat = 1;
    charge_combat();
    efface_ecran();
    ecrit_au_centre(120, 60, nom_de(m), BLANC);
    joue_musique(SONG_PHARE);
    fondu_vers(0);
    attend(70);
    joue_son(SON_MONTE);
    fondu_vers(-16);
    efface_ecran();
    Camp s = {0};
    s.echo = m;
    charge_echo(&s, 0, 0);
    place_sprite(4, 88, 34, 320, 3, 0, 1);
    fondu_vers(0);
    cri_de(m);
    dit(formate("Le mot tremble, puis ouvre les yeux. %s est né !", nom_de(m)));
    dit(formate("Son humeur : %s. Le même mot donnera toujours le même Écho, dans tous les jeux du monde.",
                HUMEURS[ESPECES[m->espece].type]));
    int place = accueille(*m);
    dit(place == 1   ? "Il rejoint ton équipe."
        : place == 2 ? "Équipe complète : il t'attend au Refuge, à la Halte."
                     : "Le Refuge est plein... Il redevient un mot, en attendant.");
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    efface_ecran();
    en_combat = 0;
    if (place) {
        partie.mots_nes++;
        partie.jour_mot = partie.temps / 1200 + 1;
    }
    recharge_monde();
    joue_musique(carte->musique);
    dessine_monde();
    fondu_vers(0);
}

// Isidore propose d'écrire un mot, une fois par jour de jeu.
static void propose_mot(void) {
    if (partie.jour_mot == partie.temps / 1200 + 1) {
        dit("ISIDORE|Un mot par jour, pas davantage. Un mot, ça se mâche. Reviens demain.");
        return;
    }
    if (!partie.mots_nes)
        dit("ISIDORE|Depuis que la flamme est revenue, il se passe une chose étrange. Les mots qu'on écrit "
            "ici, "
            "s'ils comptent pour quelqu'un, ne restent pas longtemps des mots.");
    if (!oui("ISIDORE|Voudrais-tu en écrire un ? Une fois par jour, le phare écoute.")) return;
    char mot[10];
    fondu_vers(16);
    cache_sprites(0, NB_SPRITES);
    fondu = 0;
    int ecrit_un_mot = saisie("Quel mot ?", mot, 9);
    if (!ecrit_un_mot) {
        recharge_monde();
        dessine_monde();
        dit("ISIDORE|Rien ne vient ? Les meilleurs mots se font attendre.");
        return;
    }
    int n = plus_haut_niveau() - 5;
    Echo m = echo_du_mot(mot, n < 5 ? 5 : n > 50 ? 50 : n);
    scene_naissance(&m);
    dit("ISIDORE|Eh bien ! Prends-en soin. Il est exactement ce que tu as voulu dire.");
}
