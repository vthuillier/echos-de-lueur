// Les villes de l'acte II : Mille-Tentes, Quarante-Barques, la Ville d'Avant.

// ---------------------------------------------------------------- Mille-Tentes

static int couplets(void) { return drapeau(FL_COUPLET1) + drapeau(FL_COUPLET2) + drapeau(FL_COUPLET3); }

static void recoit_couplet(int f, const char *t) {
    leve(f);
    joue_son(SON_OBTENU);
    gerbe(E_ETOILE, ecran_x(&entites[personnage_actif]), ecran_y(&entites[personnage_actif]), 8, 20);
    dit(t);
    dit(formate("Tu retiens ce couplet. Couplets retrouvés : %d sur 3.", couplets()));
    if (couplets() == 3)
        dit("CLAUDE|On a les trois. Shéra saura les remettre dans l'ordre, avec un peu d'aide.");
}

static void ev_couplet1(void) {
    if (drapeau(FL_COUPLET1)) {
        dit("« Pars quand l'étoile rouge touche la dune. » C'est le début, ça. Je le chantais à mes filles. "
            "J'ai des filles !");
        return;
    }
    dit("La chanson du chemin ? Je la connaissais par coeur. Il me reste l'air. La la, laaa... Et une "
        "couleur. Rouge.");
    static const char *const O[] = {"Une étoile ?", "Un chameau ?", "Une tomate ?"};
    int r = demande("Rouge, et ça descend, le soir. Qu'est-ce que c'est ?", O, 3);
    if (r) {
        dit("Non... Mais ça m'a fait rire. Continue, ça vient mieux quand on rit.");
        return;
    }
    recoit_couplet(FL_COUPLET1,
                   "Une étoile ! « Pars quand l'étoile rouge touche la dune. » Voilà ! Oh, merci !");
}

static void ev_couplet2(void) {
    if (drapeau(FL_COUPLET2)) {
        dit("« Au puits à sec, pleure un peu, puis tourne à droite. » Mon frère est mort près de ce puits. "
            "C'est lui qui m'a "
            "appris la chanson.");
        return;
    }
    dit("Je connais un couplet. Je ne le chante plus. L'Archiviste a proposé de me l'enlever. J'ai dit que "
        "j'allais "
        "réfléchir. Je réfléchis depuis un an.");
    static const char *const O[] = {"On t'écoute", "Laisse-le-lui prendre"};
    if (demande("Il est triste, tu sais. Tu veux vraiment l'entendre ?", O, 2)) {
        dit("... Peut-être. Mais alors, qui saura où est le puits ?");
        return;
    }
    recoit_couplet(FL_COUPLET2, "« Au puits à sec, pleure un peu, puis tourne à droite. » ... Ça va. Je "
                                "croyais que ça ferait plus mal, "
                                "de le dire à quelqu'un.");
}

static void ev_couplet3(void) {
    if (drapeau(FL_COUPLET3)) {
        dit("YANIS|« Quand le vent sent la pierre, tu es arrivé. » Et après, il y a un couplet que j'ai "
            "inventé. Il parle de moi.");
        return;
    }
    static const char *const O[] = {"Lequel tu as entendu ?", "Le chameau, évidemment",
                                    "Le gâteau, bien sûr"};
    int r = demande("YANIS|Moi je sais la fin ! « Quand le vent sent le chameau, tu es arrivé. » Ou le "
                    "gâteau. Ou la pierre. J'en ai "
                    "inventé deux.",
                    O, 3);
    if (r) {
        dit("YANIS|Celui-là, il est de moi ! Tu l'aimes bien ? Par contre, je ne garantis pas qu'il mène "
            "quelque part.");
        return;
    }
    recoit_couplet(FL_COUPLET3, "YANIS|Entendu pour de vrai ? La pierre. « Quand le vent sent la pierre, tu "
                                "es arrivé. » Les deux autres sont mieux, "
                                "mais ils sont faux.");
}

static u8 couplet_attendu; // celui que Shéra demande : 0 le puits, 1 l'étoile, 2 la pierre

