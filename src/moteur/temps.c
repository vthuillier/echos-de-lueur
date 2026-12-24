// Le coeur qui bat : le hasard, et l'attente de l'image suivante (60 par seconde).

#ifdef TEST
static u16 touches_robot(void);
static int choix_force(const char *const *o, int n);
#endif
static void avance_etincelles(void);
#ifdef __3DS__
static void decrit_la_scene(void);
#endif
static void (*scene_vivante)(void); // ce qui bouge à chaque image, même pendant un dialogue (cinéma)
static u8 film, film_passe;         // une cinématique est en cours ; le joueur a pressé START pour la passer
static u8 menu_ouvert; // le fond des menus occupe les plans : à remplacer avant de montrer autre chose
static u8 en_combat, monde_visible;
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

// Affiche l'image, attend la suivante, puis lit les touches. Tout le jeu passe par ici.
static void image_suivante(void) {
    if (scene_vivante) scene_vivante();
    if (menu_ouvert) { // les flammes montent, la lumière glisse
        ecart_x[1] = image / 6;
        ecart_y[1] = image / 4;
        ecart_x[2] = -(s32)(image / 3);
    }
    avance_etincelles();
#ifdef __3DS__
    relief = menu_ouvert     ? RELIEF_MENU
             : en_combat     ? RELIEF_COMBAT
             : monde_visible ? RELIEF_MONDE
                             : RELIEF_TABLEAU;
    decrit_la_scene();
    bas_image();
#endif
    console_image();
    image++;
#if defined TEST && !defined VITRINE
    touches = touches_robot();
#endif
#ifdef __3DS__
    bas_doigt();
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
