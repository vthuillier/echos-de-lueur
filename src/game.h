#pragma once
#include "hal.h"
typedef struct{const char*name;u8 type,pow,acc,cost,ef;}Move;
typedef struct{const char*name,*desc;u8 type,base[4],evo,rate;const u8*learn;}Species;
typedef struct{const char*name;u16 price;const char*desc;}Item;
typedef struct{const char*name,*pre,*post;s8 face;u16 money;u8 n;struct{u8 sp,lv;}team[6];}Trainer;
typedef struct{u8 x,y;u16 look;u8 dir,sight;s16 trainer;u8 hide,show;s16 item;const char*text;void(*fn)(void);}Npc;
typedef struct{u8 x,y,to,tx,ty,dir,kind,flag;const char*msg;}Warp;
typedef struct{u8 x,y;const char*text;}Sign;
typedef struct{u8 sp,lo,hi,w;}Wild;
typedef struct{const char*name;u8 w,h,mood,song,nn,nw,ns,dark;const u16*map;const Npc*npc;const Warp*warp;const Sign*sign;const Wild*wild;}Map;
typedef struct{u8 tempo;const u8*ch[4];}Song;
typedef struct{u8 sp,lv,iv,mv[4],iris;u16 hp,xp;}Mon; // iris : 1 si irisé (couleurs rares)
typedef struct{
  u32 magic,sum,time;char name[10];u8 map,x,y,dir,rmap,rx,ry,hmap,hx,hy,hr[3],starter,np,nbox;u8 item[8];u16 money,end;
  u8 flag[16],seen[4],caught[4];Mon party[6],box[30];
}SaveV1; // première version du jeu : encore lue, puis convertie
#define NBOX 180
typedef struct{
  u32 magic,sum,time;char name[10];u8 map,x,y,dir,rmap,rx,ry,hmap,hx,hy,hr[3],starter,np,nbox,diff,chap,encens;u8 item[16],vis[16];u16 money,end;
  u8 flag[24],seen[32],caught[32];Mon party[6],box[NBOX];
  // ajouté en version 3, toujours à la fin : les parties plus anciennes y lisent des zéros
  u8 opt,misc,qk,qa,qn,qd,cheats;u8 med[8],iris[32];u16 qtot,wins,catches,evos,tour;u32 steps;
}Save;
static Save sv;
#define SAVE_V2 ((__builtin_offsetof(Save,opt)+3)&~3u) // taille d'une sauvegarde de version 2
enum{OPT_FAST=1,OPT_NOANIM=2,OPT_NOAUTO=4,OPT_RUN=8,OPT_MUTE=16};
enum{MISC_NUIT=1};
#define has(f) ((sv.flag[(f)>>3]>>((f)&7))&1)
#define set(f) (sv.flag[(f)>>3]|=1<<((f)&7))
#define TRF(t) (128+(t)) // 0-127 histoire, 128-191 dresseurs battus