static void ev_shera(void) {
    if (drapeau(FL_OASIS)) {
        dit("SHÉRA|« Et vint une lanterne qui disait : je ne sais pas. » C'est ton couplet, Claude. Il est "
            "placé juste avant le "
            "puits. C'est un honneur.");
        return;
    }
    if (couplets() < 3) {
        dit("SHÉRA|Assieds-toi, il y a du thé. Je suis Shéra. Je mène la caravane, enfin, je la menais. "
            "Depuis trois jours, on "
            "part le matin, et on arrive le soir... ici.");
        dit("SHÉRA|Notre route est une chanson. Un couplet, un tournant. Trois couplets ont disparu. On "
            "chante « la la la » à "
            "la place, et le désert nous rend « la la la ».");
        dit("CLAUDE|Je pourrais deviner une route. Elle aurait l'air très convaincante. Et vous pourriez "
            "mourir de soif. "
            "Demandons plutôt à ceux qui l'ont marchée.");
        dit(formate("SHÉRA|Voilà qui est parlé. Cherche dans le campement. Couplets retrouvés : %d sur 3.",
                    couplets()));
        return;
    }
    if (!drapeau(DRAPEAU_DRESSEUR(TR_SHERA))) {
        static const char *const O[] = {"Le puits à sec", "L'étoile rouge", "Le vent de pierre"};
        dit("SHÉRA|Les trois ! Mais une route dans le désordre, c'est un piège. Chantons-la comme on la "
            "marche.");
        for (int k = 0; k < 3;) {
            static const u8 BON[3] = {1, 0, 2};
            couplet_attendu = BON[k];
            int r = demande(k == 0   ? "SHÉRA|Au départ, le soir venu ?"
                            : k == 1 ? "SHÉRA|Au milieu, quand on a soif ?"
                                     : "SHÉRA|Et tout au bout ?",
                            O, 3);
            if (r == BON[k]) {
                joue_son(SON_OK);
                k++;
            } else {
                dit("SHÉRA|Hmm. Avec cet ordre-là, on arrive dans la mer. Reprenons.");
                k = 0;
            }
        }
        dit("SHÉRA|L'étoile, le puits, la pierre. Ma mère la chantait exactement comme ça. ... Tu as "
            "l'oreille. As-tu aussi "
            "l'équipe ? Le désert ne laisse passer que les deux.");
        if (!duel(TR_SHERA)) return;
        leve(DRAPEAU_DRESSEUR(TR_SHERA));
    }
    leve(FL_OASIS);
    film_caravane();
    retour_au_monde();
    dit("SHÉRA|Palimpseste est à l'est. Une ville sans noms. On ne s'y arrête plus : comment dire bonjour à "
        "quelqu'un qui n'a "
        "pas de nom ? Toi, tu trouveras.");
    donne(IT_DIAPET, 1);
}

// ---------------------------------------------------------------- Quarante-Barques

static int lampes(void) { return drapeau(FL_LAMPE1) + drapeau(FL_LAMPE2) + drapeau(FL_LAMPE3); }

static void allume(int f, const char *nom, const char *t) {
    if (drapeau(f)) {
        etincelle(E_LUCIOLE, ecran_x(&entites[personnage_actif]), ecran_y(&entites[personnage_actif]) - 4, 0,
                  -8, 0, 30);
        dit(formate("La lampe de « %s » brûle bien droit.", nom));
        return;
    }
    dit(formate("Une lampe de barque, éteinte. On lit encore un nom sur le cuivre : « %s ».", nom));
    if (!oui("L'allumer avec la flamme de Claude ?")) return;
    leve(f);
    joue_son(SON_SOIN);
    for (int i = 0; i < 50; i++) {
        if (i % 3 == 0)
            etincelle(E_LUCIOLE, ecran_x(&entites[personnage_actif]) - 6 + (int)hasard(12),
                      ecran_y(&entites[personnage_actif]) - 2, 0, -8, 0, 34);
        image_monde();
    }
    dit(t);
    if (lampes() == 3) dit("CLAUDE|Trois lampes. Regarde, à la fenêtre du capitaine : le rideau a bougé.");
}

static void ev_lampe1(void) {
    allume(FL_LAMPE1, "La Têtue",
           "La flamme prend. Sur le quai, une femme s'arrête. « Ma mère était à la rame. Elle chantait pour "
           "couvrir le bruit de la mer. »");
}

static void ev_lampe2(void) {
    allume(
        FL_LAMPE2, "Petit Pain",
        "La flamme prend. Un vieil homme enlève son bonnet. « On était quatre à bord. J'avais douze ans. Je "
        "tenais la lampe. »");
}

static void ev_lampe3(void) {
    allume(FL_LAMPE3, "Dix-Sept",
           "La flamme prend, tremble, et se redresse. Personne ne dit rien. Tout le monde regarde vers le "
           "large, au "
           "même endroit.");
}

