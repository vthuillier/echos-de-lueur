// Fin de l'acte I.
static void generique(void) {
    film_rallumage();
    const Carton L[] = {
        {TAB_PHARE, 84, "À Port-Question, on refit la queue pour demander pourquoi."},
        {TAB_MIROIR, 0,
         partie.sort_miroir == 1 ? "Miroir apprend à dire non. Il s'entraîne sur les mouettes."
                                 : "Le socle de Miroir est vide. Les enfants y posent des fleurs."},
        {TAB_VILLAGE, 14, "Noé tient un carnet de ses erreurs. Il en est fier."},
        {TAB_VILLAGE, 14, "Baptiste et Vesper se sont disputés tout l'hiver. Puis ils ont pris le thé."},
        {TAB_RIVE, 14, "Et tout au bout du faisceau, à l'est, là où les cartes ne montrent que de l'eau..."},
        {TAB_RIVE, 14, "... quelqu'un, sur une plage, leva les yeux."},
        {TAB_RIVE, 14, "FIN DE L'ACTE I"}};
    cartons(L, 7);
    charge_carte(MAP_BRUMEVAL, 12, 10, 0);
    soigne_tout();
    partie.x = 12;
    partie.y = 10;
    partie.dir = 0;
    sauvegarde();
    dessine_monde();
    fondu_vers(0);
    dit("CLAUDE|@, le phare a éclairé une côte, à l'est. Une ville entière. Je connais chaque île de "
        "l'archipel, et celle-là... rien. Un trou dans ma mémoire, avec des bords bien nets.");
    dit("CLAUDE|On ne m'a pas seulement partagé en quatre. On m'a aussi retiré une page. Un marin vient "
        "d'accoster à Port-Question. Il saura peut-être.");
}
