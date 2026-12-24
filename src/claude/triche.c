// La triche : Claude veut bien aider, mais se trompe souvent.

// Ajoute un objet, 99 au plus.
static void ajoute_objet(int it, int q) {
    int n = partie.objets[it] + q;
    partie.objets[it] = n > 99 ? 99 : n;
    joue_son(SON_OBTENU);
    dit(formate("Tu reçois : %s x%d !", OBJETS[it].nom, q));
}

// Ajoute de l'argent, 60000 au plus.
static void ajoute_lumens(int q) {
    u32 n = partie.lumens + q;
    partie.lumens = n > 60000 ? 60000 : n;
    joue_son(SON_OBTENU);
    dit(formate("Tu reçois %d lumen%s !", q, q > 1 ? "s" : ""));
}

// Fait gagner un niveau hors combat.
static void monte_de_niveau(Echo *m) {
    if (m->niveau >= 100) {
        dit(formate("%s est déjà au niveau 100. Il te regarde avec pitié.", ESPECES[m->espece].nom));
        return;
    }
    int h = pv_max(m);
    m->niveau++;
    if (m->pv) m->pv += pv_max(m) - h;
    joue_son(SON_MONTE);
    dit(formate("%s passe au niveau %d !", ESPECES[m->espece].nom, m->niveau));
    for (const u8 *l = ESPECES[m->espece].apprend; l[0]; l += 2)
        if (l[0] == m->niveau) apprend(m, l[1]);
    if (ESPECES[m->espece].evolue_a && m->niveau >= ESPECES[m->espece].evolue_a) {
        evolue(m);
        musique_en_cours = 255;
        recharge_monde();
        joue_musique(carte->musique);
        dessine_monde();
    }
}

