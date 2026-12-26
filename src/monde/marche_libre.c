// Au stick, le héros va dans toutes les directions, plus ou moins vite. Les cases ne servent plus qu'aux obstacles et
// aux évènements : portes, herbes, dresseurs. La croix, elle, avance toujours case par case.

#ifdef __3DS__
#define SEUIL_STICK 20 // en dessous, le stick est au repos (il va jusqu'à 100)

static u32 chemin; // distance parcourue, en 256es de pixel

static int stick_pousse(void) { return stick_x * stick_x + stick_y * stick_y > SEUIL_STICK * SEUIL_STICK; }

static int bouche(int x, int y) { return type_de_case(x, y) & 1 || entite_en(x, y); }

// Le corps du héros, posé en (x, y), touche-t-il un obstacle qu'il ne touchait pas déjà en (libre_x, libre_y) ?
static int heurte(s32 x, s32 y) {
    int g = ((x >> 8) + 2) >> 4, d = ((x >> 8) + 13) >> 4, h = ((y >> 8) + 3) >> 4, b = ((y >> 8) + 13) >> 4;
    int g0 = ((libre_x >> 8) + 2) >> 4, d0 = ((libre_x >> 8) + 13) >> 4, h0 = ((libre_y >> 8) + 3) >> 4,
        b0 = ((libre_y >> 8) + 13) >> 4;
    for (int j = h; j <= b; j++)
        for (int i = g; i <= d; i++)
            if ((i < g0 || i > d0 || j < h0 || j > b0) && bouche(i, j)) return 1;
    return 0;
}

// Avance d'autant que possible. Rend 1 si quelque chose arrête le héros.
static int pousse(s32 vx, s32 vy) {
    for (int k = 0; k < 4; k++, vx /= 2, vy /= 2)
        if (!heurte(libre_x + vx, libre_y + vy)) {
            libre_x += vx;
            libre_y += vy;
            return k > 0;
        }
    return 1;
}

// Glisse le héros au milieu de sa case : les scènes et la marche à la croix partent toujours de là.
static void recentre(void) {
    int cx = HEROS.x * 16, cy = HEROS.y * 16;
    scene.cap_x = scene.cap_y = 0;
    while (HEROS.px != cx || HEROS.py != cy) {
        int dx = cx - HEROS.px, dy = cy - HEROS.py;
        HEROS.px += dx > 2 ? 2 : dx < -2 ? -2 : dx;
        HEROS.py += dy > 2 ? 2 : dy < -2 ? -2 : dy;
        HEROS.anim += 2;
        if (!HEROS.anim) HEROS.anim = 32;
        avance_lanterne();
        image_monde();
    }
}

// Une image de marche au stick. Rend 1 si le héros vient de changer de case.
static int marche_au_stick(void) {
    if (libre_x >> 8 != HEROS.px || libre_y >> 8 != HEROS.py) libre_x = HEROS.px * 256, libre_y = HEROS.py * 256;
    int sx = stick_x, sy = stick_y, ax = sx < 0 ? -sx : sx, ay = sy < 0 ? -sy : sy;
    float penche = __builtin_sqrtf(sx * sx + sy * sy);
    // du petit pas à la course, selon l'inclinaison ; B fait courir tout de suite
    float vite = touches & T_B || penche >= 92 ? 512 : 100 + (penche - SEUIL_STICK) * 3.6f;
    s32 vx = sx / penche * vite, vy = sy / penche * vite, x0 = libre_x, y0 = libre_y;

    // on garde sa direction tant que l'autre axe ne l'emporte pas nettement
    int debout = HEROS.dir < 2 ? ay * 5 >= ax * 4 : ay * 4 > ax * 5;
    HEROS.dir = debout ? sy < 0 : 2 + (sx > 0);
    scene.cap_x = sx;
    scene.cap_y = sy;

    // Devant une porte ou un passage étroit, on se glisse dans l'ouverture au lieu de buter sur le bord.
    int devant = !bouche(HEROS.x + DX[HEROS.dir], HEROS.y + DY[HEROS.dir]);
    if (debout) {
        s32 ecart = HEROS.x * 4096 - libre_x, aide = vite * .7f;
        if (pousse(0, vy) && devant && ax * 2 < ay)
            vx = ecart > aide ? aide : ecart < -aide ? -aide : ecart;
        pousse(vx, 0);
    } else {
        s32 ecart = HEROS.y * 4096 - libre_y, aide = vite * .7f;
        if (pousse(vx, 0) && devant && ay * 2 < ax)
            vy = ecart > aide ? aide : ecart < -aide ? -aide : ecart;
        pousse(0, vy);
    }

    float mx = libre_x - x0, my = libre_y - y0;
    u32 avant = chemin >> 12;
    chemin += __builtin_sqrtf(mx * mx + my * my);
    HEROS.px = libre_x >> 8;
    HEROS.py = libre_y >> 8;
    HEROS.anim = mx * mx + my * my < 400 ? 0 : (chemin >> 8 & 31) + 32; // zéro voudrait dire : à l'arrêt
    int x = (HEROS.px + 8) >> 4, y = (HEROS.py + 8) >> 4, change = x != HEROS.x || y != HEROS.y;
    if (change && type_de_case(x, y) & 4) HEROS.dir = y != HEROS.y ? y < HEROS.y : 2 + (x > HEROS.x);
    HEROS.x = x;
    HEROS.y = y;
    if (chemin >> 12 != avant) {
        bruit_de_pas(type_de_case(x, y) & 2, carte->ambiance, vite > 400);
        traces_de_pas(&HEROS, vite > 400 ? 2 : 1);
    }
    avance_lanterne();
    image_monde();
    return change;
}

// Depuis la case (x, y), tourné vers d : quelqu'un, un panneau, ou quelqu'un derrière un comptoir ?
static int reagit(int x, int y, int d) {
    x += DX[d], y += DY[d];
    if (entite_en(x, y) || (type_de_case(x, y) & 1 && entite_en(x + DX[d], y + DY[d]))) return 1;
    for (int k = 0; k < carte->nb_panneaux; k++)
        if (carte->panneaux[k].x == x && carte->panneaux[k].y == y) return 1;
    return 0;
}

// Hors du milieu d'une case, on peut viser un peu à côté : se décale d'une case si quelqu'un, ou un panneau, y répond.
static void vise(void) {
    int d = HEROS.dir, dx = HEROS.px - HEROS.x * 16, dy = HEROS.py - HEROS.y * 16;
    if (d < 2 ? !dx : !dy) return;
    int cx = d < 2 ? (dx > 0) - (dx < 0) : 0, cy = d < 2 ? 0 : (dy > 0) - (dy < 0);
    if (reagit(HEROS.x, HEROS.y, d) || bouche(HEROS.x + cx, HEROS.y + cy) ||
        type_de_case(HEROS.x + cx, HEROS.y + cy) & 4 || !reagit(HEROS.x + cx, HEROS.y + cy, d))
        return;
    HEROS.x += cx;
    HEROS.y += cy;
}
#else
#define recentre() ((void)0)
#define vise() ((void)0)
#endif
