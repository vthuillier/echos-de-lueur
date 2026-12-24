// Interface : police, boîtes, dialogues, musique, saisie.
#include "game.h"
#include "../build/events.h"
#include "../build/data.h"
#ifdef TEST
static u16 bot_keys(void); static int t_force(const char*const*o,int n);
#endif
static u32 frame,rs=0x1234567; static u16 kdown,kprev; static u8 rep;
static u32 rnd(u32 n){rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;return (rs>>8)%n;}
// ---- son
static struct{const u8*p,*s;u16 t;}trk[4]; static u8 song=255,sfxt; static const u16*sfxp;
static void play(u32 s){if(song==s)return;song=s;for(int i=0;i<4;i++){trk[i].p=trk[i].s=songs[s].ch[i];trk[i].t=1;note(i,0,0,0);}}
static const u16 S_OK[]={988,2,1319,4,0},S_MOVE[]={784,2,0},S_NO[]={196,4,165,6,0},S_HIT[]={220,2,160,2,110,3,0},S_UP[]={523,4,659,4,784,4,1047,10,0},S_GET[]={784,5,988,5,1175,5,1568,14,0},S_HEAL[]={659,6,784,6,1047,6,1319,14,0},S_DOOR[]={294,3,392,4,0},S_LOW[]={392,6,330,6,262,12,0},S_SEE[]={1047,4,1047,4,1397,10,0},S_BUMP[]={130,3,0};
static void sfx(const u16*p){sfxp=p;sfxt=0;}
static void sound(void){
  for(int i=0;i<4;i++){if(song==255)break;
    if(--trk[i].t==0){const u8*p=trk[i].p;if(p[0]==255)p=trk[i].s;u32 n=p[0],d=p[1];trk[i].p=p+2;trk[i].t=d*songs[song].tempo;
      if(i==1&&sfxp)continue;if(sv.opt&OPT_MUTE)continue;
      if(!n){if(i<3)note(i,0,0,0);continue;}
      if(i==3){note(3,n==1?0x66:n==2?0x11:0x33,n==1?9:n==2?3:6,1);continue;}
      note(i,note_hz[n<108?n:107],i==0?11:i==1?6:12,i==0?(d>4?5:3):i==1?2:0);}}
  if(sfxp){if(sfxt)sfxt--;if(!sfxt){if(!sfxp[0]){sfxp=0;note(1,0,0,0);}else{note(1,sfxp[0],12,2);sfxt=sfxp[1];sfxp+=2;}}}
}
// Cri propre à chaque Écho : quatre notes tirées de son numéro, plus graves pour les costauds.
static void cry(int sp){static u16 b[9];u32 h=(sp+1)*2654435761u;int f=1250-species[sp].base[0]*6;if(f<220)f=220;for(int i=0;i<4;i++){b[i*2]=f+(int)((h>>(i*6))&63)*f/96;b[i*2+1]=2+((h>>(26+i))&3);}b[8]=0;sfx(b);}
static void vs(void){
  sound();hal_frame();frame++;
#if defined TEST&&!defined VITRINE
  keys=bot_keys();
#endif
  rs+=keys*31+1;if(!rs)rs=7;if(frame%60==0)sv.time++;
  kdown=keys&~kprev;if(keys&0xF0&&keys==kprev){if(++rep>18){rep=14;kdown|=keys&0xF0;}}else rep=0;kprev=keys;
}
static void wait(int n){while(n--)vs();}
static void fade_to(int t){while(fade!=t){fade+=fade<t?2:-2;vs();}}
// ---- texte
enum{INK=1,WHITE,CREAM,AMBER,GRAY,GREEN,YELLOW,RED,BLUE,DARK,LIGHT,TEAL,VIOLET,PINK,NIGHT};
static const u16 uipal[16]={0,0x1846,0x7FFF,0x6BBF,0x297B,0x4A31,0x2EA9,0x1F3E,0x295D,0x6E09,0x28C5,0x56F8,0x52C5,0x7E34,0x4DFD,0x1C63};
static const u8 tcol[7]={TEAL,YELLOW,VIOLET,GRAY,RED,BLUE,LIGHT};
static void ui_pal(void){memcpy(pal+240,uipal,32);}
HOT static void rect(int x,int y,int w,int h,u32 c){
  if(x<0){w+=x;x=0;}if(y<0){h+=y;y=0;}if(x+w>240)w=240-x;if(y+h>160)h=160-y;if(w<=0||h<=0)return;
  ui_dirty=1;u32 f=c*0x11111111u;int x1=x+w;
  for(int cx=x>>3;cx<=(x1-1)>>3;cx++){int a=x-cx*8,b=x1-cx*8;u32 m=0xFFFFFFFFu;if(a>0)m&=0xFFFFFFFFu<<(a*4);if(b<8)m&=0xFFFFFFFFu>>((8-b)*4);
    for(int j=y;j<y+h;j++){u32*p=&ui[((j>>3)*30+cx)*8+(j&7)];*p=(*p&~m)|(f&m);}}
}
static void cls(void){memset(ui,0,sizeof ui);ui_dirty=1;}
static void box(int x,int y,int w,int h){rect(x+1,y,w-2,h,INK);rect(x,y+1,w,h-2,INK);rect(x+2,y+1,w-4,h-2,AMBER);rect(x+1,y+2,w-2,h-4,AMBER);rect(x+3,y+3,w-6,h-6,INK);rect(x+4,y+4,w-8,h-8,CREAM);}
static int cw(u8 c){return font_rows[c*12]+(font_rows[c*12]?1:0);}
static int tw(const char*s){int w=0;while(*s)w+=cw(*s++);return w;}
HOT static int chr(int x,int y,u8 c,u32 col){
  const u16*g=font_rows+c*12;int w=g[0];if(!w)return 0;
  for(int j=0;j<11;j++){u32 r=g[j+1];if(!r||y+j<0||y+j>159)continue;for(int i=0;i<w;i++)if((r>>(w-1-i))&1){int X=x+i,Y=y+j;if(X<0||X>239)continue;u32*p=&ui[((Y>>3)*30+(X>>3))*8+(Y&7)];int s=(X&7)*4;*p=(*p&~(15u<<s))|(col<<s);}}
  ui_dirty=1;return w+1;
}
static int text(int x,int y,const char*s,u32 c){while(*s)x+=chr(x,y,*s++,c);return x;}
static void textr(int x,int y,const char*s,u32 c){text(x-tw(s),y,s,c);}
static void textc(int x,int y,const char*s,u32 c){text(x-tw(s)/2,y,s,c);}
static char*num(char*o,int n){char b[12];int i=0;if(n<0){*o++='-';n=-n;}do{b[i++]='0'+n%10;n/=10;}while(n);while(i)*o++=b[--i];*o=0;return o;}
static char fb_[4][512];static u8 fi;
static const char*fmt(const char*f,...){ // %s, %d, et @ pour le nom du joueur
  char*o=fb_[fi=(fi+1)&3],*b=o;__builtin_va_list a;__builtin_va_start(a,f);
  for(;*f;f++){if(*f=='%'){f++;if(*f=='s'){const char*s=__builtin_va_arg(a,const char*);while(*s)*o++=*s++;}else if(*f=='d')o=num(o,__builtin_va_arg(a,int));else *o++=*f;}
    else if(*f=='@'){for(const char*s=sv.name;*s;)*o++=*s++;}else *o++=*f;}
  *o=0;__builtin_va_end(a);return b;
}
static void wrap(int x,int y,int w,const char*s,u32 c,int lh){int X=x;
  while(*s){const char*e=s;int W=0;while(*e&&*e!=' ')W+=cw(*e++);if(X+W>x+w){X=x;y+=lh;}while(s<e)X+=chr(X,y,*s++,c);if(*s==' ')X+=chr(X,y,*s++,c);}}
