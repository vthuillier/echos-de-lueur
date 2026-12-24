// Accorder un Écho sauvage avec un Diapason.

static void avance_annonce(int k, int a);
static int fait_nuit(void);
static u8 a_verifier; // chk : médailles et sauvegarde à revoir
static int menu_equipe(int mode);
static int menu_sac(int battle, int *target);

// Redessine le combat après un menu.
static void retour_au_combat(void) {
    charge_combat();
    charge_echo(&adverse, 0, 0);
    charge_echo(&allie, 1, 1);
    redessine_combat();
    dessine_camps();
}

static int capture_forcee(void) {
#ifdef ANNEXES
    extern u8 t_catch;
    return t_catch;
#else
    return 0;
#endif
}

// Fait sonner un Diapason. Rend 1 si l'Écho accepte.
static int capture(int it) {
    int gold = it == IT_DIAPET ? 4 : it == IT_DIAPOR ? 2 : 1;
    int mx = pv_max(adverse.echo),
        r = ESPECES[adverse.echo->espece].facilite * (3 * mx - 2 * adverse.echo->pv) / (3 * mx) * gold;
    if (adverse.trouble || adverse.usure) r = r * 3 / 2;
    redessine_combat();
    message("Le Diapason vibre...");
    int ok = (int)hasard(255) < r, n = ok ? 3 : hasard(3);
    for (int k = 0; k <= n && k < 3; k++) {
        joue_son(SON_SOIN);
        for (int i = 0; i < 34; i++) {
            for (int j = 0; j < 4; j++) {
                int q = (i + j * 8) % 34;
                static const s8 dx[4] = {1, -1, 1, -1}, dy[4] = {1, 1, -1, -1};
                place_sprite(8 + j, adverse.x + 24 + dx[j] * q, adverse.y + 24 + dy[j] * q * 2 / 3,
                             512 + 4 * (gold > 1 ? 1 : 6), 0, 3 + (gold > 1 ? 1 : 6), 0);
            }
            images_combat(1);
        }
        cache_sprites(8, 12);
        secoue = 1; // il hésite
        images_combat(8);
        secoue = 0;
    }
    if (!ok) {
        message(formate("%s n'est pas d'accord... pas encore.", nom_de(adverse.echo)));
        return 0;
    }
    joue_son(SON_OBTENU);
    gerbe(E_ETOILE, milieu_x(&adverse), milieu_y(&adverse), 10, 34);
    gerbe(E_COEUR, milieu_x(&adverse), milieu_y(&adverse), 6, 18);
    int y = adverse.y;
    for (int i = 0; i < 32; i++) { // il saute de joie
        adverse.y = y - (i % 16 < 8 ? i % 16 : 15 - i % 16);
        images_combat(1);
    }
    adverse.y = y;
    message(formate("%s s'accorde à toi !", nom_de(adverse.echo)));
    return 1;
}
