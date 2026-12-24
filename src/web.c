// Version WebAssembly : la même console, dessinée en logiciel dans une image 240x160.
#include "hal.h"
#define EXP(n) __attribute__((export_name(#n)))
__attribute__((import_module("env"),import_name("frame"))) void js_frame(void);
__attribute__((import_module("env"),import_name("note"))) void js_note(u32,u32,u32,u32);
__attribute__((import_module("env"),import_name("save"))) void js_save(const void*,u32);
__attribute__((import_module("env"),import_name("load"))) void js_load(void*,u32);
u16 pal[512]; s32 fade; u32 ui[4800]; u8 ui_dirty; u16 bgm[3][1024]; u8 bg_dirty; s16 bgx,bgy; Spr spr[NSPR]; u16 keys;
static u32 bgt[8192],obt[8192],fb[240*160]; static u8 stack_async[65536] __attribute__((aligned(16)));
EXP(fb) u32*w_fb(void){return fb;}
EXP(astack) u8*w_as(void){return stack_async;}
static u16 inkeys; EXP(input) void w_in(u32 k){inkeys=k;}
void hal_init(void){}
void load_bg(const u32*s,u32 n){memcpy(bgt,s,n*4);}
void load_obj(u32 t,const u32*s,u32 n){memcpy(obt+t*8,s,n*4);}
void note(u32 c,u32 h,u32 v,u32 d){js_note(c,h,v,d);}
void save_write(const void*p,u32 n){js_save(p,n);} void save_read(void*p,u32 n){js_load(p,n);}
static u32 rgba[512]; static u16 line[240];
static void bgline(const u16*m,s32 y,s32 sx,s32 sy){
  s32 Y=(y+sy)&255;const u16*row=m+(Y>>3)*32;
  for(s32 x=-(sx&7),c=(sx>>3);x<240;x+=8,c++){u32 e=row[c&31],t=bgt[(e&1023)*8+(Y&7)];if(!t)continue;
    for(s32 i=0;i<8;i++,t>>=4)if((t&15)&&x+i>=0&&x+i<240)line[x+i]=(e>>12)*16+(t&15);}
}
static void sprites(s32 y,int prio){
  static const u8 W[4]={16,16,32,64},H[4]={16,32,32,64};
  for(int n=NSPR-1;n>=0;n--){Spr*s=&spr[n];if(!s->on||s->prio!=prio)continue;s32 v=y-s->y,w=W[s->size];if(v<0||v>=H[s->size])continue;
    for(s32 i=0;i<w;i++){s32 X=s->x+i;if(X<0||X>=240)continue;s32 u=s->flip?w-1-i:i;
      u32 p=(obt[((s->tile+(v>>3)*(w>>3)+(u>>3))&1023)*8+(v&7)]>>((u&7)*4))&15;if(p)line[X]=256+s->pal*16+p;}}
}
void hal_frame(void){
  for(int i=0;i<512;i++){s32 c=pal[i],r=(c&31),g=(c>>5)&31,b=(c>>10)&31;r=r<<3|r>>2;g=g<<3|g>>2;b=b<<3|b>>2;
    if(fade>0){r=r*(16-fade)>>4;g=g*(16-fade)>>4;b=b*(16-fade)>>4;}else if(fade<0){r+=(255-r)*-fade>>4;g+=(255-g)*-fade>>4;b+=(255-b)*-fade>>4;}
    rgba[i]=0xFF000000u|b<<16|g<<8|r;}
  for(s32 y=0;y<160;y++){
    memset(line,0,480);
    sprites(y,3);bgline(bgm[0],y,bgx,bgy);bgline(bgm[1],y,bgx,bgy);sprites(y,2);bgline(bgm[2],y,bgx,bgy);sprites(y,1);
    for(s32 c=0;c<30;c++){u32 t=ui[((y>>3)*30+c)*8+(y&7)];if(t)for(int i=0;i<8;i++,t>>=4)if(t&15)line[c*8+i]=240+(t&15);}
    sprites(y,0);
    for(s32 x=0;x<240;x++)fb[y*240+x]=rgba[line[x]];
  }
  js_frame(); keys=inkeys;
}
void*memcpy(void*d,const void*s,__SIZE_TYPE__ n){return __builtin_memcpy(d,s,n);}
void*memset(void*d,int c,__SIZE_TYPE__ n){return __builtin_memset(d,c,n);}
void game_main(void);
EXP(main) void w_main(void){game_main();}