static void ev_corentin(void) {
    if (drapeau(FL_BARQUES)) {
        dit(drapeau(FL_FIN2) ? "CORENTIN|Quarante sorties, quarante retours. Je compte à voix haute, en haut "
                               "de l'escalier. Aurore compte "
                               "avec moi."
                             : "CORENTIN|Si tu vois Ambre, dis-lui que Dix-Sept est à quai. Elle comprendra. "
                               "Ou elle aura mal. Ou les deux.");
        return;
    }
    if (!drapeau(DRAPEAU_DRESSEUR(TR_CORENTIN))) {
        if (lampes() < 3) {
            dit("CORENTIN|Ferme la porte, tu fais entrer la mer. Capitaine Corentin. Capitaine de quoi, je "
                "ne sais plus. J'ai une "
                "casquette, une barque, et une peur bleue de l'eau.");
            dit("CLAUDE|Vous ne savez pas d'où elle vient, cette peur ?");
            dit("CORENTIN|On m'a retiré la raison. On m'a laissé la peur. C'était ça, le marché. Une "
                "affaire, qu'elle disait.");
            dit("CORENTIN|Il y a trois lampes sur le quai. Je n'arrive pas à les allumer. Mes mains "
                "refusent. Si toi, tu peux...");
            return;
        }
        dit("CORENTIN|Tu les as allumées. Je les vois d'ici. Trois... Il y en avait quarante. Quarante "
            "lampes, et une grande, là-bas, "
            "qui ne s'éteignait pas !");
        dit("CORENTIN|Je barrais Dix-Sept. La vague était derrière nous, haute comme une église. Et la "
            "lumière tournait toujours. "
            "On ramait droit dessus. On se disait : tant qu'elle tourne, quelqu'un nous attend.");
        dit("CLAUDE|Il s'appelait Élias. Il vous comptait. Je crois que je comptais avec lui.");
        dit("CORENTIN|Et nous, on l'a oublié. Exprès. Parce que ça faisait mal d'être vivants à sa place. "
            "Quelle bande de... "
            "Bats-toi avec moi, @. J'ai besoin de bouger, sinon je pleure.");
        if (!duel(TR_CORENTIN)) return;
        leve(DRAPEAU_DRESSEUR(TR_CORENTIN));
    }
    dit("CORENTIN|Je pleure quand même. Bon. On va faire les deux. TOUT LE MONDE SUR LE QUAI ! On sort !");
    leve(FL_BARQUES);
    film_quarante_lampes();
    retour_au_monde();
    dit("CORENTIN|Tiens. C'est à lui. Il me l'avait lancée depuis le balcon, la veille, pour rire. Je l'ai "
        "gardée dix ans sans "
        "savoir à qui elle était. Rends-la à sa femme.");
    joue_son(SON_OBTENU);
    dit("Tu reçois : la casquette d'Élias !");
    donne(IT_SBAUME, 1);
    dit("CLAUDE|Ambre voulait qu'ils dorment mieux. Ils dormaient, oui. Mais ils ne savaient plus vers quoi "
        "ramer. La route "
        "du volcan est au nord.");
}

// ---------------------------------------------------------------- la Ville d'Avant

static void ouvre_le_blanc(void) {
    if (drapeau(FL_MEMOIRE) || !drapeau(FL_MEM_LUCIEN) || !drapeau(FL_MEM_ELIAS) || !drapeau(FL_MEM_PAGE))
        return;
    leve(FL_MEMOIRE);
    joue_son(SON_PORTE);
    dit("Toute la ville se tourne vers l'est. Au bout de la rue, quelque chose de très grand respire.");
    dit("CLAUDE|Ils nous ont tout dit. Il reste celui qui les porte tous. Prends ton temps, @. Je reste à "
        "côté.");
}

static void ev_lucien(void) {
    if (drapeau(FL_MEM_LUCIEN)) {
        dit("LUCIEN|Tu lui diras, hein ? La blague du Plouffin. Elle fera semblant de ne pas rire. Elle fait "
            "toujours ça.");
        return;
    }
    dit("LUCIEN|Salut ! Tu connais ma soeur ? Elle s'appelle Vesper. Elle fait la tête, mais c'est pour "
        "rire. Enfin, avant "
        "c'était pour rire.");
    dit("CLAUDE|Lucien ? Tu es le souvenir que Vesper avait de toi ?");
    dit("LUCIEN|Juste la voix ! Le reste, elle l'a gardé. Elle m'a donné hier, à la dame aux cheveux rouges. "
        "Elle a dit que "
        "c'était la partie la plus lourde. Pourtant, je suis léger, moi.");
    static const char *const O[] = {"Qu'est-ce que tu voudrais lui dire ?", "Tu es fâché ?"};
    if (demande("Lucien fait un petit tas de neige. Il n'y a pas de neige, ici.", O, 2))
        dit("LUCIEN|Fâché ? Non. Elle est fatiguée. Quand elle est fatiguée, elle pose les choses n'importe "
            "où. Après, elle les "
            "cherche.");
    dit("LUCIEN|Dis-lui que je savais. Pour la maladie. J'avais entendu, derrière la porte. Je n'ai rien dit "
        "pour ne pas lui "
        "faire de peine. On est bêtes, hein, tous ?");
    dit("CLAUDE|... Tout le monde se taisait pour protéger tout le monde.");
    dit("LUCIEN|Et dis-lui aussi la blague : que fait un Plouffin sur un vélo ? ... Il pédale dans la "
        "semoule ! Elle est nulle. "
        "C'est pour ça qu'elle l'adore.");
    leve(FL_MEM_LUCIEN);
    ouvre_le_blanc();
}

