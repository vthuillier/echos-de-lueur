// Couche matérielle commune : la GBA et le web présentent la même "console" au jeu.
#pragma once
// HOT : fonction copiée dans la mémoire rapide de la GBA (32 Ko internes) et compilée en ARM 32 bits.
#ifdef __arm__
#define HOT __attribute__((section(".iwram"),target("arm"),noinline))
#define FAST __attribute__((section(".iwbss"),aligned(4)))
#else
#define HOT
#define FAST
#endif
typedef unsigned char u8; typedef signed char s8; typedef unsigned short u16; typedef short s16; typedef unsigned int u32; typedef int s32;
enum{K_A=1,K_B=2,K_SEL=4,K_START=8,K_RIGHT=16,K_LEFT=32,K_UP=64,K_DOWN=128,K_R=256,K_L=512};
typedef struct{s16 x,y;u16 tile;u8 size,pal,flip,prio,on;}Spr; // size 0:16x16 1:16x32 2:32x32 3:64x64
#define NSPR 48
extern u16 pal[512];           // 0-255 décor, 256-511 sprites
extern s32 fade;               // 0 normal, 16 noir, -16 blanc
extern u32 ui[4800];           // calque interface 240x160, 4 bits par pixel, en tuiles
extern u8 ui_dirty;
extern u16 bgm[3][1024];       // 0 sol, 1 objets, 2 premier plan
extern u8 bg_dirty; extern s16 bgx,bgy;
extern Spr spr[NSPR];
extern u16 keys;
void hal_init(void);
void hal_frame(void);          // affiche puis attend l'image suivante
void load_bg(const u32*src,u32 words);
void load_obj(u32 tile,const u32*src,u32 words);
void note(u32 ch,u32 hz,u32 vol,u32 decay); // 0 et 1 carré, 2 basse, 3 bruit
void save_write(const void*p,u32 n); void save_read(void*p,u32 n);
void*memcpy(void*,const void*,__SIZE_TYPE__); void*memset(void*,int,__SIZE_TYPE__);
