// Découvrir un lieu : la première fois qu'on arrive quelque part dehors, la caméra en fait le tour.

// Panorama : la caméra glisse vers le côté de la carte le plus éloigné, puis revient.
static void panorama(void) {
    int dx = carte->w * 16 - HEROS.px * 2, dy = carte->h * 16 - HEROS.py * 2;
    dx = dx > 150 ? 150 : dx < -150 ? -150 : dx;
    dy = dy > 130 ? 130 : dy < -130 ? -130 : dy;
    bandes_vers(14, 7);
    regarde(dx, dy, 80);
    ecrit_au_centre(121, 121, carte->nom, ENCRE);
    ecrit_au_centre(120, 120, carte->nom, BLANC);
    for (int i = 0; i < 40 && !touches_neuves; i++) image_monde();
    efface_ecran();
    regarde(0, 0, 50);
    bandes_vers(0, 7);
}

static void decouvre_lieu(void) {
    if (partie.carte == MAP_BRUMEVAL && !drapeau(FL_VU_VILLAGE)) {
        leve(FL_VU_VILLAGE);
        if (drapeau(FL_STARTER)) return; // une partie d'avant cette scène
        bandes_vers(14, 7);
        dit("Ce matin, à Brumeval, personne ne se parle. Même les mouettes se taisent.");
        regarde(0, 128, 90);
        dit("L'atelier de Colombe est là, au sud. Une petite lumière bouge derrière la vitre.");
        regarde(0, 0, 50);
        bandes_vers(0, 7);
        return;
    }
    if (nouveau_lieu && dehors()) panorama();
    nouveau_lieu = 0;
}
