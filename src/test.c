// Robot de test : joue toute l'histoire seul (compilé avec --test uniquement).
typedef struct{void(*fn)(void);u8 flag,lv;}Goal;
static const Goal goals[]={{ev_colombe,FL_STARTER,0},{ev_noe_lab,FL_NOE1,0},{ev_papa,FL_PAPA,0},{ev_livre1,FL_LIV1,0},{ev_livre2,FL_LIV2,0},{ev_livre3,FL_LIV3,0},{ev_isidore,FL_L1,12},{ev_statue2,FL_PORTE,16},{ev_verane,FL_L2,18},{ev_noe_cave,FL_NOE2,21},{ev_malade,FL_MALADE,0},{ev_baptiste,FL_L3,25},{ev_camp,FL_CAMP,0},{ev_vesper,FL_L4,32},{ev_noe_final,FL_NOE3,35},{ev_verilumine,FL_FIN,0},
 {ev_octave,FL_ENCR,0},{ev_plume,FL_PLUME,36},{ev_lettre,FL_LETTRE,0},{ev_nom1,FL_NOM1,0},{ev_nom2,FL_NOM2,0},{ev_nom3,FL_NOM3,0},{ev_lacune,FL_PG1,40},{ev_journal1,FL_JRN1,0},{ev_ambre1,FL_PG2,47},{ev_journal2,FL_JRN2,0},{ev_vesper_forge,FL_VESP2,0},{ev_sibylle,FL_PG3,52},{ev_ambre2,FL_PG4,57},{ev_noe_blanc,FL_NOEB,0},{ev_omblanc,FL_FIN2,60},
 {ev_octave,FL_JARD,0},{ev_octave,FL_VENTS,0},{ev_champ,FL_AR1,65},{ev_champ,FL_AR2,65},{ev_champ,FL_AR3,66},{ev_champ,FL_AR4,67},{ev_champ,FL_CHAMP,70},{ev_isidore,FL_LETTRE2,0},{ev_claude_duel,FL_FIN3,74}};
