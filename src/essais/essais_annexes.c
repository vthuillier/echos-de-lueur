// Essais de tout ce que l'histoire ne traverse pas. Compilé avec -DANNEXES.

#ifdef ANNEXES
// Tout ce que l'histoire principale ne traverse pas. tstat[14] : étapes réussies (bits), tstat[15] : numéro de l'étape en cours.
u8 t_catch;

static int presse(const u16 *k) {
    t_scr = k;
    t_wait = 0;
    return 1;
}

static void partie_riche(void) {
    memset(&partie, 0, sizeof partie);
    memcpy(partie.nom, "TEST", 5);
    partie.difficulte = 1;
    for (int f = 1; f < FL_LG_T; f++) leve(f);
    partie.drapeau[FL_FIN3 >> 3] &= ~(1 << (FL_FIN3 & 7));
    leve(FL_TUTO1);
    leve(FL_TUTO2);
    leve(FL_TUTO3);
    partie.chapitre = NB_CHAPITRES;
    for (int i = 0; i < 6; i++) {
        Echo m = nouvel_echo(i * 20 + 5, 100);
        m.talent = 31;
        m.pv = pv_max(&m);
        partie.equipe[i] = m;
    }
    partie.nb_equipe = 6;
    memset(partie.visitees, 255, 16);
    partie.lumens = 9000;
}

static int va_voir(void (*fn)(void), int mon) {
    for (int m = 0; m < NB_CARTES; m++)
        for (int i = 0; i < CARTES[m].nb_personnages; i++)
            if (CARTES[m].personnages[i].action == fn &&
                (mon < 0 || CARTES[m].personnages[i].apparence == 100 + mon)) {
                charge_carte(m, CARTES[m].personnages[i].x, CARTES[m].personnages[i].y + 1, 1);
                personnage_actif = i + 2;
                fondu = 0;
                return 1;
            }
    return 0;
}

