// Fait tourner le jeu 3DS sans fenêtre, dans le noyau libretro de l'émulateur Azahar.
//
// essai_3ds noyau.dylib jeu.3dsx dossier images [touches: image:masque,... ou image:masque@x/y pour poser le doigt en bas] [captures: n,n,...] [option=valeur ...]
// Les masques sont ceux de libretro : 1 B, 2 Y, 4 SELECT, 8 START, 16 haut, 32 bas, 64 gauche, 128 droite, 256 A, 512 X.
// Écrit dossier/i<n>.ppm et dossier/son.raw (stéréo, 16 bits).
#include <dlfcn.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "libretro.h"

static const char *dossier;
static char **choix;
static int nb_choix, bavard;

static struct {
    char cle[96], valeur[96];
} options[128];

static int nb_options;
static unsigned masque, image;
static int format = RETRO_PIXEL_FORMAT_0RGB1555, capture;
static FILE *son;
static unsigned long nb_son;

static void journal(enum retro_log_level n, const char *f, ...) {
    if (n < RETRO_LOG_WARN && !bavard) return;
    va_list a;
    va_start(a, f);
    vfprintf(stderr, f, a);
    va_end(a);
}

static void option(const char *cle, const char *defaut) {
    if (!cle || nb_options == 128) return;
    snprintf(options[nb_options].cle, 96, "%s", cle);
    snprintf(options[nb_options].valeur, 96, "%s", defaut ? defaut : "");
    size_t n = strlen(cle);
    for (int i = 0; i < nb_choix; i++)
        if (!strncmp(choix[i], cle, n) && choix[i][n] == '=')
            snprintf(options[nb_options].valeur, 96, "%s", choix[i] + n + 1);
    if (bavard) fprintf(stderr, "option %s = %s\n", cle, options[nb_options].valeur);
    nb_options++;
}

static bool environnement(unsigned c, void *d) {
    switch (c) {
        case RETRO_ENVIRONMENT_GET_LOG_INTERFACE:
            ((struct retro_log_callback *)d)->log = journal;
            return true;
        case RETRO_ENVIRONMENT_SET_PIXEL_FORMAT: format = *(int *)d; return true;
        case RETRO_ENVIRONMENT_GET_SYSTEM_DIRECTORY:
        case RETRO_ENVIRONMENT_GET_SAVE_DIRECTORY: *(const char **)d = dossier; return true;
        case RETRO_ENVIRONMENT_GET_CORE_OPTIONS_VERSION: *(unsigned *)d = 2; return true;
        case RETRO_ENVIRONMENT_SET_CORE_OPTIONS_V2:
            for (struct retro_core_option_v2_definition *o = ((struct retro_core_options_v2 *)d)->definitions;
                 o->key; o++) {
                if (bavard)
                    for (int i = 0; o->values[i].value; i++)
                        fprintf(stderr, "   %s : %s\n", o->key, o->values[i].value);
                option(o->key, o->default_value);
            }
            return true;
        case RETRO_ENVIRONMENT_SET_CORE_OPTIONS_V2_INTL:
            return environnement(RETRO_ENVIRONMENT_SET_CORE_OPTIONS_V2,
                                 ((struct retro_core_options_v2_intl *)d)->us);
        case RETRO_ENVIRONMENT_GET_VARIABLE: {
            struct retro_variable *v = d;
            for (int i = 0; i < nb_options; i++)
                if (!strcmp(options[i].cle, v->key)) {
                    v->value = options[i].valeur;
                    return true;
                }
            return false;
        }
        case RETRO_ENVIRONMENT_GET_VARIABLE_UPDATE: *(bool *)d = false; return true;
        default: return false;
    }
}

static void video(const void *p, unsigned w, unsigned h, size_t pas) {
    if (!capture || !p || p == RETRO_HW_FRAME_BUFFER_VALID) return;
    char nom[512];
    snprintf(nom, sizeof nom, "%s/i%u.ppm", dossier, image);
    FILE *f = fopen(nom, "wb");
    fprintf(f, "P6 %u %u 255\n", w, h);
    for (unsigned y = 0; y < h; y++)
        for (unsigned x = 0; x < w; x++) {
            unsigned c = ((const unsigned *)((const char *)p + y * pas))[x];
            fputc(c >> 16, f), fputc(c >> 8, f), fputc(c, f);
        }
    fclose(f);
}