#define NG (int)(sizeof goals/sizeof*goals)
#ifndef BOTDIFF
#define BOTDIFF 1
#endif
__attribute__((used)) volatile u32 tstat[128]={0xB07B07B0,0x51A7E5}; // 2 but, 3 images, 4 carte, 5 x, 6 y, 7 défaites, 8 combats, 16+ niveau atteint par but, 72+ niveau avant ajustement, 14 défaites sur le but en cours
static u8 td[64*32],tf[64*32];static u8 tm[NMAP];
static u8 t_arene,t_stop,t_box;static int t_force(const char*const*o,int n){if(t_box&&same(o[0],"Prendre",7))return t_box-1;if(t_box&&same(o[0],"Le garder",9))return 1;if(same(o[0],"Duel suivant",12))return t_stop?--t_stop==0:0;if(t_arene)for(int i=0;i<n;i++)if(o[i]==maps[MAP_ARENE].name)return i;if(same(o[0],"Au combat !",11))return 0;if(same(o[0],"Balade",6))return BOTDIFF;if(same(o[0],"Anselme",7))return !has(FL_NOM1)?0:!has(FL_NOM2)?1:2;for(int i=0;i<n;i++)if(same(o[i],"La Lune",7)||same(o[i],"Je ne sais pas",14))return i;return n==5?3:-1;}
static int tpath(int tx,int ty,int adj){ // direction vers la cible, -1 impossible, 4 arrivé
  memset(td,255,sizeof td);int W=M->w,H=M->h,a=0,b=0;static u16 q[2048];
  #define SEED(X,Y) do{int x_=X,y_=Y;if(x_>=0&&y_>=0&&x_<W&&y_<H&&!(cell(x_,y_)&1)&&!ent_at(x_,y_)&&td[y_*W+x_]==255){td[y_*W+x_]=4;q[b++]=y_*W+x_;}}while(0)
  if(adj){for(int r=1;r<3&&!b;r++)for(int d=0;d<4;d++)SEED(tx+DX[d]*r,ty+DY[d]*r);}else SEED(tx,ty);
  while(a<b){int c=q[a++],x=c%W,y=c/W;if(x==PL.x&&y==PL.y)return td[c];for(int d=0;d<4;d++){int X=x-DX[d],Y=y-DY[d];if(X<0||Y<0||X>=W||Y>=H||td[Y*W+X]!=255||cell(X,Y)&1||ent_at(X,Y)||(cell(X,Y)&4&&!(X==PL.x&&Y==PL.y)))continue;td[Y*W+X]=d;q[b++]=Y*W+X;}}
  return -1;
}
static int thop(int to){ // première sortie à prendre pour rejoindre une carte
  static u8 q[NMAP],fw[NMAP];int a=0,b=0;memset(tm,0,NMAP);tm[sv.map]=1;q[b++]=sv.map;fw[sv.map]=255;
  while(a<b){int m=q[a++];if(m==to)return fw[m];for(int i=0;i<maps[m].nw;i++){const Warp*w=&maps[m].warp[i];if(w->flag&&!has(w->flag))continue;int t=w->kind==2?sv.rmap:w->to;if(t>=NMAP||tm[t])continue;tm[t]=1;fw[t]=m==sv.map?i:fw[m];q[b++]=t;}}
  return -1;
}
static int train; // mode naturel : après une défaite, s'entraîner dans l'herbe jusqu'à ce niveau
static int wild_dir(void){ // va vers une carte sauvage, puis s'y promène
  static u8 gx,gy;static int wm=-1;int L=sv.party[0].lv;
  if(sv.map!=wm||rnd(400)==0){int b=-1,bs=-999;for(int m=0;m<NMAP;m++){if(!maps[m].wild[0].w)continue;int h=maps[m].wild[0].hi,s=h>L+3?-h:h;if(s>bs&&(m==sv.map||thop(m)>=0))bs=s,b=m;}wm=b;if(b<0)return -1;}
  if(sv.map!=wm){int h=thop(wm);if(h<0)return -1;int d=tpath(M->warp[h].x,M->warp[h].y,0);return d==4?(M->warp[h].kind==2?0:PL.dir):d;}
  for(int k=0;k<60;k++){if(gx<M->w&&gy<M->h&&!(gx==PL.x&&gy==PL.y)&&(cell(gx,gy)&(M->dark?0:2)||(M->dark&&!(cell(gx,gy)&5)))){int d=tpath(gx,gy,0);if(d>=0&&d<4)return d;}gx=rnd(M->w);gy=rnd(M->h);}
  return -1;
}
static const u16*t_scr;static int t_wait;
static u16 bot_keys(void){
#ifdef ANNEXES
  static u32 ta;ta++;if(t_scr){if(++t_wait%8)return 0;if(!*t_scr){t_scr=0;return 0;}return *t_scr++;}
  if(in_battle&&P.m&&E.m&&P.m->hp&&E.m->hp){int k=best(&P,&E,1);for(int i=1;i<4;i++)if(P.m->mv[i]==k){P.m->mv[i]=P.m->mv[0];P.m->mv[0]=k;}}
  if(in_battle&&P.m&&!P.m->hp&&ta%8==2){u32 z=ta/8*2654435761u>>30;return z==0?K_LEFT:z==1?K_RIGHT:z==2?K_UP:K_DOWN;}
  return ta%8==0?K_A:0;
#endif
  static u8 g;static u32 t,stuck;t++;tstat[3]=t;tstat[4]=sv.map;tstat[5]=PL.x;tstat[6]=PL.y;tstat[2]=g;tstat[9]=in_battle?1:fade?2:ui[((150>>3)*30+15)*8+6]?3:4;
  if(ui[((150>>3)*30+15)*8+6]||in_battle||fade){static u8 ob;if(in_battle&&!ob)tstat[8]++;ob=in_battle;
    if(in_battle&&P.m&&E.m&&P.m->hp&&E.m->hp){int k=best(&P,&E,1);for(int i=1;i<4;i++)if(P.m->mv[i]==k){P.m->mv[i]=P.m->mv[0];P.m->mv[0]=k;}}
    if(in_battle&&P.m&&!P.m->hp&&t%8==2){u32 z=t/8*2654435761u>>30;return z==0?K_LEFT:z==1?K_RIGHT:z==2?K_UP:K_DOWN;}
    return t%8==0?K_A:t%8==4?K_START:0;}
  if(!M||PL.px!=PL.x*16||PL.py!=PL.y*16)return keys&~K_A&~K_START;
  while(g<NG&&has(goals[g].flag)){tstat[16+g]=sv.party[0].lv<<16|sv.np;g++;}
  if(lost){lost=0;tstat[7]++;train=sv.party[0].lv+2;}
#ifdef NATUREL
  {static const u8 at[]={6,8,12,16,24},ty[]={SP_BAVARDEAU,SP_GRIBOU,SP_TOHUBOHU,SP_LOUBROUILLARD,SP_CHAUDRONDE};int L=sv.party[0].lv; // les captures qu'un joueur ferait en route
    if(sv.np&&sv.np<6&&g>=at[sv.np-1])add_mon(mk(ty[sv.np-1],L>3?L-2:3));
    for(int i=1;i<sv.np;i++)if(sv.party[0].lv<sv.party[i].lv&&0){}}
  if(sv.np&&sv.party[0].lv<train){if(sv.party[0].hp*2<mhp(&sv.party[0]))heal_all();int d=wild_dir();if(d>=0)return (1<<(d==0?7:d==1?6:d==2?5:4))|K_B;}
#endif
  if(g>=NG){tstat[10]=0xF1F1F1F1;return 0;}
#ifndef NATUREL
  if(goals[g].lv&&sv.np&&sv.party[0].lv<goals[g].lv){Mon*m=&sv.party[0];tstat[72+g]=m->lv;*m=mk(sv.starter*3+(goals[g].lv>=28?2:goals[g].lv>=14),goals[g].lv);int L=goals[g].lv-2;sv.party[1]=mk(L>=36?SP_CHAUDRONDE:L>=16?SP_ORATEIGLE:SP_BAVARDEAU,L);sv.party[2]=mk(L>=36?SP_LOUBROUILLARD:L>=17?SP_TOHUBOHU:SP_GRIBOU,L);if(L>=36&&sv.np<5){sv.party[3]=mk(SP_KALLIGRAKEN,L);sv.party[4]=mk(SP_MONTAGRAVE,L);sv.np=5;}if(sv.np<3)sv.np=3;}
#endif
  if(sv.np&&sv.party[0].hp*2<mhp(&sv.party[0])){heal_all();tstat[11]++;}
  t_arene=goals[g].fn==ev_champ;int gm=-1,gx=0,gy=0;void(*fn)(void)=goals[g].fn;
  for(int p=0;p<2&&gm<0;p++){if(p)fn=ev_octave; // but hors d'atteinte à pied : prendre le bateau
    for(int m=0;m<NMAP;m++)for(int i=0;i<maps[m].nn;i++){const Npc*n=&maps[m].npc[i];if(n->fn==fn&&npc_on(n)&&(gm!=sv.map)&&(m==sv.map||thop(m)>=0)){gm=m;gx=n->x;gy=n->y;}}}
  if(gm<0){tstat[12]=2000+g;return 0;}
  int d;if(sv.map==gm){for(int i=0;i<M->nn;i++)if(M->npc[i].fn==fn&&en[i+2].on){gx=en[i+2].x;gy=en[i+2].y;}
    d=tpath(gx,gy,1);if(d==4){int f=gy>PL.y?0:gy<PL.y?1:gx<PL.x?2:3;if(PL.dir==f)return t%8==0?K_A:0;return 1<<(f==0?7:f==1?6:f==2?5:4);}}
  else{int h=thop(gm);if(h<0||h>=M->nw){tstat[12]=1000+gm;return 0;}d=tpath(M->warp[h].x,M->warp[h].y,0);if(d==4)d=M->warp[h].kind==2?0:PL.dir;}
  if(d<0){if(++stuck>400){tstat[12]=1;}return 0;}stuck=0;
  return (1<<(d==0?7:d==1?6:d==2?5:4))|K_B;
}
#ifdef __wasm__
__attribute__((export_name("tstat"))) volatile u32*w_ts(void){return tstat;}
#endif
static void test_main(void){ // sauvegarde, accord, Refuge et évolution ; tstat[13] = 31 si tout va bien
  u32 ok=0;memset(&sv,0,sizeof sv);memcpy(sv.name,"TEST",5);sv.money=1234;sv.party[0]=mk(0,14);sv.np=1;save_game();memset(&sv,0,sizeof sv);if(load_game()&&sv.money==1234&&sv.party[0].lv==14)ok|=1;
  sv.money=1;sv.magic=0x4C554532;save_write(&sv,sizeof sv);if(!load_game())ok|=2; // sauvegarde abîmée : refusée
  static SaveV1 o;memset(&o,0,sizeof o);o.magic=0x4C554531;o.np=2;o.nbox=1;o.money=77;o.party[1]=mk(5,30);o.box[0]=mk(9,7);o.flag[FL_L4>>3]|=1<<(FL_L4&7);o.flag[8+(TR_ISIDORE>>3)]|=1<<(TR_ISIDORE&7);o.caught[1]=4;o.sum=checksum(&o,sizeof o);save_write(&o,sizeof o);
  if(load_game()&&sv.money==77&&sv.party[1].lv==30&&sv.box[0].sp==9&&has(FL_L4)&&!has(FL_L3)&&has(TRF(TR_ISIDORE))&&sv.caught[1]==4&&sv.chap==7&&sv.diff==1)ok|=16; // ancienne partie convertie
  memset(&sv,0,sizeof sv);sv.diff=1;sv.party[0]=mk(0,14);sv.np=1;in_battle=1;battle_gfx();Mon w=mk(9,5);w.hp=1;enter(&E,&w,0);enter(&P,&sv.party[0],1);E.x=152;P.x=28;fade=0;int n=0;while(!capture(IT_DIAPOR)&&n<40)n++;
  for(int i=0;i<7;i++)add_mon(w);if(n<40&&sv.np==6&&sv.nbox==2&&sv.caught[1]&2)ok|=4;
  evolve(&sv.party[0]);if(sv.party[0].sp==1)ok|=8;tstat[13]=ok;in_battle=0;hide_spr(0,NSPR);cls();memset(&sv,0,sizeof sv);}