static void essais_annexes(void) {
    u32 ok = 0;
    int n = 0;
#define STEP(k, c)              \
    do {                        \
        if (c) ok |= 1u << (k); \
        bilan[14] = ok;         \
        bilan[15] = (k) + 1;    \
    } while (0)
    int t;
    static const u16 K6[] = {T_A, T_A, T_B, 0};
#ifndef MOITIE2
    static const u8 L[] = {SP_AUBOLE, SP_TEMPTRICE, SP_RACINELLE, SP_LOGOSAURE, SP_OMBLANC, SP_MNMORIA};
    partie_riche();
    t_catch = 1;
    for (int i = 0; i < 6; i++)
        if (va_voir(ev_legend, L[i])) {
            int h = carte->personnages[personnage_actif - 2].cache_si;
            ev_legend();
            if (drapeau(h) && partie.accordes[L[i] >> 3] >> (L[i] & 7) & 1 &&
                !entites[personnage_actif].actif)
                n++;
        }
    STEP(0, n == 6 && partie.nb_refuge == 6);
    va_voir(ev_verilumine, -1);
    ev_verilumine();
    STEP(1, drapeau(FL_VERI));
    t_catch = 0;
    partie_riche();
    va_voir(ev_legend, SP_RACINELLE);
    ev_legend();
    STEP(2, !drapeau(FL_LG_R) && entites[personnage_actif].actif); // battu sans être accordé : il reste
    n = 0;
    for (int e = 1; e < 3; e++) {
        partie_riche();
        partie.sort_miroir = e;
        va_voir(ev_miroir_ami, -1);
        ev_miroir_ami();
        n += drapeau(FL_LG_M) && partie.nb_refuge == 1;
    }
    STEP(3, n == 2);
    partie_riche();
    partie.nb_refuge = PLACES_REFUGE;
    va_voir(ev_miroir_ami, -1);
    ev_miroir_ami();
    STEP(4, !drapeau(FL_LG_M) && partie.nb_refuge == PLACES_REFUGE); // Refuge plein : rien n'est perdu
    partie_riche();
    va_voir(ev_colombe, -1);
    memset(partie.accordes, 0, 32);
    n = 0;
    static const u8 N[] = {30, 60, 100, NB_ESPECES};
    for (int i = 0; i < 4; i++) {
        for (int k = 0; k < N[i]; k++) partie.accordes[k >> 3] |= 1 << (k & 7);
        ev_colombe();
        n += drapeau(FL_DX1 + i);
    }
    STEP(5, n == 4 && partie.objets[IT_DIAPOR] == 10 && partie.objets[IT_INFUS] == 20);
    static const u16 K1[] = {T_A, T_B, 0}, K2[] = {T_A, T_A, T_B, 0}, K3[] = {T_B, 0}, K4[] = {T_A, T_B, 0},
                     K5[] = {T_START, T_A, T_A, T_A, T_B, 0};
    partie_riche();
    partie.equipe[2].pv = 1;
    partie.objets[IT_INFUS] = 1;
    presse(K1);
    menu_sac(0, &t);
    STEP(6, partie.equipe[2].pv == pv_max(&partie.equipe[2]) && !partie.objets[IT_INFUS]);
    partie_riche();
    partie.objets[IT_ENCENS] = 2;
    presse(K1);
    menu_sac(0, &t);
    STEP(7, partie.encens == 200 && partie.objets[IT_ENCENS] == 1);
    partie_riche();
    partie.equipe[0].pv = 1;
    partie.objets[IT_SBAUME] = 1;
    presse(K2);
    menu_sac(0, &t);
    STEP(8, partie.equipe[0].pv == 201);
    partie_riche();
    partie.equipe[0].pv = 0;
    partie.objets[IT_SOUVENIR] = 1;
    presse(K2);
    menu_sac(0, &t);
    STEP(9, partie.equipe[0].pv == pv_max(&partie.equipe[0]) / 2);
    partie_riche();
    presse(K4);
    menu_marche();
    STEP(10, partie.lumens == 9000 - OBJETS[0].prix && partie.objets[0] == 1);
    presse(K3);
    menu_marche();
    partie_riche();
    presse(K5);
    menu_refuge();
    STEP(11, partie.nb_equipe == 6 && partie.nb_refuge == 0); // déposer puis reprendre
    partie_riche();
    charge_carte(MAP_BRUMEVAL, 12, 10, 0);
    fondu = 0;
    t_scr = 0;
    n = menu_voyage();
    STEP(12, n == 1 && partie.carte == MAP_PORT);
    n = 0;
    for (int i = 0; i < NB_ESPECES; i++) {
        partie_riche();
        partie.equipe[0] = nouvel_echo(i, 40);
        int e = ESPECES[i].evolue_a;
        if (e) evolue(&partie.equipe[0]);
        n += partie.equipe[0].espece == i + (e != 0) && partie.equipe[0].pv <= pv_max(&partie.equipe[0]);
    }
    STEP(13, n == NB_ESPECES);
    partie_riche();
    en_combat = 1;
    dresseur = 0;
    charge_combat();
    Echo w = nouvel_echo(24, 60);
    n = 0;
    for (int k = 0; k < (int)(sizeof CAPACITES / sizeof *CAPACITES); k++) {
        w.pv = pv_max(&w);
        partie.equipe[0].pv = pv_max(&partie.equipe[0]) / 2;
        entre_en_scene(&adverse, &w, 0);
        entre_en_scene(&allie, &partie.equipe[0], 1);
        adverse.x = 152;
        allie.x = 28;
        fondu = 0;
        redessine_combat();
        attaque(&allie, &adverse, k);
        attaque(&adverse, &allie, k);
        n += w.pv <= pv_max(&w) && partie.equipe[0].pv <= pv_max(&partie.equipe[0]);
    }
    en_combat = 0;
    STEP(14, n == (int)(sizeof CAPACITES / sizeof *CAPACITES));
    n = 0;
    for (int m = 0; m < NB_CARTES; m++) {
        partie_riche();
        charge_carte(m, CARTES[m].nb_passages ? CARTES[m].passages[0].tx : 12, 1, 0);
        fondu = 0;
        for (int k = 0; k < 3; k++) image_monde();
        n += nb_entites <= 18;
    }
    STEP(15, n == NB_CARTES);
    n = 0;
    int nt = sizeof DRESSEURS / sizeof *DRESSEURS;
    for (int i = 0; i < nt; i++) {
        partie_riche();
        partie.difficulte = i & 1 ? 3 : 0;
        charge_carte(MAP_PORT, 18, 8, 0);
        for (int k = 0; k < 6; k++) partie.equipe[k] = nouvel_echo(k * 20 + 5, 100);
        int r = combat(&DRESSEURS[i], 0);
        n += r == 1 || r == 0;
    }
    STEP(16, n == nt);
    partie_riche();
    charge_carte(MAP_PORT, 18, 8, 0);
    note_lieu_de_soin();
    for (int k = 0; k < 6; k++) partie.equipe[k].pv = 0;
    retour_au_soin();
    STEP(17, premier_debout() == 0 && partie.carte == MAP_PORT && partie.lumens == 9000);
    n = 0;
    for (int k = 0; k < 5; k++)
        for (int r = 0; r < 100; r += r < 38 || (r > 44 && r < 92) ? 12 : 1) {
            partie_riche();
            charge_carte(MAP_PORT, 18, 8, 0);
            fondu = 0;
            if (r & 2)
                for (int i = 0; i < 6; i++)
                    partie.equipe[i] = nouvel_echo(i * 3, 15),
                    partie.equipe[i].pv = 3; // triche : jamais de perte
            int it = 0, i2 = 0, l = 0, l2 = 0, h = 0, h2 = 0, c = partie.nb_equipe + partie.nb_refuge,
                mo = partie.lumens;
            for (int i = 0; i < NB_OBJETS; i++) it += partie.objets[i];
            for (int i = 0; i < 6; i++) l += partie.equipe[i].niveau, h += partie.equipe[i].pv;
            triche_resultat(k, r);
            for (int i = 0; i < NB_OBJETS; i++) i2 += partie.objets[i];
            for (int i = 0; i < 6; i++) l2 += partie.equipe[i].niveau, h2 += partie.equipe[i].pv;
            int g = (i2 > it) + (l2 > l) + (partie.nb_equipe + partie.nb_refuge > c) + (partie.lumens > mo) +
                    (h2 > h);
            if (i2 < it || l2 < l || h2 < h || partie.nb_equipe + partie.nb_refuge < c ||
                partie.lumens < mo || ((r < 40 || r > 94) && r & 2 && !g) || en_combat)
                n++;
        }
    partie_riche();
    partie.lumens = 59999;
    memset(partie.objets, 99, NB_OBJETS);
    partie.nb_refuge = PLACES_REFUGE;
    charge_carte(MAP_PORT, 18, 8, 0);
    fondu = 0;
    for (int k = 0; k < 5; k++) {
        triche_resultat(k, 97);
        triche_resultat(k, 10);
    }
    n += partie.lumens != 60000 || partie.nb_refuge != PLACES_REFUGE || partie.objets[IT_DIAPET] != 99 ||
         partie.equipe[0].niveau != 100;
    STEP(18, !n);
#endif
    (void)t;
#ifndef MOITIE1
    { // club : six victoires puis arrêt ; un second passage avec une équipe trop faible doit perdre sans rien coûter
        partie_riche();
        va_voir(ev_club, -1);
        for (int k = 0; k < 6; k++) partie.equipe[k] = nouvel_echo((int[]){2, 5, 8, 32, 35, 38}[k], 100);
        partie.difficulte = 0;
        t_stop = 6;
        ev_club();
        partie.difficulte = 1;
        bilan[60] = partie.record_club << 16 | partie.victoires << 8 | partie.objets[IT_DIAPOR];
        int a = partie.record_club == 6 && partie.objets[IT_DIAPOR] == 3 && partie.victoires == 6;
        int mo = partie.lumens;
        partie.nb_equipe = 1;
        partie.equipe[0] = nouvel_echo(SP_CAILLOCHE, 20);
        partie.equipe[0].capacites[0] = 2;
        for (int i = 1; i < 4; i++) partie.equipe[0].capacites[i] = 255;
        ev_club();
        bilan[61] = partie.record_club << 16 | partie.victoires << 8 | (partie.lumens == mo);
        STEP(19, a && partie.lumens == mo && partie.equipe[0].pv == pv_max(&partie.equipe[0]) &&
                     partie.record_club == 6);
    }
    { // annonces : chaque sorte peut être tirée, suivie et payée
        int s = 0;
        for (int i = 0; i < 200; i++) {
            partie_riche();
            charge_carte(MAP_HALTE, 5, 5, 0);
            fondu = 0;
            nouvelle_annonce();
            int k = partie.annonce, d0 = annonce_reussie();
            if (k == 3) partie.equipe[1] = nouvel_echo(partie.annonce_objet, 50);
            if (k == 1)
                for (int q = 0; q < partie.annonce_but; q++) avance_annonce(0, 0);
            if (k == 2) {
                avance_annonce(1, (partie.annonce_objet + 1) % 6);
                int z = partie.annonce_fait;
                for (int q = 0; q < partie.annonce_but; q++) avance_annonce(1, partie.annonce_objet);
                if (z) d0 = 2;
            }
            if (k == 4)
                for (int q = 0; q < partie.annonce_but + 5; q++) avance_annonce(2, 0);
            if (annonce_reussie() && (!d0 || k == 3))
                s |= 1 << k;
            else {
                s = 0;
                break;
            }
            if (i < 4) {
                int m = partie.lumens;
                ev_annonces();
                if (partie.annonces_reussies != 1 || partie.lumens <= m) {
                    s = 0;
                    break;
                }
            }
        }
        STEP(20, s == 30);
    }
    partie_riche();
    charge_carte(MAP_PORT, 18, 8, 0);
    fondu = 0;
    leve(DRAPEAU_DRESSEUR(TR_LILA));
    n = revanche(TR_LILA);
    STEP(21, n == 1 && partie.victoires == 1);
    partie_riche();
    charge_carte(MAP_PORT, 18, 8, 0);
    fondu = 0;
    partie.victoires = 50;
    memset(partie.accordes, 255, 32);
    memset(partie.iris, 1, 32);
    verifie_medailles();
    {
        int a = compte_bits(partie.medailles, NB_MEDAILLES);
        verifie_medailles();
        STEP(22,
             a > 14 && a == compte_bits(partie.medailles, NB_MEDAILLES) && !(partie.medailles[2] >> 5 & 1));
    }
    { // sauvegardes : auto seulement après une première fois ; partie de version 2 relue ; suite abîmée refusée
        partie_riche();
        charge_carte(MAP_PORT, 18, 8, 0);
        partie.options = 0;
        sauvegarde();
        partie_riche();
        charge_carte(MAP_PORT, 18, 8, 0);
        partie.magie = 0;
        partie.lumens = 7;
        sauvegarde_auto();
        charge_partie();
        int a = partie.lumens == 9000;
        partie.lumens = 8;
        partie.options = OPT_NOAUTO;
        sauvegarde_auto();
        charge_partie();
        a += partie.lumens == 9000;
        partie.lumens = 8;
        sauvegarde_auto();
        charge_partie();
        a += partie.lumens == 8 && partie.x == 18;
        partie.options = 77;
        partie.pas = 99;
        partie.magie = 0x4C554532;
        partie.controle = somme(&partie, TAILLE_V2);
        if (TAILLE_V2 > __builtin_offsetof(Partie, options)) {
            partie.options = partie.misc = 0;
            partie.controle = somme(&partie, TAILLE_V2);
            partie.pas = 99;
        }
        ecrit_sauvegarde(&partie, sizeof partie);
        a += charge_partie() && partie.pas == 0 && partie.options == 0 && partie.lumens == 8 &&
             partie.nb_equipe == 6;
        STEP(23, a == 4);
    }
    partie_riche();
    partie.nb_refuge = 0;
    for (int i = 0; i < 5; i++) partie.refuge[partie.nb_refuge++] = nouvel_echo(40 - i * 7, 10 + i);
    t_box = 3;
    presse(K6 + 1);
    menu_refuge();
    {
        int a = 1;
        for (int i = 1; i < 5; i++) a &= partie.refuge[i - 1].espece <= partie.refuge[i].espece;
        t_box = 4;
        presse(K6 + 1);
        menu_refuge();
        t_box = 0;
        STEP(24, a && partie.nb_refuge == 4 && partie.refuge[0].espece == 19);
    }
    { // irisé : couleurs, sauvegarde dans le Carnet, évolution
        partie_riche();
        Echo m = nouvel_echo(0, 20);
        m.iris = 1;
        accueille(m);
        int a = partie.iris[0] & 1;
        partie.equipe[0] = m;
        evolue(&partie.equipe[0]);
        a += (partie.iris[0] >> 1 & 1) + partie.equipe[0].iris;
        for (int i = 0; i < NB_ESPECES; i++) {
            int d = 0;
            for (int k = 3; k < 16; k++) d += iris_pal[i * 16 + k] != mon_pal[i * 16 + k];
            if (d < 8) a = 0;
        }
        STEP(25, a == 3);
    }
    { // une journée complète sur chaque carte : heure, météo, fenêtres
        n = 0;
        for (int m = 0; m < NB_CARTES; m++) {
            partie_riche();
            charge_carte(m, CARTES[m].nb_passages ? CARTES[m].passages[0].tx : 12, 1, 0);
            fondu = 0;
            u16 d = palette[40];
            int nuit = 0;
            for (int h = 0; h < 1200; h += 100) {
                partie.temps = h;
                image = (image | 63) + 1;
                image_monde();
                nuit += palette[40] != d;
            }
            n += dehors() ? nuit >= 4 : nuit == 0;
        }
        STEP(26, n == NB_CARTES);
    }
#endif
    bilan[10] = 0xF1F1F1F1;
    for (;;) image_suivante();
}
#endif