static void hide_spr(int a,int b){for(;a<b;a++)spr[a].on=0;}
static void put_spr(int i,int x,int y,int tile,int size,int p,int prio){spr[i]=(Spr){x,y,tile,size,p,0,prio,1};}
// ---- dialogues : "NOM|texte"
static u8 in_battle;
static const char*const who[]={"CLAUDE","COLOMBE","NO\311","ISIDORE","V\311RANE","BAPTISTE","VESPER","REFLET","AMBRE","PLUME","OCTAVE","SIBYLLE","PAPA","LACUNE"};
static int same(const char*a,const char*b,int n){while(n--)if(*a++!=*b++)return 0;return !*b;}
static void face(int i,int x,int y){load_obj(448,face_gfx+i*512,512);memcpy(pal+256+15*16,face_pal+i*16,32);rect(x-3,y-3,70,70,INK);rect(x-2,y-2,68,68,AMBER);rect(x,y,64,64,NIGHT);put_spr(0,x,y,448,3,15,0);}
static void say_(const char*s,int hold){
  int f=-1,bar=0;static u8 x_;s=fmt(s);const char*nm=s;while(nm[bar]&&nm[bar]!='|')bar++;if(!nm[bar])bar=0;
  if(bar){for(int i=0;i<14;i++)if(same(nm,who[i],bar))f=i;s=nm+bar+1;}
  if(!in_battle)rect(0,30,240,82,0);
  if(f>=0&&!in_battle)face(f,10,42);
  int more=1;
  while(more){
    box(0,112,240,48);
    if(bar&&!in_battle){int w=8,x=f>=0?82:6;for(int i=0;i<bar;i++)w+=cw(nm[i]);rect(x-1,98,w+2,15,INK);rect(x,99,w,13,AMBER);int X=x+4;for(int i=0;i<bar;i++)X+=chr(X,99,nm[i],WHITE);}
    int x=10,y=117,ln=0;more=0;kdown=0;
    while(*s){const char*e=s;int W=0;while(*e&&*e!=' ')W+=cw(*e++);
      if(x+W>231){if(++ln==3){more=1;break;}x=10;y+=13;}
      while(s<e){x+=chr(x,y,*s++,INK);if(!(kdown&(K_A|K_B))&&!(keys&K_B)&&(!(sv.opt&OPT_FAST)||!(++x_&3))){vs();}}
      if(*s==' ')x+=chr(x,y,*s++,INK);}
    if(hold&&!more){vs();return;}
    kdown=0;do{vs();rect(224,147,9,6,CREAM);if(frame&16){rect(225,148,7,1,RED);rect(226,149,5,1,RED);rect(227,150,3,1,RED);rect(228,151,1,1,RED);}}while(!(kdown&(K_A|K_B)));
    sfx(S_MOVE);
  }
  if(!in_battle){cls();spr[0].on=0;}
}
static void say(const char*s){say_(s,0);}
static int choose(int x,int y,int w,const char*const*o,int n,int d,int cancel){
#ifdef TEST
  {int f=t_force(o,n);if(f>=0)return f;}
#endif
  int c=d;box(x,y,w,n*13+10);
  for(;;){for(int i=0;i<n;i++){rect(x+5,y+5+i*13,7,12,CREAM);text(x+13,y+4+i*13,o[i],INK);if(i==c)for(int k=0;k<4;k++)rect(x+6+k,y+7+i*13+k,1,7-2*k,RED);}
    do vs();while(!kdown);
    if(kdown&K_UP){c=(c+n-1)%n;sfx(S_MOVE);}if(kdown&K_DOWN){c=(c+1)%n;sfx(S_MOVE);}
    if(kdown&K_A){sfx(S_OK);return c;}if(kdown&K_B&&cancel){sfx(S_NO);return -1;}}
}
static int ask(const char*q,const char*const*o,int n){say_(q,1);int w=0;for(int i=0;i<n;i++)if(tw(o[i])>w)w=tw(o[i]);w+=24;int r=choose(238-w,n>7?-2:110-n*13-10,w,o,n,0,0);if(!in_battle){cls();spr[0].on=0;}return r;}
static const char*const YN[]={"Oui","Non"};
static int yes(const char*q){return ask(q,YN,2)==0;}
// ---- saisie du nom
static void enter_name(void){
  static const char L[]="ABCDEFGHIJKLMNOPQRSTUVWXYZ\311\310\307'-.";int c=0,n=0;char b[10]={0};
  for(;;){cls();rect(0,0,240,160,DARK);box(20,10,200,34);text(30,14,"Ton pr\351nom ?",GRAY);text(30,27,b,INK);rect(30+tw(b),36,6,1,RED);
    box(20,50,200,100);
    for(int i=0;i<32;i++){int x=34+(i%8)*23,y=56+(i/8)*17;if(i==c){rect(x-4,y-1,15,14,AMBER);}char t[2]={L[i],0};text(x,y,t,i==c?WHITE:INK);}
    if(c==32)rect(30,126,80,16,AMBER);if(c==33)rect(130,126,80,16,AMBER);text(44,128,"Effacer",c==32?WHITE:INK);text(150,128,"Valider",c==33?WHITE:INK);
    do vs();while(!kdown);sfx(S_MOVE);
    if(c<32){if(kdown&K_LEFT)c=c%8?c-1:c+7;if(kdown&K_RIGHT)c=c%8==7?c-7:c+1;if(kdown&K_UP)c=c<8?32+(c>3):c-8;else if(kdown&K_DOWN)c=c>23?32+(c%8>3):c+8;}
    else{if(kdown&(K_LEFT|K_RIGHT))c^=1;if(kdown&K_UP)c=c==32?25:30;if(kdown&K_DOWN)c=c==32?1:6;}
    if(kdown&K_START)c=33;
    if((kdown&K_B||(kdown&K_A&&c==32))&&n)b[--n]=0;else if(kdown&K_A&&c<32&&n<8){b[n++]=L[c];b[n]=0;}
    else if(kdown&K_A&&c==33){if(!n)memcpy(b,"ALEX",5);memcpy(sv.name,b,10);cls();return;}}
}
