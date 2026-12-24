// Les bruitages, les cris des Échos, les voix des personnages et les bruits de pas.
//
// Un bruitage est une suite de notes : images d'attente, instrument, note, durée, volume (0 à 127), glissement.
// La liste finit par un volume nul. Une note vaut 12 par octave, 48 pour le do du milieu.

#define FRAPPE(attente, nom, volume) {attente, PERCUSSION, BAT_##nom, 1, volume, 0}
#define FIN_DU_SON {0, 0, 0, 0, 0, 0}

// ---- les menus et le monde
static const Bruit SON_OK[] = {{0, INS_CELESTA, 72, 6, 62, 0}, {3, INS_CELESTA, 79, 9, 66, 0}, FIN_DU_SON},
                   SON_BOUGE[] = {FRAPPE(0, TIC, 40), {0, INS_MARIMBA, 72, 3, 34, 0}, FIN_DU_SON},
                   SON_NON[] = {{0, INS_MARIMBA, 43, 6, 88, 0}, {5, INS_MARIMBA, 38, 9, 88, 0}, FIN_DU_SON},
                   SON_PORTE[] = {FRAPPE(0, PORTE, 92), FIN_DU_SON},
                   SON_PIECE[] = {FRAPPE(0, PIECE, 70), FIN_DU_SON},
                   SON_PAGE[] = {FRAPPE(0, PAGE, 80), FIN_DU_SON},
                   SON_PLOUF[] = {FRAPPE(0, PLOUF, 90), FIN_DU_SON},
                   SON_REPERE[] = {FRAPPE(0, TAMBOURIN, 80),
                                   {0, INS_CUIVRES, 60, 4, 84, 0},
                                   {5, INS_CUIVRES, 60, 3, 78, 0},
                                   {5, INS_CUIVRES, 67, 12, 92, 0},
                                   FIN_DU_SON};

// ---- les petits airs : la musique leur laisse la place
static const Bruit SON_OBTENU[] = {{0, INS_CUIVRES, 60, 6, 76, 0},  {0, INS_CELESTA, 72, 8, 70, 0},
                                   {6, INS_CUIVRES, 64, 6, 76, 0},  {0, INS_CELESTA, 76, 8, 70, 0},
                                   {6, INS_CUIVRES, 67, 6, 78, 0},  {0, INS_CELESTA, 79, 8, 70, 0},
                                   {6, INS_CUIVRES, 72, 26, 84, 0}, {0, INS_CORDES, 64, 28, 60, 0},
                                   {0, INS_CORDES, 55, 28, 60, 0},  {0, INS_CELESTA, 84, 30, 76, 0},
                                   FRAPPE(0, CYMBALE, 44),          FIN_DU_SON},
                   SON_NIVEAU[] = {{0, INS_CUIVRES, 55, 5, 80, 0},  {5, INS_CUIVRES, 60, 5, 80, 0},
                                   {5, INS_CUIVRES, 64, 5, 82, 0},  {5, INS_CUIVRES, 67, 8, 86, 0},
                                   {0, INS_HARPE, 72, 20, 70, 0},   {8, INS_CUIVRES, 65, 5, 78, 0},
                                   {5, INS_CUIVRES, 67, 24, 90, 0}, {0, INS_COR, 60, 24, 72, 0},
                                   {0, INS_COR, 52, 24, 72, 0},     {0, INS_CELESTA, 84, 26, 70, 0},
                                   FRAPPE(0, CYMBALE, 40),          FIN_DU_SON},
                   SON_ACCORD[] = {{0, INS_CLOCHE, 72, 40, 56, 0},  {6, INS_HARPE, 55, 40, 56, 0},
                                   {4, INS_HARPE, 60, 40, 56, 0},   {4, INS_HARPE, 64, 40, 56, 0},
                                   {4, INS_HARPE, 69, 40, 56, 0},   {4, INS_HARPE, 72, 40, 56, 0},
                                   {4, INS_HARPE, 76, 40, 56, 0},   {6, INS_CHOEUR, 64, 36, 56, 0},
                                   {0, INS_CHOEUR, 60, 36, 56, 0},  {0, INS_CHOEUR, 55, 36, 56, 0},
                                   {0, INS_CELESTA, 84, 40, 56, 0}, FIN_DU_SON};

