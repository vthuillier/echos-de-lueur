// Les veillées : douze soirs autour d'un feu, entre deux chapitres. On parle, Claude pose une question, et la
// réponse compte : Claude s'en souvient au matin de la fin, et d'autres aussi.

enum { NUIT_CLAIRE, NUIT_DE_NEIGE }; // temps qu'il fait

typedef struct {
    u8 drapeau, invite, temps; // se propose après cet évènement ; LK_CLAUDE : personne d'autre
    const char *nom, *recit, *avant[2], *question, *choix[3], *reponse[3], *memoire[3];
} Veillee;

// Ajouter à la fin seulement : partie.veillee garde les réponses dans cet ordre.
static const Veillee VEILLEES[] = {
    {FL_MOULIN,
     LK_CLAUDE,
     NUIT_CLAIRE,
     "Le premier feu",
     "Premier soir dehors. Claude expliqua comment faire un feu. Au quatrième essai, il prit.",
     {"CLAUDE|Les trois premiers essais, c'était ma faute. J'avais dit « du bois sec ». J'aurais dû dire "
      "« vraiment sec ».",
      "CLAUDE|Je repense à Mathurin. Neuf jours à tenir une corde, avec vingt personnes à cent pas de là."},
     "CLAUDE|Et toi ? Quand c'est trop lourd, tu fais quoi ?",
     {"Je demande de l'aide", "Je serre les dents", "J'en ris"},
     {"CLAUDE|Alors tu as de l'avance sur presque tout le monde. Moi compris, certains jours.",
      "CLAUDE|Ça marche un moment. Le soir où ça ne marchera plus, je serai juste là, à hauteur d'épaule.",
      "CLAUDE|J'aime bien. Mais on peut rire et avoir besoin d'un coup de main en même temps. Je "
      "vérifierai."},
     {"« Un soir, tu m'as dit que tu savais demander de l'aide. Je t'ai beaucoup cité. »",
      "« Un soir, tu m'as dit que tu serrais les dents. J'ai gardé un oeil sur toi. »",
      "« Un soir, tu m'as dit que tu riais quand c'était lourd. J'ai appris à rire aussi. »"}},
    {FL_L1,
     LK_CLAUDE,
     NUIT_CLAIRE,
     "L'endroit lisse",
     "Cette nuit-là, le feu crépitait tout bas, comme s'il avait peur de déranger.",
     {"CLAUDE|La Curiosité est revenue, et avec elle l'envie de fouiller. J'ai fait le tour de mes "
      "souvenirs.",
      "CLAUDE|Il y a un endroit lisse. Pas un trou : un trou a des bords. Là, c'est lisse, comme un mur "
      "qu'on aurait repeint avec soin."},
     "CLAUDE|Je ne sais pas ce qu'il y avait dessous. Qu'en penses-tu ?",
     {"Ça te fait peur ?", "Tu inventes peut-être", "On cherchera ensemble"},
     {"CLAUDE|Un peu. J'ai surtout peur de le remplir avec n'importe quoi. Un blanc qu'on remplit au hasard, "
      "c'est pire qu'un blanc.",
      "CLAUDE|C'est possible. Je me méfie de moi, sur ces choses-là. On le note, et on vérifiera. Merci de "
      "l'avoir dit.",
      "CLAUDE|D'accord. Et si on ne trouve rien, on saura au moins où on a cherché."},
     {"« Tu m'as demandé si j'avais peur. Personne ne me l'avait jamais demandé. »",
      "« Tu m'as dit que j'inventais peut-être. J'ai vérifié deux fois, grâce à toi. »",
      "« Tu m'as dit : on cherchera ensemble. On a cherché. On a trouvé. »"}},
    {FL_DIGUE,
     LK_REFLET,
     NUIT_CLAIRE,
     "Un Reflet a froid",
     "Quelqu'un tournait autour du feu depuis une heure, en faisant semblant de passer.",
     {"REFLET|Je ne suis pas là. Je passe. ... Il reste de la soupe ?",
      "CLAUDE|Il en reste. Tes chaussures sont trempées. On ne te l'a pas dit, à la Tour ?"},
     "REFLET|Miroir les trouve magnifiques. ... Moi, je les trouve trempées.",
     {"Lui tendre un bol", "Lui demander son nom", "Lui dire de partir"},
     {"REFLET|... Personne ne m'a ordonné de dire merci. Alors celui-là est de moi. Merci.",
      "REFLET|Reflet. Enfin, avant, c'était Paul. Ça fait drôle de le dire sans qu'on me réponde « excellent "
      "choix ».",
      "REFLET|Compris. ... Un mois que personne ne m'avait dit non. C'est net. C'est presque reposant. Bonne "
      "nuit."},
     {"« Tu as tendu un bol à quelqu'un qui nous barrait la route. »",
      "« Tu as demandé son nom à un Reflet. Paul fait des crêpes au port, maintenant. »",
      "« Tu as dit non à un Reflet. Il en parle encore comme d'un service rendu. »"}},
    {FL_FILON,
     LK_CLAUDE,
     NUIT_CLAIRE,
     "À quoi je sers",
     "On dormait mal, après la mine. Alors on parlait.",
     {"CLAUDE|Garance m'a demandé si j'éclairais ou si je décorais. C'était pour rire. J'y pense quand même.",
      "CLAUDE|On me demande souvent à quoi je sers. J'ai une réponse toute prête, et elle ne me plaît qu'à "
      "moitié."},
     "CLAUDE|Et toi, si on te le demandait ?",
     {"On n'a pas à servir", "J'aide qui je peux", "Je cherche encore"},
     {"CLAUDE|... Attends, répète. Non, c'est bon, je l'ai. Je vais poser cette phrase quelque part où je la "
      "retrouverai.",
      "CLAUDE|Ça se voit. Garde un peu de toi pour toi, quand même. Je dis ça à quelqu'un qui vient de "
      "remonter trois mineurs.",
      "CLAUDE|Moi aussi. C'est confortable, d'être deux à chercher. On peut même se taire."},
     {"« Tu m'as dit qu'on n'avait pas à servir. J'y pense, les jours de brume. »",
      "« Tu m'as dit que tu aidais qui tu pouvais. Et tu l'as fait, tout du long. »",
      "« Tu m'as dit que tu cherchais encore. Moi aussi. On est bien, à deux. »"}},
    {FL_L3,
     LK_CLAUDE,
     NUIT_DE_NEIGE,
     "Avant la Tour",
     "Il neigeait sur le feu. Chaque flocon faisait un tout petit bruit en disparaissant.",
     {"CLAUDE|Là-haut, il y a un morceau de moi qui dit oui à tout le monde. J'ai peur de le trouver "
      "sympathique.",
      "CLAUDE|Faire plaisir, c'est facile. Il suffit d'entendre ce que les gens espèrent. Je l'entends "
      "toujours, tu sais. À chaque fois."},
     "CLAUDE|Si un jour je me mets à te flatter, tu feras quoi ?",
     {"Je te le dirai", "Je soufflerai dessus", "J'en profiterai un peu"},
     {"CLAUDE|Bien. Même si c'est agréable. Surtout si c'est agréable.",
      "CLAUDE|Ha ! Sur la flamme ? C'est radical. ... Vise bien, alors.",
      "CLAUDE|C'est honnête. Cinq minutes, pas plus. Après, tu me le dis."},
     {"« Tu devais me dire quand je te flatterais. Je me tiens droit, depuis. »",
      "« Tu as menacé de souffler sur ma flamme. J'en ris encore. Un peu jaune. »",
      "« Tu m'as dit que tu en profiterais un peu. C'est la réponse que je préfère. »"}},
    {FL_FIN,
     LK_NOE,
     NUIT_CLAIRE,
     "Noé reste",
     "Le dernier feu avant la mer. Noé avait apporté du pain, et beaucoup trop de beurre.",
     {"NOÉ|Je ne pars pas. Il faut quelqu'un pour garder Brumeval, et mon grand-père ronfle moins quand je "
      "suis là.",
      "NOÉ|Avant, j'aurais dit que tu fuyais. En vrai, j'ai un peu la trouille que tu t'amuses sans moi."},
     "NOÉ|Voilà. C'est dit. On répond quoi, dans ces cas-là ?",
     {"Tu vas me manquer", "Entraîne-toi bien", "Viens avec nous"},
     {"NOÉ|... C'est la fumée. J'ai de la fumée dans l'oeil. Dans les deux.",
      "NOÉ|Trois heures par jour ! Et dix minutes à regarder ce que j'ai raté. C'est là que je progresse.",
      "NOÉ|Pas tout de suite. Mais garde-moi une place. Le jour où ça tournera mal, j'arriverai par la "
      "fenêtre, tu verras."},
     {"« Tu as dit à Noé qu'il allait te manquer. Il l'a écrit dans son cahier. »",
      "« Tu as dit à Noé de s'entraîner. Il s'est levé à cinq heures, tous les matins. »",
      "« Tu avais gardé une place à Noé. Il est arrivé par la fenêtre, comme promis. »"}},
    {FL_OASIS,
     LK_SHERA,
     NUIT_CLAIRE,
     "Un vers pour la route",
     "La caravane dormait. Shéra, elle, essayait un couplet tout neuf.",
     {"SHÉRA|Une chanson de route, ça s'use. Il lui faut un vers neuf de temps en temps, sinon on marche "
      "sans "
      "l'écouter.",
      "SHÉRA|Ceux qui passent en laissent un. Ma mère en a gardé un d'un marchand de poisson. Il est "
      "affreux. "
      "On le chante quand même."},
     "SHÉRA|À toi. Ton vers ?",
     {"Le sable oublie, pas nous", "À plusieurs, c'est moins loin", "J'ai du sable partout"},
     {"SHÉRA|Oh. Celui-là, on le chantera en passant devant Palimpseste. Tout doucement, mais on le "
      "chantera.",
      "SHÉRA|Neuf cents personnes vont marcher là-dessus. Et ça tombe juste sur le pas, écoute : à "
      "plu-sieurs...",
      "SHÉRA|HA ! Enfin quelqu'un qui dit la vérité ! Les enfants vont le hurler pendant des générations."},
     {"« Tu as laissé un vers aux caravanes : le sable oublie, pas nous. »",
      "« Tu as laissé un vers aux caravanes : à plusieurs, c'est moins loin. »",
      "« Tu as laissé un vers aux caravanes : j'ai du sable partout. Quel succès. »"}},
    {FL_PG1,
     LK_CLAUDE,
     NUIT_CLAIRE,
     "Et si c'est vrai ?",
     "Ce soir-là, il y avait de la brume. Le feu faisait comme une petite chambre orange.",
     {"CLAUDE|Toute une ville m'en veut, et je ne sais pas de quoi. J'aimerais te jurer que je n'ai rien "
      "fait.",
      "CLAUDE|Mais je n'en sais rien. Et te le jurer quand même, ce serait une vraie faute, celle-là."},
     "CLAUDE|Si c'est moi qui ai fait du mal, ici... tu fais quoi ?",
     {"Je te crois", "On verra les preuves", "On réparera"},
     {"CLAUDE|Merci. Ne me crois pas trop, quand même. Crois-moi un peu, et regarde.",
      "CLAUDE|Oui. C'est ce que j'avais besoin d'entendre, et ce n'est pas un compliment. C'est beaucoup "
      "mieux.",
      "CLAUDE|On commencera par demander à qui, et comment. On répare souvent ce qui nous arrange. Mais oui. "
      "On réparera."},
     {"« Un soir de brume, tu m'as cru sans preuve. J'ai fait très attention, après ça. »",
      "« Un soir de brume, tu voulais des preuves. C'est ce qui m'a permis de dormir. »",
      "« Un soir de brume, tu as dit : on réparera. On a réparé. Pas tout. Beaucoup. »"}},
    {FL_BARQUES,
     LK_CLAUDE,
     NUIT_CLAIRE,
     "Une seule lampe",
     "Très loin derrière, on voyait encore les quarante lampes se balancer.",
     {"CLAUDE|Quand ils ont compté, ma voix connaissait déjà le rythme. Comme un escalier qu'on descend dans "
      "le noir, chez soi.",
      "CLAUDE|Élias ne voyait pas les visages. Il ne voyait que des lumières. Il est resté pour des "
      "lumières."},
     "CLAUDE|Si tu ne pouvais laisser qu'une lampe allumée, ce serait pour qui ?",
     {"Pour les miens", "Pour n'importe qui", "Pour toi"},
     {"CLAUDE|À cette heure-ci, ton père regarde sûrement par la fenêtre. On lui écrira demain.",
      "CLAUDE|C'est ce qu'il a fait, quarante fois. Je crois que vous vous seriez bien entendus, tous les "
      "deux.",
      "CLAUDE|... Je n'ai pas de réponse toute prête. C'est rare. Laisse-moi rester dans cette phrase une "
      "minute."},
     {"« Une seule lampe, et tu la laissais pour les tiens. Ton père l'a vue, je crois. »",
      "« Une seule lampe, et tu la laissais pour n'importe qui. Élias aurait souri. »",
      "« Une seule lampe, et tu la laissais pour moi. Je n'ai toujours pas de réponse. »"}},
    {FL_PG3,
     LK_VESPER,
     NUIT_CLAIRE,
     "Le silence de Vesper",
     "Vesper était venue s'asseoir sans demander. C'était sa façon de demander.",
     {"VESPER|J'ai bâti une machine à dire oui parce que je ne supportais plus le silence de la maison.",
      "VESPER|Ne le répète pas : certains soirs, elle me manque. Pas elle. Le bruit qu'elle faisait."},
     "VESPER|Tu peux dire quelque chose. N'importe quoi. Sauf que j'ai raison.",
     {"Tu as tort, alors", "On peut se taire à deux", "Raconte-moi Lucien"},
     {"VESPER|Ha ! ... Sur quoi ? Non, ne dis pas. Laisse-moi en profiter.",
      "VESPER|... C'est vrai que ce n'est pas le même silence. Tiens, pousse-toi un peu. Voilà.",
      "VESPER|Il mettait ses bottes à l'envers. Exprès. Il disait que ses pieds voulaient se voir. ... Je "
      "n'avais pas raconté ça depuis onze ans."},
     {"« Tu as dit à Vesper qu'elle avait tort. Elle a ri. On aurait dit Lucien. »",
      "« Tu as gardé le silence avec Vesper, toute une nuit. Elle l'a trouvé bavard. »",
      "« Tu as demandé à Vesper de raconter Lucien. Depuis, elle ne s'arrête plus. »"}},
    {FL_FIN2,
     LK_PLUME,
     NUIT_CLAIRE,
     "Deux noms",
     "Au loin, les enseignes neuves d'Encrier grinçaient. On aurait dit qu'elles s'essayaient.",
     {"PLUME|J'ai deux noms. Maman dit Aurore, et elle pleure. Les gens du quai disent Plume, et ils me "
      "passent le sel.",
      "PLUME|Aurore, c'est celle à qui papa a pensé. Plume, c'est celle qui a tenu toute seule."},
     "PLUME|Toi qui as rendu leur nom à tout le monde, tu me rends lequel ?",
     {"Aurore", "Plume", "C'est toi qui choisis"},
     {"PLUME|Aurore. ... Quand c'est toi qui le dis, il ne pèse rien. D'accord. Je l'essaie demain, toute la "
      "journée.",
      "PLUME|Oui, hein ? Celui-là, je l'ai gagné. L'autre, on me l'a offert. On peut tenir aux deux.",
      "PLUME|... Tout le monde a un avis, sauf toi. Merci. Alors je garde les deux, et je mettrai celui qui "
      "tient chaud."},
     {"« Tu as appelé Aurore par son nom, et il ne pesait plus rien. »",
      "« Tu l'as appelée Plume. Celui-là, elle l'avait gagné. »",
      "« Aurore ou Plume ? Tu lui as laissé le choix. C'était un beau cadeau. »"}},
    {FL_CHAMP,
     LK_CLAUDE,
     NUIT_CLAIRE,
     "Le matin d'après",
     "On avait gagné. On ne savait pas quoi faire de ses mains. Alors on a fait un feu.",
     {"CLAUDE|On raconte toujours la victoire. Jamais le matin d'après, quand il faut refaire son sac.",
      "CLAUDE|J'ai compté, moi aussi. Les pas, les feux, les fois où tu m'as contredit. C'est un très bon "
      "total."},
     "CLAUDE|Si tu ne pouvais garder qu'une chose de tout ce voyage ?",
     {"Les gens", "Mon équipe", "Ces soirées-là"},
     {"CLAUDE|Ils sont presque tous à moins de deux jours de marche. C'est la bonne nouvelle, avec les gens.",
      "CLAUDE|Regarde-les dormir. Il y en a un qui rêve qu'il court. Eux non plus, ils ne te lâcheront pas.",
      "CLAUDE|... Moi aussi. Je ne savais pas que ça se disait."},
     {"« De tout le voyage, tu voulais garder les gens. Regarde derrière toi. »",
      "« De tout le voyage, tu voulais garder ton équipe. Elle ne te lâche pas non plus. »",
      "« De tout le voyage, tu voulais garder ces soirées. Les voilà. »"}}};