#ifdef ANNEXES
// Tout ce que l'histoire principale ne traverse pas. tstat[14] : étapes réussies (bits), tstat[15] : numéro de l'étape en cours.
u8 t_catch;
static int press(const u16*k){t_scr=k;t_wait=0;return 1;}
static void rich(void){memset(&sv,0,sizeof sv);memcpy(sv.name,"TEST",5);sv.diff=1;for(int f=1;f<FL_LG_T;f++)set(f);sv.flag[FL_FIN3>>3]&=~(1<<(FL_FIN3&7));set(FL_TUTO1);set(FL_TUTO2);set(FL_TUTO3);sv.chap=NCHAP;for(int i=0;i<6;i++){Mon m=mk(i*20+5,100);m.iv=31;m.hp=mhp(&m);sv.party[i]=m;}sv.np=6;memset(sv.vis,255,16);sv.money=9000;}
static int goto_fn(void(*fn)(void),int mon){for(int m=0;m<NMAP;m++)for(int i=0;i<maps[m].nn;i++)if(maps[m].npc[i].fn==fn&&(mon<0||maps[m].npc[i].look==100+mon)){load_map(m,maps[m].npc[i].x,maps[m].npc[i].y+1,1);cur_npc=i+2;fade=0;return 1;}return 0;}
static void annexes(void){
  u32 ok=0;int n=0;
  #define STEP(k,c) do{if(c)ok|=1u<<(k);tstat[14]=ok;tstat[15]=(k)+1;}while(0)
  int t;static const u16 K6[]={K_A,K_A,K_B,0};
#ifndef MOITIE2
  static const u8 L[]={SP_AUBOLE,SP_TEMPTRICE,SP_RACINELLE,SP_LOGOSAURE,SP_OMBLANC,SP_MNMORIA};
  rich();t_catch=1;for(int i=0;i<6;i++)if(goto_fn(ev_legend,L[i])){int h=M->npc[cur_npc-2].hide;ev_legend();if(has(h)&&sv.caught[L[i]>>3]>>(L[i]&7)&1&&!en[cur_npc].on)n++;}STEP(0,n==6&&sv.nbox==6);
  goto_fn(ev_verilumine,-1);ev_verilumine();STEP(1,has(FL_VERI));t_catch=0;
  rich();goto_fn(ev_legend,SP_RACINELLE);ev_legend();STEP(2,!has(FL_LG_R)&&en[cur_npc].on);            // battu sans être accordé : il reste
  n=0;for(int e=1;e<3;e++){rich();sv.end=e;goto_fn(ev_miroir_ami,-1);ev_miroir_ami();n+=has(FL_LG_M)&&sv.nbox==1;}STEP(3,n==2);
  rich();sv.nbox=NBOX;goto_fn(ev_miroir_ami,-1);ev_miroir_ami();STEP(4,!has(FL_LG_M)&&sv.nbox==NBOX);    // Refuge plein : rien n'est perdu
  rich();goto_fn(ev_colombe,-1);memset(sv.caught,0,32);n=0;static const u8 N[]={30,60,100,NSP};for(int i=0;i<4;i++){for(int k=0;k<N[i];k++)sv.caught[k>>3]|=1<<(k&7);ev_colombe();n+=has(FL_DX1+i);}STEP(5,n==4&&sv.item[IT_DIAPOR]==10&&sv.item[IT_INFUS]==20);
  static const u16 K1[]={K_A,K_B,0},K2[]={K_A,K_A,K_B,0},K3[]={K_B,0},K4[]={K_A,K_B,0},K5[]={K_START,K_A,K_A,K_A,K_B,0};
  rich();sv.party[2].hp=1;sv.item[IT_INFUS]=1;press(K1);bag_menu(0,&t);STEP(6,sv.party[2].hp==mhp(&sv.party[2])&&!sv.item[IT_INFUS]);
  rich();sv.item[IT_ENCENS]=2;press(K1);bag_menu(0,&t);STEP(7,sv.encens==200&&sv.item[IT_ENCENS]==1);
  rich();sv.party[0].hp=1;sv.item[IT_SBAUME]=1;press(K2);bag_menu(0,&t);STEP(8,sv.party[0].hp==201);
  rich();sv.party[0].hp=0;sv.item[IT_SOUVENIR]=1;press(K2);bag_menu(0,&t);STEP(9,sv.party[0].hp==mhp(&sv.party[0])/2);
  rich();press(K4);shop();STEP(10,sv.money==9000-items[0].price&&sv.item[0]==1);press(K3);shop();
  rich();press(K5);refuge();STEP(11,sv.np==6&&sv.nbox==0);                                               // déposer puis reprendre
  rich();load_map(MAP_BRUMEVAL,12,10,0);fade=0;t_scr=0;n=travel();STEP(12,n==1&&sv.map==MAP_PORT);
  n=0;for(int i=0;i<NSP;i++){rich();sv.party[0]=mk(i,40);int e=species[i].evo;if(e)evolve(&sv.party[0]);n+=sv.party[0].sp==i+(e!=0)&&sv.party[0].hp<=mhp(&sv.party[0]);}STEP(13,n==NSP);
  rich();in_battle=1;TR=0;battle_gfx();Mon w=mk(24,60);n=0;for(int k=0;k<(int)(sizeof moves/sizeof*moves);k++){w.hp=mhp(&w);sv.party[0].hp=mhp(&sv.party[0])/2;enter(&E,&w,0);enter(&P,&sv.party[0],1);E.x=152;P.x=28;fade=0;refresh();attack(&P,&E,k);attack(&E,&P,k);n+=w.hp<=mhp(&w)&&sv.party[0].hp<=mhp(&sv.party[0]);}in_battle=0;STEP(14,n==(int)(sizeof moves/sizeof*moves));
  n=0;for(int m=0;m<NMAP;m++){rich();load_map(m,maps[m].nw?maps[m].warp[0].tx:12,1,0);fade=0;for(int k=0;k<3;k++)wvs();n+=nen<=18;}STEP(15,n==NMAP);
  n=0;int nt=sizeof trainers/sizeof*trainers;for(int i=0;i<nt;i++){rich();sv.diff=i&1?3:0;load_map(MAP_PORT,18,8,0);for(int k=0;k<6;k++)sv.party[k]=mk(k*20+5,100);int r=fight(&trainers[i],0);n+=r==1||r==0;}STEP(16,n==nt);
  rich();load_map(MAP_PORT,18,8,0);set_heal();for(int k=0;k<6;k++)sv.party[k].hp=0;whiteout();STEP(17,alive()==0&&sv.map==MAP_PORT&&sv.money==9000);
  n=0;for(int k=0;k<5;k++)for(int r=0;r<100;r+=r<38||(r>44&&r<92)?12:1){rich();load_map(MAP_PORT,18,8,0);fade=0;if(r&2)for(int i=0;i<6;i++)sv.party[i]=mk(i*3,15),sv.party[i].hp=3; // triche : jamais de perte
    int it=0,i2=0,l=0,l2=0,h=0,h2=0,c=sv.np+sv.nbox,mo=sv.money;for(int i=0;i<NITEM;i++)it+=sv.item[i];for(int i=0;i<6;i++)l+=sv.party[i].lv,h+=sv.party[i].hp;
    cheat(k,r);for(int i=0;i<NITEM;i++)i2+=sv.item[i];for(int i=0;i<6;i++)l2+=sv.party[i].lv,h2+=sv.party[i].hp;
    int g=(i2>it)+(l2>l)+(sv.np+sv.nbox>c)+(sv.money>mo)+(h2>h);if(i2<it||l2<l||h2<h||sv.np+sv.nbox<c||sv.money<mo||((r<40||r>94)&&r&2&&!g)||in_battle)n++;}
  rich();sv.money=59999;memset(sv.item,99,NITEM);sv.nbox=NBOX;load_map(MAP_PORT,18,8,0);fade=0;for(int k=0;k<5;k++){cheat(k,97);cheat(k,10);}n+=sv.money!=60000||sv.nbox!=NBOX||sv.item[IT_DIAPET]!=99||sv.party[0].lv!=100;STEP(18,!n);
#endif
  (void)t;
#ifndef MOITIE1
  { // club : six victoires puis arrêt ; un second passage avec une équipe trop faible doit perdre sans rien coûter
    rich();goto_fn(ev_club,-1);for(int k=0;k<6;k++)sv.party[k]=mk((int[]){2,5,8,32,35,38}[k],100);sv.diff=0;t_stop=6;ev_club();sv.diff=1;tstat[60]=sv.tour<<16|sv.wins<<8|sv.item[IT_DIAPOR];int a=sv.tour==6&&sv.item[IT_DIAPOR]==3&&sv.wins==6;int mo=sv.money;
    sv.np=1;sv.party[0]=mk(SP_CAILLOCHE,20);sv.party[0].mv[0]=2;for(int i=1;i<4;i++)sv.party[0].mv[i]=255;ev_club();tstat[61]=sv.tour<<16|sv.wins<<8|(sv.money==mo);STEP(19,a&&sv.money==mo&&sv.party[0].hp==mhp(&sv.party[0])&&sv.tour==6);}
  { // annonces : chaque sorte peut être tirée, suivie et payée
    int s=0;for(int i=0;i<200;i++){rich();load_map(MAP_HALTE,5,5,0);fade=0;quest_new();int k=sv.qk,d0=quest_done();if(k==3)sv.party[1]=mk(sv.qa,50);if(k==1)for(int q=0;q<sv.qn;q++)quest_ev(0,0);if(k==2){quest_ev(1,(sv.qa+1)%6);int z=sv.qd;for(int q=0;q<sv.qn;q++)quest_ev(1,sv.qa);if(z)d0=2;}if(k==4)for(int q=0;q<sv.qn+5;q++)quest_ev(2,0);
      if(quest_done()&&(!d0||k==3))s|=1<<k;else{s=0;break;}if(i<4){int m=sv.money;ev_annonces();if(sv.qtot!=1||sv.money<=m){s=0;break;}}}STEP(20,s==30);}
  rich();load_map(MAP_PORT,18,8,0);fade=0;set(TRF(TR_LILA));n=rematch(TR_LILA);STEP(21,n==1&&sv.wins==1);
  rich();load_map(MAP_PORT,18,8,0);fade=0;sv.wins=50;memset(sv.caught,255,32);memset(sv.iris,1,32);medals();{int a=count_bits(sv.med,NMED);medals();STEP(22,a>14&&a==count_bits(sv.med,NMED)&&!(sv.med[2]>>5&1));}
  { // sauvegardes : auto seulement après une première fois ; partie de version 2 relue ; suite abîmée refusée
    rich();load_map(MAP_PORT,18,8,0);sv.opt=0;save_game();rich();load_map(MAP_PORT,18,8,0);sv.magic=0;sv.money=7;autosave();load_game();int a=sv.money==9000;sv.money=8;sv.opt=OPT_NOAUTO;autosave();load_game();a+=sv.money==9000;sv.money=8;autosave();load_game();a+=sv.money==8&&sv.x==18;
    sv.opt=77;sv.steps=99;sv.magic=0x4C554532;sv.sum=checksum(&sv,SAVE_V2);if(SAVE_V2>__builtin_offsetof(Save,opt)){sv.opt=sv.misc=0;sv.sum=checksum(&sv,SAVE_V2);sv.steps=99;}save_write(&sv,sizeof sv);a+=load_game()&&sv.steps==0&&sv.opt==0&&sv.money==8&&sv.np==6;STEP(23,a==4);}
  rich();sv.nbox=0;for(int i=0;i<5;i++)sv.box[sv.nbox++]=mk(40-i*7,10+i);t_box=3;press(K6+1);refuge();{int a=1;for(int i=1;i<5;i++)a&=sv.box[i-1].sp<=sv.box[i].sp;t_box=4;press(K6+1);refuge();t_box=0;STEP(24,a&&sv.nbox==4&&sv.box[0].sp==19);}
  { // irisé : couleurs, sauvegarde dans le Carnet, évolution
    rich();Mon m=mk(0,20);m.iris=1;add_mon(m);int a=sv.iris[0]&1;sv.party[0]=m;evolve(&sv.party[0]);a+=(sv.iris[0]>>1&1)+sv.party[0].iris;for(int i=0;i<NSP;i++){int d=0;for(int k=3;k<16;k++)d+=iris_pal[i*16+k]!=mon_pal[i*16+k];if(d<8)a=0;}STEP(25,a==3);}
  { // une journée complète sur chaque carte : heure, météo, fenêtres
    n=0;for(int m=0;m<NMAP;m++){rich();load_map(m,maps[m].nw?maps[m].warp[0].tx:12,1,0);fade=0;u16 d=pal[40];int nuit=0;for(int h=0;h<1200;h+=100){sv.time=h;frame=(frame|63)+1;wvs();nuit+=pal[40]!=d;}n+=outside()?nuit>=4:nuit==0;}STEP(26,n==NMAP);}
#endif
  tstat[10]=0xF1F1F1F1;for(;;)vs();
}
#endif
#ifdef VITRINE
static void vitrine(void){ // montre chaque menu ; les touches viennent du script
  memset(&sv,0,sizeof sv);memcpy(sv.name,"ALEX",5);memset(sv.seen,255,32);memset(sv.caught,255,32);sv.money=54321;sv.chap=NCHAP;sv.diff=1;for(int f=1;f<82;f++)set(f);for(int i=0;i<NITEM;i++)sv.item[i]=i+3;memset(sv.vis,255,16);
  for(int i=0;i<6;i++)add_mon(mk(30+i*21,60+i*7));for(int i=0;i<40;i++)add_mon(mk(i*4,20+i));sv.party[1].hp=9;fade=0;int t;load_map(MAP_ENCRIER,12,12,0);
#if VITRINE==3
  memset(sv.iris,85,32);sv.party[2].iris=1;sv.box[3].iris=1;sv.steps=6000;sv.wins=77;medals();medal_menu();options();dex();refuge();summary(&sv.party[2]);cls();sv.qk=0;world_gfx();draw_world();load_map(MAP_HALTE,9,4,1);fade=0;draw_world();ev_annonces();load_map(MAP_TOUR1,12,8,1);fade=0;draw_world();ev_club();
#endif
#if VITRINE==2
  { // une vue toutes les 60 images : heures, météo, combats
    static const struct{u8 m,x,y;u16 h;}V[]={{MAP_PORT,18,10,0},{MAP_PORT,18,10,640},{MAP_PORT,18,10,800},{MAP_BRUMEVAL,12,10,800},{MAP_SOINDRE,10,10,0},{MAP_MARAIS,10,10,250},{MAP_BOIS,10,10,0},{MAP_JARDIN,10,10,0},{MAP_BRAISES,10,10,0},{MAP_DUNES,12,10,0}};
    for(int i=0;i<10;i++){sv.time=V[i].h;load_map(V[i].m,V[i].x,V[i].y,0);fade=0;for(int k=0;k<60;k++)wvs();}
    in_battle=1;for(int i=0;i<10;i++){sv.time=i==9?800:0;load_map(i==9?MAP_PORT:i&1?MAP_CRETE:MAP_SENTIER,5,5,0);cls();battle_gfx();Mon w=mk(i*13+2,50);w.iris=i&1;enter(&E,&w,0);enter(&P,&sv.party[i%6],1);E.x=152;P.x=28;hud();box(0,112,240,48);if(i==8){shine(&E);bvs(12);}else{fx(i&1?&E:&P,i&1?&P:&E,i%7,i>5);}while(frame%60)bvs(1);}
    in_battle=0;for(;;)vs();
  }
#endif
  draw_world();claude_hint();cheat(4,41);cheat(1,41);shop();bag_menu(0,&t);dex();refuge();story_log();medal_menu();options();world_gfx();draw_world();pick_diff();summary(&sv.party[2]);cls();for(;;){int d=0;(void)d;go(MAP_ARENE);wait(60);go(MAP_PALIM);wait(60);}
}
#endif