// ---- les combats
static const Bruit SON_COUP[] = {FRAPPE(0, COUP, 120), FIN_DU_SON},
                   SON_FRACAS[] = {FRAPPE(0, FRACAS, 124), FRAPPE(0, COUP, 100), FIN_DU_SON},
                   SON_CHOC[] = {FRAPPE(0, TAIKO, 96), FIN_DU_SON},
                   SON_RATE[] = {FRAPPE(0, HERBE, 96), FRAPPE(5, HERBE, 50), FIN_DU_SON},
                   SON_TONNERRE[] = {FRAPPE(0, TONNERRE, 118), FIN_DU_SON},
                   SON_FEU[] = {FRAPPE(0, FEU, 100), FIN_DU_SON},
                   SON_MONTE[] = {{0, INS_CELESTA, 60, 6, 74, 0},
                                  {4, INS_CELESTA, 64, 6, 76, 0},
                                  {4, INS_CELESTA, 67, 6, 78, 0},
                                  {4, INS_CELESTA, 72, 14, 84, 0},
                                  FIN_DU_SON},
                   SON_BAISSE[] = {{0, INS_CLARINETTE, 55, 6, 80, -14},
                                   {6, INS_CLARINETTE, 51, 6, 78, -14},
                                   {6, INS_CLARINETTE, 46, 14, 78, -16},
                                   FIN_DU_SON},
                   SON_SOIN[] = {{0, INS_HARPE, 64, 24, 54, 0},
                                 {4, INS_HARPE, 67, 24, 55, 0},
                                 {4, INS_HARPE, 72, 24, 57, 0},
                                 {4, INS_HARPE, 76, 24, 58, 0},
                                 {0, INS_CELESTA, 84, 24, 48, 0},
                                 {5, INS_CELESTA, 88, 24, 42, 0},
                                 FIN_DU_SON};

// Le départ d'une attaque, dans l'ordre de HUMEURS.
static const Bruit SONS_HUMEUR[7][7] = {
    {{0, INS_CLAVECIN, 55, 6, 84, 0},
     {4, INS_CLAVECIN, 62, 6, 84, 0},
     {4, INS_CLAVECIN, 69, 6, 86, 0},
     {4, INS_CLAVECIN, 76, 14, 90, 0},
     FIN_DU_SON},
    {{0, INS_DENT, 67, 10, 84, -90},
     FRAPPE(5, CLAIRE, 80),
     {3, INS_DENT, 50, 10, 84, 110},
     FRAPPE(6, TOM, 90),
     {2, INS_DENT, 73, 8, 80, -120},
     FIN_DU_SON},
    {{0, INS_VERRE, 60, 30, 80, 12},
     {5, INS_BOITE, 67, 10, 70, 0},
     {5, INS_BOITE, 71, 10, 70, 0},
     {5, INS_BOITE, 74, 10, 70, 0},
     {5, INS_BOITE, 78, 14, 70, 0},
     FIN_DU_SON},
    {{0, INS_MURMURE, 55, 26, 104, -8},
     {0, INS_MURMURE, 54, 26, 90, -8},
     FRAPPE(16, TIMBALE, 80),
     FIN_DU_SON},
    {{0, INS_HARPE, 60, 20, 80, 0},
     {5, INS_HARPE, 64, 20, 80, 0},
     {5, INS_HARPE, 67, 20, 82, 0},
     {5, INS_CELESTA, 72, 20, 80, 0},
     FIN_DU_SON},
    {{0, INS_VOYELLE, 60, 4, 96, 20},
     {4, INS_VOYELLE, 65, 4, 96, -20},
     {4, INS_VOYELLE, 62, 4, 96, 30},
     {4, INS_VOYELLE, 67, 4, 96, -20},
     {4, INS_VOYELLE, 69, 8, 100, 0},
     FIN_DU_SON},
    {FRAPPE(0, HERBE, 110), FRAPPE(6, HERBE, 90), FIN_DU_SON},
};

// ---- les cris

// Le plus jeune de la lignée : un Écho garde l'air de son enfance quand il grandit.
static int ancetre(int sp) {
    while (sp && ESPECES[sp - 1].evolue_a) sp--;
    return sp;
}