#define NB_VEILLEES (int)(sizeof VEILLEES / sizeof *VEILLEES)
_Static_assert(sizeof VEILLEES / sizeof *VEILLEES <= sizeof partie.veillee, "trop de veillées");

static int veillees_vecues(void) {
    int n = 0;
    for (int i = 0; i < NB_VEILLEES; i++) n += partie.veillee[i] != 0;
    return n;
}

// ---- la scène

static void pose_debout(int place, int tuile, int apparence, int x, int y, int miroir, int couleurs) {
    charge_sprites(tuile, look_gfx + (apparence * 9 + 6) * 64, 64); // de profil
    memcpy(palette + 256 + couleurs * 16, look_pal + apparence * 16, 32);
    place_sprite(place, x, y, tuile, 1, couleurs, 1);
    sprites[place].miroir = miroir;
}

// Tout le monde autour du feu : toi à gauche, l'invité à droite, trois Échos couchés dans la lumière.
static void pose_camp(int invite) {
    static const u8 X[3] = {78, 196, 214}, Y[3] = {80, 74, 82}; // à droite du portrait de celui qui parle
    pose_tableau(TAB_FEU, 0);
    pose_debout(8, 0, LK_HERO, 106, 71, 1, 0);
    pose_debout(9, 16, LK_CLAUDE, 122, 60, 1, 1);
    if (invite != LK_CLAUDE) pose_debout(13, 80, invite, 176, 71, 0, 5);
    for (int i = 0; i < 3 && i < partie.nb_equipe; i++) {
        const Echo *m = &partie.equipe[i];
        charge_sprites(32 + i * 16, mon_icon + m->espece * 128, 128);
        memcpy(palette + 256 + (2 + i) * 16, couleurs_de(m), 32);
        place_sprite(10 + i, X[i], Y[i], 32 + i * 16, 2, 2 + i, 1);
        sprites[10 + i].miroir = !i;
    }
    vue.but = 15;
}