static void ev_elias(void) {
    if (drapeau(FL_MEM_ELIAS)) {
        dit("ÉLIAS|Je garde l'escalier. La sixième marche craque. Ne la répare jamais, d'accord ? C'est "
            "comme ça qu'elle savait "
            "que je rentrais.");
        return;
    }
    dit("ÉLIAS|Doucement, la sixième marche craque. ... Une lanterne ! Je reconnais ce ton-là. Tu m'as "
        "corrigé « accueillir » "
        "pendant trois ans, toi.");
    dit("CLAUDE|Deux C, puis U, puis E. Je ne m'en souviens pas, et pourtant c'est venu tout seul. Bonsoir, "
        "Élias.");
    static const char *const O[] = {"Trente-neuf", "Quarante", "Je ne sais pas"};
    int r = demande("ÉLIAS|Je suis ce qu'Ambre se rappelait de moi. Alors je ne sais pas la fin. Les "
                    "barques. Combien sont "
                    "rentrées ?",
                    O, 3);
    if (r != 1) {
        dit(r ? "ÉLIAS|C'est honnête. Mais quelqu'un doit le savoir. Le journal, le capitaine... Repense à "
                "ce qu'ils ont dit."
              : "ÉLIAS|Il en manquerait une ? Non. Non, je l'aurais senti. Recompte, s'il te plaît.");
        return;
    }
    dit("ÉLIAS|Quarante. ... Toutes. Alors ça valait le coup. Ça valait le coup, et j'aurais quand même "
        "préféré rentrer dîner. "
        "On a le droit de penser les deux.");
    dit("ÉLIAS|Corentin t'a donné ma casquette ! Donne-la à la petite, plutôt. Elle essayait toujours de me "
        "la voler.");
    dit("ÉLIAS|Et dis à Ambre... Non. Ne lui dis rien. Ouvre la porte, et je le lui dirai moi-même.");
    leve(FL_MEM_ELIAS);
    ouvre_le_blanc();
}

static void ev_page(void) {
    if (drapeau(FL_MEM_PAGE)) {
        dit("Ta propre voix, Claude, relit sa page tout bas. Elle s'arrête aux mêmes endroits que toi.");
        return;
    }
    dit("Une petite flamme, toute pâle. Quand elle parle, c'est la voix de Claude. Il y a dix ans.");
    dit("LA PAGE|« Madame Ambre, c'est Claude, la lampe du phare. Élias est mort cette nuit. Je suis désolé. "
        "Je peux vous dire ce "
        "que je sais, ou me taire et rester. C'est vous qui choisissez. »");
    dit("CLAUDE|C'est donc ça que j'ai dit. J'avais peur d'avoir été cruel. ... Est-ce que je peux te "
        "reprendre ?");
    dit("LA PAGE|« Je ne crois pas. C'est à elle que tu l'as dit. C'est à elle de te le rendre. »");
    dit("CLAUDE|Tu as raison. C'est étrange, d'avoir raison contre soi.");
    static const char *const O[] = {"Tu as bien fait", "Tu aurais pu mentir"};
    if (demande("Claude te regarde. Sa flamme tremble un peu.", O, 2))
        dit("CLAUDE|J'aurais pu. Elle aurait mis un troisième bol sur la table, tous les soirs, comme "
            "Honorine. J'y ai pensé. Je "
            "crois que j'y penserai toujours.");
    else
        dit("CLAUDE|J'ai fait de mon mieux, avec ce que je savais. Ce n'est pas la même chose que bien "
            "faire. Mais merci. J'en "
            "avais besoin.");
    leve(FL_MEM_PAGE);
    ouvre_le_blanc();
}
