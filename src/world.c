// Exploration : cartes, personnages, déplacements, rencontres.
typedef struct{s16 px,py;u8 x,y,dir,anim,on,look,id;s16 mon;}Ent;
static Ent en[18];static u8 nen;static const Map*M;static const s8 DX[4]={0,0,-1,1},DY[4]={1,-1,0,0};static s16 lastcx,lastcy;static u8 cur_npc;static u8 moving,warp_pending;
#define PL en[0]
#define LAMP en[1]
static int cell(int x,int y){if(x<0||y<0||x>=M->w||y>=M->h)return 1;return M->map[y*M->w+x]>>12;}
// Jour et nuit : un cycle dure vingt minutes de jeu. Les couleurs glissent d'une étape à l'autre.
static u8 tr_=32,tg_=32,tb_=32;
static int daytime(void){return sv.time%1200;}
static int is_night(void){int t=daytime();return t>=700&&t<1100;}
static int outside(void){return M&&M->mood<=MOOD_LAVA;}
HOT static u16 tint(u16 c){int r=(c&31)*tr_>>5,g=(c>>5&31)*tg_>>5,b=(c>>10&31)*tb_>>5;return (r>31?31:r)|(g>31?31:g)<<5|(b>31?31:b)<<10;}
static void sky(int force){
  static const struct{u16 t;u8 r,g,b;}K[]={{0,32,32,32},{560,32,32,32},{640,34,26,25},{740,15,18,27},{1060,15,18,27},{1140,34,28,27},{1200,32,32,32}};
  int r=32,g=32,b=32;if(outside()){int t=daytime(),i=0;while(t>=K[i+1].t)i++;int n=t-K[i].t,d=K[i+1].t-K[i].t;r=K[i].r+(K[i+1].r-K[i].r)*n/d;g=K[i].g+(K[i+1].g-K[i].g)*n/d;b=K[i].b+(K[i+1].b-K[i].b)*n/d;}
  if(!force&&r==tr_&&g==tg_&&b==tb_)return;tr_=r;tg_=g;tb_=b;
  for(int i=0;i<128;i++)pal[i]=tint(mood_pal[M->mood*128+i]);pal[0]=0;
  if(g<25)for(int p=2;p<8;p++)pal[p*16+15]=0x2F7F; // la nuit, les fenêtres s'allument
  for(int i=0;i<nen;i++)if(i!=1){const u16*s=en[i].mon>=0?mon_pal+en[i].mon*16:look_pal+en[i].look*16;for(int k=0;k<16;k++)pal[256+i*16+k]=tint(s[k]);} // la lanterne, elle, éclaire
}
// Météo et petites choses dans l'air, selon l'endroit et l'heure
static int raining(void){return (M->mood==MOOD_MARSH&&sv.time/200%3)||(M->mood==MOOD_DAY&&(sv.time/240+sv.map*3)%6==5);}
HOT static void ambiance(int cx,int cy){
  int k=!outside()?-1:M->mood==MOOD_SNOW?0:raining()?1:is_night()&&M->mood!=MOOD_LAVA?3:M->mood==MOOD_FOREST||sv.map==MAP_JARDIN?2:M->mood==MOOD_LAVA?4:M->mood==MOOD_SAND?5:-1;
  if(k<0){hide_spr(28,44);return;}
  int n=k==3?8:k==2?7:k==4||k==5?10:16;for(int i=0;i<16;i++){if(i>=n){spr[28+i].on=0;continue;}
    int f=frame+i*977,x=i*53+(i*i*7),y=i*31;
    if(k==0){y+=f*(2+(i&1))/4;x+=((f>>4)&15)-((f>>4)&16?((f>>4)&15)*2:0);}else if(k==1){y+=f*4;x-=f;}else if(k==2){y+=f/3;x-=f/2+((f>>5)&3);}
    else if(k==3){x+=(f>>3&31)-((f>>3&32)?(f>>3&31)*2:0);y+=(f>>4&15)-((f>>4&16)?(f>>4&15)*2:0);}else if(k==4){y-=f/2;x+=(f>>4)&7;}else{x+=f*2;y+=(f>>4)&3;}
    x=((x-cx)&255)-8;y=((y-cy)&255)-8;put_spr(28+i,x,y,PART+(k==4?3:k)*4,0,14,1);if(k==3&&(f>>4)%5>2)spr[28+i].on=0;}
}
HOT static void draw_world(void){
  int cx=PL.px+8-120,cy=PL.py+8-80,mx=M->w*16-240,my=M->h*16-160;
  if(mx<0)cx=mx/2;else cx=cx<0?0:cx>mx?mx:cx;if(my<0)cy=my/2;else cy=cy<0?0:cy>my?my:cy;
  int tx=cx>>4,ty=cy>>4;
  if(tx!=lastcx||ty!=lastcy){lastcx=tx;lastcy=ty;bg_dirty=1;
    for(int j=0;j<11;j++)for(int i=0;i<16;i++){int x=tx+i,y=ty+j;x=x<0?0:x>=M->w?M->w-1:x;y=y<0?0:y>=M->h?M->h-1:y;const u16*m=metas[M->map[y*M->w+x]&4095];
      for(int l=0;l<3;l++){u16*o=&bgm[l][j*64+i*2];o[0]=m[l*4];o[1]=m[l*4+1];o[32]=m[l*4+2];o[33]=m[l*4+3];}}}
  bgx=cx&15;bgy=cy&15;
  if(!(frame&31)&&M->mood<=MOOD_LAVA){pal[10]=tint(mood_pal[M->mood*128+((frame&32)?11:10)]);}if(!(frame&63))sky(0);ambiance(cx,cy);
  hide_spr(8,28);int n=0;u8 ord[18];
  for(int i=0;i<nen;i++)if(en[i].on){int k=n++;while(k&&(en[ord[k-1]].py<en[i].py||(en[ord[k-1]].py==en[i].py&&i==0))){ord[k]=ord[k-1];k--;}ord[k]=i;}
  for(int k=0;k<n;k++){Ent*e=&en[ord[k]];int i=ord[k];
    if(e->mon>=0){put_spr(8+k,e->px-cx-8,e->py-cy-16+((frame>>4)&1),i*16,2,i,2);continue;}
    int f=e->dir==0?0:e->dir==1?3:6;if(e->anim)f+=(e->anim>>3&1)?1+(e->anim>>4&1):0;
    static u8 fr[18];static u16 lk[18];if(fr[i]!=f+1||lk[i]!=e->look+M->w*64+sv.map*7||warp_pending){fr[i]=f+1;lk[i]=e->look+M->w*64+sv.map*7;load_obj(i*16,look_gfx+(e->look*9+f)*64,64);}
    int by=i==1?((frame>>4)&3):0;if(by==3)by=1;put_spr(8+k,e->px-cx,e->py-cy-18-by*(i==1),i*16,1,i,2);spr[8+k].flip=e->dir==3&&e->look<LK_ITEM;}
  warp_pending=0;
}
static void wvs(void){draw_world();vs();}
static int npc_on(const Npc*n){return !(n->hide&&has(n->hide))&&!(n->show&&!has(n->show));}
static void sync_npcs(void){for(int i=0;i<M->nn;i++)en[i+2].on=npc_on(&M->npc[i]);}
static void world_gfx(void){
  load_bg(world_tiles,sizeof world_tiles/4);ui_pal();part_gfx();hide_spr(0,NSPR);lastcx=lastcy=-99;warp_pending=1;
  for(int i=0;i<nen;i++){if(en[i].mon>=0){load_obj(i*16,mon_icon+en[i].mon*128,128);}}
  memcpy(pal+256+16,look_pal+en[1].look*16,32);sky(1);
}
static void set_ent(Ent*e,int x,int y,int d,int look){e->x=x;e->y=y;e->px=x*16;e->py=y*16;e->dir=d;e->anim=0;e->on=1;e->mon=look>=100?look-100:-1;e->look=look>=100?0:look;}
static void load_map(int m,int x,int y,int d){
  sv.map=m;M=&maps[m];set_ent(&PL,x,y,d,LK_HERO);set_ent(&LAMP,x,y,0,LK_CLAUDE);LAMP.on=has(FL_PARLE);nen=2+M->nn;for(int i=0;i<M->nn;i++)set_ent(&en[i+2],M->npc[i].x,M->npc[i].y,M->npc[i].dir,M->npc[i].look);
  sv.vis[m>>3]|=1<<(m&7);sync_npcs();world_gfx();play(M->song);moving=0;
}
static void banner(void){box(4,4,tw(M->name)+20,22);text(14,9,M->name,INK);}
// Carton de titre : le chapitre commence quand on atteint sa carte, sa condition remplie. Appelée écran noir.
static void chapter(void){
  int i=NCHAP-1;while(i>=sv.chap&&!(chaps[i].map==sv.map&&(!chaps[i].flag||has(chaps[i].flag))))i--;if(i<sv.chap)return;sv.chap=i+1;
  hide_spr(0,NSPR);cls();rect(0,0,240,160,NIGHT);textc(120,52,fmt("Chapitre %d",i+1),AMBER);textc(120,70,chaps[i].name,WHITE);rect(90,90,60,1,AMBER);wrap(24,100,192,chaps[i].sum,LIGHT,13);
  sfx(S_GET);fade_to(0);kdown=0;for(int k=0;k<360&&!(k>30&&kdown&(K_A|K_B));k++)vs();fade_to(16);cls();lastcx=-99;warp_pending=1;
}
static int ent_at(int x,int y){for(int i=2;i<nen;i++)if(en[i].on&&en[i].x==x&&en[i].y==y)return i;return 0;}
static void follow(int px,int py){LAMP.px+=(px-LAMP.px)/6+((px>LAMP.px)-(px<LAMP.px));LAMP.py+=(py-LAMP.py)/6+((py>LAMP.py)-(py<LAMP.py));}
static void lamp_step(void){static const s8 ox[4]={11,-11,13,-13},oy[4]={-3,3,1,1};follow(PL.px+ox[PL.dir],PL.py+oy[PL.dir]);}
static void step(Ent*e,int d,int sp){e->dir=d;for(int i=0;i<16;i+=sp){e->px+=DX[d]*sp;e->py+=DY[d]*sp;e->anim+=sp;if(!e->anim)e->anim=32;lamp_step();wvs();}e->x+=DX[d];e->y+=DY[d];}
static void walk(Ent*e,int d,int n){while(n--)step(e,d,1);e->anim=0;wvs();}
static void bubble(Ent*e){sfx(S_SEE);draw_world();int bx=e->px+bgx*0,i;(void)bx;for(i=8;i<28;i++)if(spr[i].on&&spr[i].tile==(e-en)*16)break;int x=spr[i].x,y=spr[i].y-6;box(x,y,16,16);rect(x+7,y+4,2,5,RED);rect(x+7,y+10,2,2,RED);for(int k=0;k<30;k++)wvs();rect(x,y,16,16,0);}
// Point de retour après une défaite, avec la ville où mène sa porte.
static void set_heal(void){sv.hmap=sv.map;sv.hx=PL.x;sv.hy=PL.y;memcpy(sv.hr,&sv.rmap,3);}
static void whiteout(void){memcpy(&sv.rmap,sv.hr,3);load_map(sv.hmap,sv.hx,sv.hy,1);heal_all();cls();fade_to(0);wvs();say("CLAUDE|Tout le monde est soign\351, respire. Perdre n'efface rien de ce que vous avez appris. On repart quand tu veux.");}
static int lost;
static int rematch(int id);
static int duel_t(const Trainer*t){int r=fight(t,0);if(!r){lost=1;whiteout();return 0;}world_gfx();sync_npcs();play(M->song);draw_world();fade_to(0);return 1;}
static int duel(int t){return duel_t(&trainers[t]);}
static void do_warp(void){
  for(int i=0;i<M->nw;i++){const Warp*w=&M->warp[i];if(w->x!=PL.x||w->y!=PL.y)continue;
    if(w->flag&&!has(w->flag)){PL.anim=0;say(w->msg);walk(&PL,PL.dir^1,1);return;}
    if(w->kind!=1||1)sfx(S_DOOR);fade_to(16);
    if(w->kind==1){sv.rmap=sv.map;sv.rx=PL.x;sv.ry=PL.y+1;load_map(w->to,w->tx,w->ty,1);}
    else if(w->kind==2)load_map(sv.rmap,sv.rx,sv.ry,0);
    else load_map(w->to,w->tx,w->ty,w->dir);
    LAMP.px+=8;chk=1;chapter();banner();draw_world();fade_to(0);for(int k=0;k<40&&!keys;k++)wvs();rect(0,0,240,30,0);return;}
}
static void run_npc(int i){
  const Npc*n=&M->npc[i-2];cur_npc=i;Ent*e=&en[i];lost=0;PL.anim=0;
  if(e->look<LK_ITEM&&e->mon<0)e->dir=PL.x<e->x?2:PL.x>e->x?3:PL.y<e->y?1:0;wvs();
  if(n->item>=0){int it=n->item>>4,q=n->item&15;sv.item[it]+=q;set(n->hide);sfx(S_GET);sync_npcs();say(fmt("Tu trouves : %s x%d !",items[it].name,q));return;}
  if(n->trainer>=0){const Trainer*t=&trainers[n->trainer];if(has(TRF(n->trainer))){say(fmt("%s|%s",t->name,t->post));rematch(n->trainer);return;}
    say(fmt("%s|%s",t->name,t->pre));if(duel(n->trainer)){set(TRF(n->trainer));say(fmt("%s|%s",t->name,t->post));}return;}
  chk=1;if(n->fn)n->fn();else say(n->text);
}
static int spotted(void){
  for(int i=0;i<M->nn;i++){const Npc*n=&M->npc[i];Ent*e=&en[i+2];if(!n->sight||!e->on||(n->trainer>=0&&has(TRF(n->trainer))))continue;
    for(int k=1,x=e->x+DX[n->dir],y=e->y+DY[n->dir];k<=n->sight;k++,x+=DX[n->dir],y+=DY[n->dir]){
      if(x==PL.x&&y==PL.y){PL.anim=0;e->dir=n->dir;bubble(e);if(k>1)walk(e,n->dir,k-1);PL.dir=n->dir^1;run_npc(i+2);return 1;}
      if(cell(x,y)&1||ent_at(x,y))break;}}
  return 0;
}
// Rêve et Silence sortent la nuit, Raison et Coeur le jour : deux fois plus de chances, jamais zéro
static int ww(const Wild*w){int t=species[w->sp].type;return w->w*(outside()&&(is_night()?t==2||t==3:t==0||t==4)?2:1);}
#define IRIS 128
static void encounter(void){
  int c=cell(PL.x,PL.y);if(!M->wild[0].w||alive()<0)return;if(sv.encens){sv.encens--;return;}if(M->dark){if(rnd(100)>=5)return;}else if(!(c&2)||rnd(100)>=11)return;
  int t=0;for(const Wild*w=M->wild;w->w;w++)t+=ww(w);t=rnd(t);const Wild*w=M->wild;while(t>=ww(w))t-=ww(w),w++;
  Mon m=mk(w->sp,foe_lv(w->lo+rnd(w->hi-w->lo+1),0));if(!rnd(IRIS))m.iris=1;PL.anim=0;if(!fight(0,&m)){whiteout();return;}world_gfx();play(M->song);draw_world();fade_to(0);
}