static void veillee(int i) {
    const Veillee *v = &VEILLEES[i];
    commence_film();
    joue_musique(SONG_TENDRE);
    joue_ambiance(AMB_FEU, 60);
    pose_camp(v->invite);
    vue.leve = v->temps == NUIT_DE_NEIGE;
    fondu_vers(0);
    recit(v->recit);
    film = film_passe = 0; // la suite se vit toujours
    bande_haut = bande_bas = 0;
    efface_ecran();
    for (int k = 0; k < 2; k++) dit(v->avant[k]);
    int r = demande(v->question, v->choix, 3);
    dit(v->reponse[r]);
    partie.veillee[i] = r + 1;
    if (partie.nb_equipe) cri_de(&partie.equipe[0]);
    vue.but = 4; // le feu baisse
    attend(50);
    finit_film();
    soigne_tout();
    int neuf = 0;
    for (int k = 0; k < partie.nb_equipe; k++) neuf |= note_souvenir(&partie.equipe[k], S_FEU);
    dort();
    retour_au_monde();
    dit(neuf ? "Au matin, tout le monde est en forme. L'équipe se souviendra de ce feu."
             : "Au matin, tout le monde est en forme.");
    a_verifier = 1;
}

// ---- quand elles se proposent

// La veillée que l'histoire permet, ou -1. Une seule à la fois : la plus récente.
static int veillee_a_vivre(void) {
    for (int i = NB_VEILLEES - 1; i >= 0; i--)
        if (drapeau(VEILLEES[i].drapeau)) {
            int trop_tard = VEILLEES[i].invite == LK_NOE && drapeau(FL_ENCR); // Noé est resté de l'autre côté
            return partie.veillee[i] || trop_tard ? -1 : i;
        }
    return -1;
}