static size_t audio(const int16_t *d, size_t n) {
    nb_son += n;
    if (son) fwrite(d, 4, n, son);
    return n;
}

static void audio1(int16_t g, int16_t d) {
    int16_t t[2] = {g, d};
    audio(t, 1);
}

static void rien(void) {}

static int doigt_x = -1, doigt_y, stick_x, stick_y;

static int16_t touche(unsigned j, unsigned type, unsigned i, unsigned id) {
    if (type == RETRO_DEVICE_POINTER && !j && !i && doigt_x >= 0) // l'écran du bas : 320x240 sous celui du haut, 400x240
        return id == RETRO_DEVICE_ID_POINTER_X   ? (40 + doigt_x - 200) * 0x7FFF / 200
               : id == RETRO_DEVICE_ID_POINTER_Y ? (240 + doigt_y - 240) * 0x7FFF / 240
               : id == RETRO_DEVICE_ID_POINTER_PRESSED;
    if (type == RETRO_DEVICE_ANALOG && !j && i == RETRO_DEVICE_INDEX_ANALOG_LEFT)
        return (id == RETRO_DEVICE_ID_ANALOG_X ? stick_x : stick_y) * 0x7FFF / 100;
    if (j || type != RETRO_DEVICE_JOYPAD || i) return 0;
    return id == RETRO_DEVICE_ID_JOYPAD_MASK ? masque : id < 16 ? masque >> id & 1 : 0;
}

#define F(n) __typeof__(n) *p_##n = (void *)dlsym(l, #n)

int main(int c, char **v) {
    if (c < 5) return 1;
    bavard = getenv("BAVARD") != 0;
    void *l = dlopen(v[1], RTLD_NOW);
    if (!l) return puts(dlerror()), 1;
    F(retro_set_environment);
    F(retro_set_video_refresh);
    F(retro_set_audio_sample);
    F(retro_set_audio_sample_batch);
    F(retro_set_input_poll);
    F(retro_set_input_state);
    F(retro_init);
    F(retro_load_game);
    F(retro_run);
    F(retro_get_system_av_info);
    dossier = v[3];
    unsigned n = atoi(v[4]);
    const char *t = c > 5 ? v[5] : "", *k = c > 6 ? v[6] : "";
    choix = v + 7, nb_choix = c > 7 ? c - 7 : 0;
    char nom[512];
    snprintf(nom, sizeof nom, "%s/son.raw", dossier);
    son = fopen(nom, "wb");
    p_retro_set_environment(environnement);
    p_retro_set_video_refresh(video);
    p_retro_set_audio_sample(audio1);
    p_retro_set_audio_sample_batch(audio);
    p_retro_set_input_poll(rien);
    p_retro_set_input_state(touche);
    p_retro_init();
    struct retro_game_info jeu = {.path = v[2]};
    if (!p_retro_load_game(&jeu)) return puts("chargement refusé"), 1;
    struct retro_system_av_info av;
    p_retro_get_system_av_info(&av);
    clock_t debut = clock();
    time_t mur = time(0);
    for (image = 1; image <= n; image++) {
        while (*t && (unsigned)atoi(t) <= image) {
            masque = atoi(strchr(t, ':') + 1);
            const char *d = strchr(t, '@'), *suite = strchr(t, ',');
            doigt_x = -1;
            if (d && (!suite || d < suite)) sscanf(d, "@%d/%d", &doigt_x, &doigt_y);
            d = strchr(t, '^'); // ^x/y : le stick, de -100 à 100, y vers le bas
            stick_x = stick_y = 0;
            if (d && (!suite || d < suite)) sscanf(d, "^%d/%d", &stick_x, &stick_y);
            t = strchr(t, ',') ? strchr(t, ',') + 1 : "";
        }
        capture = *k && (unsigned)atoi(k) <= image;
        if (capture) k = strchr(k, ',') ? strchr(k, ',') + 1 : "";
        p_retro_run();
    }
    printf("%u images, %ld s, processeur %.1f s, son %lu à %.0f Hz\n", n, (long)(time(0) - mur),
           (double)(clock() - debut) / CLOCKS_PER_SEC, nb_son, av.timing.sample_rate);
    fclose(son);
    fflush(stdout);
    _Exit(0); // le noyau s'arrête mal hors de RetroArch
}