static void triche_resultat(int k, int r) { // r : 0 à 39 réussi, 40 à 94 raté, 95 à 99 raté en ta faveur
    int ok = r < 40, luck = r > 94;
    Echo *m = &partie.equipe[0];
    if (k == 0) {
        if (ok || luck) {
            for (int i = 0; i < partie.nb_equipe; i++) partie.equipe[i].pv = pv_max(&partie.equipe[i]);
            joue_son(SON_SOIN);
            dit("CLAUDE|Et voilà, toute l'équipe est soignée. J'ai vérifié deux fois.");
            if (luck) {
                dit("CLAUDE|Et j'ai aussi rangé des Infusions dans ton sac. Je ne sais pas pourquoi. "
                    "Garde-les.");
                ajoute_objet(IT_INFUS, 3);
            }
        } else if (r & 1) {
            Echo *z = &partie.equipe[partie.nb_equipe - 1];
            z->pv = pv_max(z);
            joue_son(SON_SOIN);
            dit(formate("CLAUDE|Toute l'équipe est en pleine forme ! ... Attends. Non. Seulement %s. J'ai lu "
                        "la liste à l'envers.",
                        ESPECES[z->espece].nom));
        } else {
            joue_son(SON_NON);
            dit("CLAUDE|C'est fait ! Toute l'équipe est... exactement comme avant. J'ai soigné une équipe "
                "imaginaire. Elle te remercie.");
        }
    }
    if (k == 1) {
        if (ok) {
            dit("CLAUDE|Mille lumens, tout rond. Ne dis rien au Marché.");
            ajoute_lumens(1000);
        } else if (luck) {
            dit("CLAUDE|Mille lumens. Voilà. ... Combien de zéros, dans mille ?");
            ajoute_lumens(10000);
        } else if (r & 1) {
            dit("CLAUDE|Mille lumens, tout de suite ! J'ai juste un petit doute sur la virgule.");
            ajoute_lumens(1);
            dit("CLAUDE|C'était bien la virgule.");
        } else {
            dit("CLAUDE|J'ai calculé : neuf fois sept, soixante-douze, donc te voilà riche !");
            ajoute_lumens(72);
            dit("CLAUDE|On me souffle que neuf fois sept font soixante-trois. Garde la différence.");
        }
    }
    if (k == 2) {
        if (ok) {
            dit("CLAUDE|Dix Diapasons, comme demandé.");
            ajoute_objet(IT_DIAP, 10);
        } else if (luck) {
            dit("CLAUDE|Dix Diapasons tout simples... Tiens, ils brillent beaucoup.");
            ajoute_objet(IT_DIAPET, 10);
            dit("CLAUDE|Mauvaise étagère. Je n'ai rien vu, toi non plus.");
        } else if (r & 1) {
            dit("CLAUDE|Dix Diapasons ! Je suis absolument certain de moi.");
            ajoute_objet(IT_BAUME, 2);
            dit("CLAUDE|Ce sont deux Baumes. J'étais certain, mais j'avais tort. Ça arrive ensemble plus "
                "souvent qu'on ne croit.");
        } else {
            dit("CLAUDE|Dix Diapasons, livrés !");
            ajoute_objet(IT_DIAP, 1);
            dit("CLAUDE|Un. J'ai compté en binaire : un, zéro. Techniquement, c'est dix.");
        }
    }
    if (k == 3) {
        if (ok) {
            dit(formate("CLAUDE|Un niveau pour %s. Facile.", ESPECES[m->espece].nom));
            monte_de_niveau(m);
        } else if (luck) {
            dit("CLAUDE|Un niveau. Un seul. Oups, mon doigt a glissé. Je n'ai pas de doigts.");
            for (int i = 0; i < 3; i++) monte_de_niveau(m);
        } else if (r & 1 && partie.nb_equipe > 1) {
            Echo *z = &partie.equipe[1 + hasard(partie.nb_equipe - 1)];
            dit(formate("CLAUDE|Un niveau pour %s, c'est parti !", ESPECES[m->espece].nom));
            monte_de_niveau(z);
            dit("CLAUDE|Ce n'est pas le bon. Ils se ressemblent, de dos.");
        } else {
            joue_son(SON_NON);
            dit(formate(
                "CLAUDE|%s a gagné un niveau ! De confiance en soi. Ça ne se voit pas dans les chiffres.",
                ESPECES[m->espece].nom));
        }
    }
    if (k == 4) {
        if (partie.nb_equipe == 6 && partie.nb_refuge == PLACES_REFUGE) {
            dit("CLAUDE|Ton Refuge est plein à craquer. Même en trichant, je ne sais pas pousser les murs.");
            return;
        }
        int lv = m->niveau > 8 ? m->niveau - 3 : 5, sp = r & 1 ? SP_CAILLOCHE : SP_GERMOT;
        if (ok || luck) {
            do sp = hasard(NB_ESPECES);
            while (ESPECES[sp].facilite <= 45);
            if (luck) lv = m->niveau < 95 ? m->niveau + 5 : 100;
        }
        dit("CLAUDE|Un Écho rare ? J'en connais un très, très rare. Ferme les yeux.");
        int w = accueille(nouvel_echo(sp, lv));
        joue_son(SON_OBTENU);
        dit(formate("%s, niveau %d, %s", ESPECES[sp].nom, lv,
                    w == 1 ? "rejoint ton équipe !" : "t'attend au Refuge !"));
        dit(ok     ? "CLAUDE|Tu vois ? Quand je me concentre..."
            : luck ? "CLAUDE|Il est plus fort que prévu. Je ne pose pas de questions, et tu ne poses pas de "
                     "questions."
            : sp == SP_CAILLOCHE
                ? "CLAUDE|D'accord, c'est un caillou. Mais un caillou rare. Enfin... Non. C'est un caillou."
                : "CLAUDE|On me dit qu'il y en a plein les buissons. Celui-ci est rare pour moi.");
    }
}

// Demande à Claude de tricher.
static void menu_triche(void) {
    static const char *const O[] = {"Soigner l'équipe", "Des lumens",   "Des Diapasons",
                                    "Un niveau",        "Un Écho rare", "En fait, non"};
    static u8 n;
    if (!partie.nb_equipe) {
        dit("CLAUDE|Tricher avant même d'avoir un Écho ? J'admire l'ambition. Choisis-en un d'abord.");
        return;
    }
    static const char *const I[] = {
        "CLAUDE|Tricher ? Je ne devrais pas. ... Bon. Je préviens : je suis bien meilleur en conseils qu'en "
        "triche.",
        "CLAUDE|Encore ? Cette fois, je suis sûr à cent pour cent. C'est justement ce qui m'inquiète.",
        "CLAUDE|J'ai relu mes notes de triche. Elles étaient à l'envers. Demande toujours.",
        "CLAUDE|Je te rappelle que je me trompe plus d'une fois sur deux. Tu reviens quand même. C'est "
        "touchant."};
    int k = demande(I[n], O, 6);
    n = (n + 1) & 3;
    if (k == 5) {
        dit("CLAUDE|Sage décision. Je me serais sûrement trompé.");
        return;
    }
    if (partie.triches < 255) partie.triches++;
    a_verifier = 1;
    triche_resultat(k, hasard(100));
}