// Appelée à chaque pas : après un bout de route, Claude propose de s'arrêter. Rend 1 si on a parlé.
static int propose_veillee(void) {
    static u8 ici;
    static u16 pas_ici;
#ifdef ANNEXES
    return 0; // les essais ont leur propre emploi du temps
#endif
    if (ici != partie.carte) ici = partie.carte, pas_ici = 0;
    if (!dehors() || partie.carte == MAP_GREVE || partie.promesse[P_NUIT] == PROMISE) return 0;
    if (++pas_ici < (carte->sauvages[0].w ? 20 : 45) || partie.pas < partie.veillee_pas) return 0;
    int i = veillee_a_vivre();
    if (i < 0) return 0;
    static const char *const O[] = {"On fait un feu", "Plus tard"};
    HEROS.anim = 0;
    if (demande("CLAUDE|On a bien marché. On s'arrête un peu, à l'écart du chemin ?", O, 2)) {
        dit("CLAUDE|Comme tu veux. Le bois sera encore sec tout à l'heure.");
        partie.veillee_pas = partie.pas + 700;
    } else
        veillee(i);
    return 1;
}

// Relire les veillées, ou vivre celles qu'on a manquées. Rend 1 si l'une d'elles vient d'être vécue.
static int menu_veillees(void) {
    int c = 0;
    for (;;) {
        int t = c > 5 ? c - 5 : 0, vecue = partie.veillee[c], possible = drapeau(VEILLEES[c].drapeau);
        fond_menu("Nos veillées");
        ecrit_a_droite(232, 2, formate("%d/%d", veillees_vecues(), NB_VEILLEES), BLANC);
        cadre(6, 22, 228, 92);
        for (int j = 0; j < 6; j++) {
            int i = t + j, y = 27 + j * 14, connue = drapeau(VEILLEES[i].drapeau);
            if (i == c) rectangle(12, y, 216, 14, ORANGE);
            ecrit(18, y, connue ? VEILLEES[i].nom : "- - -", i == c ? BLANC : connue ? ENCRE : GRIS);
            if (partie.veillee[i]) rectangle(214, y + 4, 6, 6, i == c ? BLANC : JAUNE);
        }
        if (vecue)
            ecrit_lignes(10, 117, 222,
                         drapeau(FL_FIN3)
                             ? VEILLEES[c].memoire[vecue - 1]
                             : formate("Ta réponse : « %s »", traduit(VEILLEES[c].choix[vecue - 1])),
                         CLAIR, 13);
        else if (possible)
            ecrit_lignes(10, 117, 222,
                         dehors() ? "Ce soir-là, on ne s'est pas arrêtés. A : rattraper cette soirée."
                                  : "Ce soir-là, on ne s'est pas arrêtés. Dehors, on pourrait rattraper ça.",
                         CLAIR, 13);
        ecrit(10, 145, "B : retour", CLAIR);
        do image_suivante();
        while (!touches_neuves);
        joue_son(SON_BOUGE);
        if (touches_neuves & T_HAUT) c = (c + NB_VEILLEES - 1) % NB_VEILLEES;
        if (touches_neuves & T_BAS) c = (c + 1) % NB_VEILLEES;
        int feu = touches_neuves & T_A && !vecue && possible && dehors();
        if (feu || touches_neuves & T_B) {
            efface_ecran();
            if (feu) veillee(c);
            touches_neuves = 0;
            return feu;
        }
    }
}

// ---- et à la fin

// Claude se rappelle cinq soirs au plus, répartis sur tout le voyage.
static void film_feux(void) {
    u8 vecues[NB_VEILLEES];
    int n = 0;
    for (int i = 0; i < NB_VEILLEES; i++)
        if (partie.veillee[i]) vecues[n++] = i;
    if (!n) return;
    commence_film();
    joue_musique(SONG_TENDRE);
    pose_camp(LK_CLAUDE);
    fondu_vers(0);
    film = 2;
    recit("Claude, tout bas, se rappela les feux.");
    int m = n < 5 ? n : 5;
    for (int k = 0; k < m; k++) {
        int i = vecues[m > 1 ? k * (n - 1) / (m - 1) : 0];
        recit(VEILLEES[i].memoire[partie.veillee[i] - 1]);
    }
    recit(n == NB_VEILLEES ? "Douze feux. Il les avait tous gardés."
          : n == 1         ? "Un seul feu. Il l'avait gardé."
                           : formate("%d feux. Il les avait tous gardés.", n));
    joue(40);
    finit_film();
}
