// La partie en volume de la version 3DS, voir scene3d.c.
#pragma once
#include "hal.h"
#include <3ds.h>
#include <citro3d.h>

bool scene3d_init(void);              // faux si les modèles manquent : tout reste en couches
bool scene3d_prepare(void);           // charge ce qu'il faut ; vrai s'il y a une scène à montrer
void scene3d_dessine(float ecart);    // pour un œil, de -1 à 1
bool scene3d_combattant(int n);       // vrai si le sprite n est un Écho montré en volume
void scene3d_accroche(float *x, float *y); // du point de l'écran d'origine à sa place dans la vue en volume
bool scene3d_portrait_pret(int n);         // vrai si le sprite n, sur un écran plat, est un Écho à montrer en volume
void scene3d_portrait(int n, float grand, float ecart); // le dessine ; grand : pixels de l'écran par pixel du jeu
extern bool scene3d_peine; // la puce ne suit plus : il faut alléger
extern u32 scene3d_triangles;
u32 scene3d_fond(void);               // couleur derrière tout
