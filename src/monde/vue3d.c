// Décrit à la 3DS ce qu'elle doit montrer en volume : qui est où, l'heure, le combat. Appelée à chaque image.

static void decrit_la_scene(void) {
    scene.genre = menu_ouvert                           ? SCENE_PLATE
                  : en_combat && scene.combat_pret      ? SCENE_COMBAT
                  : monde_visible && !scene.combat_pret ? SCENE_MONDE
                                                        : SCENE_PLATE;
    scene.image = image;
    scene.carte = partie.carte;
    scene.ambiance = en_tour.decor ? en_tour.decor - 1 : CARTES[partie.carte].ambiance;
    scene.teinte[0] = teinte_r;
    scene.teinte[1] = teinte_v;
    scene.teinte[2] = teinte_b;
    scene.motif = motif.duree > 0;
    scene.temps[0] = TEMPS[ciel_combat.temps].r;
    scene.temps[1] = TEMPS[ciel_combat.temps].v;
    scene.temps[2] = TEMPS[ciel_combat.temps].b;
    scene.brume = ciel_combat.temps == BRUME;
    for (int i = 0; i < 2; i++) {
        scene.camps[i].elan -= scene.camps[i].elan > 0;
        scene.camps[i].choc -= scene.camps[i].choc > 0;
    }
    if (scene.regard_duree && !--scene.regard_duree) scene.regard = 0;
    if (scene.genre != SCENE_MONDE) return;
    scene.vue_x = vue_x;
    scene.vue_y = vue_y;
    scene.nb_acteurs = 0;
    for (int i = 0; i < nb_entites; i++) {
        const Entite *e = &entites[i];
        if (e->actif)
            scene.acteurs[scene.nb_acteurs++] =
                (Acteur){e->px,   e->py,        e->echo, i, e->dir, e->anim, e->apparence,
                         i == 1 ? 2 : e->apparence >= LK_ITEM};
    }
    // les fractions de pixel de la marche au stick, pour une image sans à-coups
    if (HEROS.actif && libre_x >> 8 == HEROS.px && libre_y >> 8 == HEROS.py) {
        float fx = (libre_x & 255) / 256.f, fy = (libre_y & 255) / 256.f;
        scene.acteurs[0].px += fx;
        scene.acteurs[0].py += fy;
        if (vue_x == HEROS.px + 8 - 120) scene.vue_x += fx;
        if (vue_y == HEROS.py + 8 - 80) scene.vue_y += fy;
    }
}