// Cri d'un Écho : deux à quatre syllabes tirées de sa lignée, plus graves s'il a beaucoup de PV.
static void cri(int sp, int pv) {
    static const u8 TIMBRES[8] = {INS_CARRE,   INS_VOYELLE, INS_RONRON,   INS_DENT,
                                  INS_VOYELLE, INS_CARRE,   INS_HAUTBOIS, INS_RONRON};
    static const s8 GLISSES[8] = {30, -26, 0, 52, -44, 14, -70, 80};
    u32 h = (u32)((sp < NB_ESPECES ? ancetre(sp) : sp) + 1) * 2654435761u;
    int base = 80 - pv / 3, n = 2 + (h >> 28) % 3, grand = pv > 75;
    if (base < 40) base = 40;
    Bruit b[10];
    int k = 0, avant = 0;
    for (int i = 0; i < n; i++) {
        u32 r = h >> (i * 6 + 3);
        int note = base + (int)(r % 9) - 4, duree = 4 + (r >> 4 & 3) * 2 + (i == n - 1) * 5,
            g = GLISSES[r >> 5 & 7];
        b[k++] = (Bruit){avant, TIMBRES[h >> 8 & 7], note, duree, 108, g};
        if (grand) b[k++] = (Bruit){0, INS_RONRON, note - 12, duree, 84, g};
        avant = duree + (r >> 2 & 1) * 2;
    }
    for (int i = 0, t = 0; i < k; i++) range_bruit(&b[i], t += b[i].retard);
}

// ---- les voix : quelques lettres sur trois font un petit son, à la hauteur de celui qui parle

// Hauteur de voix, dans l'ordre de NOMS_PORTRAITS.
static const u8 VOIX_PORTRAITS[] = {72, 55, 66, 45, 57, 46, 58, 60, 56, 64, 50, 59, 47,
                                    52, 44, 58, 63, 45, 57, 43, 54, 60, 46, 42, 49};

static void babille(int hauteur, char lettre) {
    if (!hauteur) return;
    int ecart = (u8)lettre * 7 % 6 - 2;
    if (hauteur >= 70) // Claude ne parle pas, il tinte
        joue_bruit(INS_BOITE, hauteur + ecart, 3, 30, 0);
    else
        joue_bruit(INS_VOYELLE, hauteur + ecart, 3, 50, (lettre & 1) * 16 - 8);
}

// ---- les pas
static void bruit_de_pas(int herbe, int ambiance, int court) {
    int f = herbe                   ? BAT_HERBE
            : ambiance == MOOD_SNOW ? BAT_NEIGE
            : ambiance == MOOD_SAND ? BAT_SABLE
                                    : BAT_PAS;
    joue_bruit(PERCUSSION, f, 1, (herbe ? 54 : f == BAT_PAS ? 26 : 38) + court * 12, 0);
}

#if defined TEST && !defined PETITE_CONSOLE
// Pour tools/ecoute.mjs : un bruitage tout de suite. À partir de 100, les cris ; à partir de 1000, les ambiances.
EXPORTE(ecoute_bruit) void ecoute_bruit(int n) {
    const Bruit *const B[] = {SON_OK,         SON_BOUGE,      SON_NON,        SON_PORTE,      SON_PIECE,
                              SON_PAGE,       SON_PLOUF,      SON_REPERE,     SON_OBTENU,     SON_NIVEAU,
                              SON_ACCORD,     SON_COUP,       SON_FRACAS,     SON_CHOC,       SON_RATE,
                              SON_TONNERRE,   SON_FEU,        SON_MONTE,      SON_BAISSE,     SON_SOIN,
                              SONS_HUMEUR[0], SONS_HUMEUR[1], SONS_HUMEUR[2], SONS_HUMEUR[3], SONS_HUMEUR[4],
                              SONS_HUMEUR[5], SONS_HUMEUR[6]};
    if (n >= 1000)
        joue_ambiance(n - 1000, 60);
    else if (n >= 100)
        cri(n - 100, ESPECES[n - 100].base[0]);
    else if (n < (int)(sizeof B / sizeof *B))
        joue_son(B[n]);
}
#endif
