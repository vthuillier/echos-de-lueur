// L'entrée en scène d'un Premier Mot : rien à voir avec un Écho des hautes herbes.
// La rencontre elle-même, et tout ce qui la précède, est dans src/histoire/legendes.c.

// Numéro (humeur + 1) du Premier Mot qu'on affronte, ou 0 : la musique, l'entrée et les mots en dépendent.
static u8 premier_mot_en_combat;

// Une couleur à f seizièmes de chemin entre le blanc (0) et elle-même (16).
static u16 sort_du_blanc(u16 c, int f) {
    int r = 31 + (((c & 31) - 31) * f >> 4), v = 31 + (((c >> 5 & 31) - 31) * f >> 4),
        b = 31 + (((c >> 10 & 31) - 31) * f >> 4);
    return r | v << 5 | b << 10;
}

// Le monde bat comme un coeur, puis se referme en cadres depuis les bords jusqu'au noir.
static void transition_premier_mot(void) {
    joue_son(SON_TONNERRE);
    for (int i = 0; i < 4; i++) {
        fondu_vers(-16);
        fondu_vers(0);
        joue_son(SON_CHOC);
    }
    for (int i = 0; i < 20; i++) {
        int x = i * 6, y = i * 4;
        rectangle(x, y, 240 - 2 * x, 4, i & 1 ? NUIT : JAUNE);
        rectangle(x, 156 - y, 240 - 2 * x, 4, i & 1 ? NUIT : JAUNE);
        rectangle(x, y, 6, 160 - 2 * y, i & 1 ? NUIT : BLANC);
        rectangle(234 - x, y, 6, 160 - 2 * y, i & 1 ? NUIT : BLANC);
        decalage_x = i & 1 ? 3 : -3;
        image_suivante();
    }
    decalage_x = 0;
    rectangle(0, 0, 240, 160, NUIT);
    fondu = 16;
    image_suivante();
}

// Il n'entre pas par le bord : la lumière se rassemble, et il se dresse à sa place, blanc, puis en couleurs.
static void apparition_premier_mot(Camp *s) {
    u16 couleurs[16];
    u16 *p = palette + 256 + s->tuile * 16;
    memcpy(couleurs, p, 32);
    for (int k = 1; k < 16; k++) p[k] = 0x7FFF;
#ifdef __3DS__
    Combattant *volume = &scene.camps[s->tuile];
    volume->lumiere = 0x7FFF;
    volume->blanc = 16;
#endif
    joue_son(SON_MONTE);
    for (int i = 0; i < 48; i++) {
        int a = i * 23, r = 62 - i;
        etincelle(E_ETOILE, 180 + cosinus(a) * r / 127, 44 + sinus(a) * r / 127, -cosinus(a) / 6, -sinus(a) / 6, 0,
                  16);
        images_combat(1);
    }
    s->x = 152;
    fondu = -16;
    joue_son(SON_FRACAS);
    for (int i = 0; i <= 32; i++) {
        for (int k = 1; k < 16; k++) p[k] = sort_du_blanc(couleurs[k], i / 2);
#ifdef __3DS__
        volume->blanc = 16 - i / 2;
#endif
        if (fondu < 0) fondu += 2;
        decalage_x = i < 24 ? (i & 2 ? 1 : -1) * (24 - i) / 6 : 0;
        images_combat(1);
    }
    decalage_x = 0;
    gerbe(E_ETOILE, milieu_x(s), milieu_y(s), 16, 40);
}
