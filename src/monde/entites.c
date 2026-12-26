// Ce qui bouge sur la carte : le héros, la lanterne de Claude, les personnages.

typedef struct {
    s16 px, py;
    u8 x, y, dir, anim, actif, apparence, id;
    s16 echo;
} Entite;

static Entite entites[18];
static u8 nb_entites;
static const Carte *carte;
static const s8 DX[4] = {0, 0, -1, 1}, DY[4] = {1, -1, 0, 0};
static s16 camera_x, camera_y;
static u8 personnage_actif;
static u8 en_marche, monde_a_recharger;
#ifdef __3DS__
static s32 libre_x, libre_y; // position du héros en 256es de pixel, quand il marche au stick
#endif
#define HEROS entites[0]
#define LANTERNE entites[1]

// Bits d'une case : 1 mur, 2 herbes, 4 porte, 8 eau où lancer la ligne.
static int type_de_case(int x, int y) {
    if (x < 0 || y < 0 || x >= carte->w || y >= carte->h) return 1;
    return carte->carte[y * carte->w + x] >> 12;
}
