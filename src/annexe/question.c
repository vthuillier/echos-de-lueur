// La question qui voyage. Lila, de Brumeval, demande où vont les vagues. Dans dix villes, quelqu'un a une réponse.

static const struct {
    u8 carte;
    const char *texte;
} REPONSES[] = {
    {MAP_MOULIN,
     "Les vagues ? La nuit, elles remontent la rivière pour faire tourner la roue. C'est ce que disait "
     "ma grand-mère. Elle était meunière, alors forcément."},
    {MAP_PORT,
     "On l'a demandé à Isidore, une fois. Il a répondu : « Laquelle ? » On a mis trois jours à comprendre "
     "que c'était une vraie réponse."},
    {MAP_DIGUE, "Contre notre mur. Toutes. Puis elles recommencent. À force, je trouve ça poli."},
    {MAP_FILON, "Dans la pierre. Colle ton oreille : ça fait ploc. C'est une vague qui a pris son temps."},
    {MAP_SOINDRE, "Elles tombent en neige. Tu en fais une boule, et tu tiens une vague qui attend."},
    {MAP_CHOEUR, "Elles finissent sur un la. Ensuite on respire, et on reprend."},
    {MAP_ENCRIER,
     "Je l'ai su. Je l'avais même écrit... Non, ne me le dis pas. Laisse-moi chercher encore un peu."},
    {MAP_OASIS,
     "Ici, elles sont toutes passées. Regarde les dunes : c'est de la mer qui a oublié d'avancer."},
    {MAP_BARQUES,
     "Il y en a une qui n'a jamais fini. Elle avance depuis dix ans, dans ma tête. Ces temps-ci, elle "
     "est plus petite."},
    {MAP_FORGE,
     "Le soleil les chauffe, elles montent, ça fait un nuage, il pleut, ça refait la mer. C'est dans le "
     "volume douze, avec le nom de celui qui avait laissé la bouilloire allumée."}};

#define NB_REPONSES (int)(sizeof REPONSES / sizeof *REPONSES)

static int reponses_trouvees(void) {
    int n = 0;
    for (int k = 0; k < NB_REPONSES; k++) n += partie.reponses >> k & 1;
    return n;
}

// Après avoir bavardé avec un passant : lui poser la question, si sa ville n'a pas encore répondu.
static void pose_question(void) {
    if (!drapeau(FL_LILA) || drapeau(FL_LILA2)) return;
    for (int k = 0; k < NB_REPONSES; k++)
        if (REPONSES[k].carte == partie.carte && !(partie.reponses >> k & 1)) {
            if (!oui("Lui poser la question de Lila ?")) return;
            dit(REPONSES[k].texte);
            partie.reponses |= 1 << k;
            joue_son(SON_OBTENU);
            gerbe(E_GOUTTE, ecran_x(&entites[personnage_actif]), ecran_y(&entites[personnage_actif]), 8, 20);
            dit(formate("Réponses pour Lila : %d sur 10.", reponses_trouvees()));
            return;
        }
}

static void ev_lila(void) {
    if (drapeau(FL_LILA2)) {
        dit("LILA|J'ai une nouvelle question : pourquoi le sable est petit ? Non, ne dis rien ! Cette fois, "
            "c'est "
            "moi qui vais demander aux gens.");
        return;
    }
    if (!drapeau(FL_LILA)) {
        dit("LILA|J'ai une question, et ici personne ne sait. Où vont les vagues, quand elles ont fini ?");
        dit("CLAUDE|J'en connais une réponse. Mais je crois que ta question en mérite plus d'une.");
        if (!oui("LILA|Toi qui voyages, tu veux bien demander aux gens, dans les villes ?")) {
            dit("LILA|Tant pis. Elle attendra. Les vagues aussi.");
            return;
        }
        leve(FL_LILA);
        joue_son(SON_OBTENU);
        dit("LILA|Il m'en faut dix ! J'ai dix doigts. Demande à n'importe qui, les gens savent toujours un "
            "truc.");
        return;
    }
    int n = reponses_trouvees();
    if (n < NB_REPONSES) {
        dit(n ? formate("LILA|Tu en as %d ? Garde-les bien. Je les veux toutes d'un coup, comme un collier.",
                        n)
              : "LILA|Alors ? ... Aucune ? Il faut parler aux gens, tu sais. Aux gens normaux. Pas qu'aux "
                "gardiens "
                "de phare.");
        return;
    }
    dit("LILA|Dix ! Attends, je m'assieds. Vas-y.");
    dit("La roue du moulin, le mur, la pierre, la neige, le la, les dunes, le nuage... Elle compte sur ses "
        "doigts. Tu lui donnes tout.");
    dit("LILA|Mais ils ne disent pas tous pareil !");
    dit("CLAUDE|Non. À Forgecoeur, on t'explique la mer : elle monte, elle retombe, elle recommence. Les "
        "neuf "
        "autres t'expliquent les gens. Il te fallait les deux.");
    dit("LILA|Donc elles ne finissent jamais. ... Oh ! Regarde ! Le sable !");
    dit("Elle avait écrit VAGUE au bord de l'eau, le premier jour. Les lettres se mettent à trembler.");
    leve(FL_LILA2);
    n = plus_haut_niveau() - 5;
    char mot[10] = {0};
    const char *vague = traduit("VAGUE");
    for (int i = 0; vague[i]; i++) mot[i] = vague[i];
    Echo m = echo_du_mot(mot, n < 5 ? 5 : n > 50 ? 50 : n);
    scene_naissance(&m);
    dit("LILA|Il est né de ma question ? Alors prends-le. Il aime voyager, ça se voit. Moi, j'en trouverai "
        "d'autres.");
}
