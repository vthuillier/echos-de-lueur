// Échos : statistiques, combats, capture, progression.
// Difficulté : 0 Balade, 1 Aventure, 2 Défi, 3 Tempête
static int foe_lv(int lv,int boss){int d=sv.diff;if(d>1&&lv<10)return lv;lv+=d==0?-(lv/8):d==1?0:d==2?lv/14+boss:lv/9+1+boss;return lv<2?2:lv>100?100:lv;}
#define IS_DIAP(i) ((i)<=IT_DIAPOR||(i)==IT_DIAPET)
static int mhp(const Mon*m){return (2*species[m->sp].base[0]+m->iv)*m->lv/100+m->lv+10;}
static int stat(const Mon*m,int k){return (2*species[m->sp].base[k]+m->iv)*m->lv/100+5;}
static int need(int lv){return 4*lv*lv/5+6*lv;}
static void see(int s,int got){sv.seen[s>>3]|=1<<(s&7);if(got)sv.caught[s>>3]|=1<<(s&7);}
static Mon mk(int sp,int lv){
  Mon m={0};m.sp=sp;m.lv=lv;m.iv=8+rnd(20);int n=0;memset(m.mv,255,4);
  for(const u8*l=species[sp].learn;l[0]&&l[0]<=lv;l+=2){if(n<4)m.mv[n++]=l[1];else{int k=0;for(int i=1;i<4;i++)if(moves[m.mv[i]].pow&&moves[m.mv[i]].pow<moves[m.mv[k]].pow)k=i;m.mv[k]=l[1];}}
  m.hp=mhp(&m);return m;
}
static void heal_all(void){for(int i=0;i<sv.np;i++)sv.party[i].hp=mhp(&sv.party[i]);}
static int alive(void){for(int i=0;i<sv.np;i++)if(sv.party[i].hp)return i;return -1;}
static const u16*mpal(int sp,int iris){return (iris?iris_pal:mon_pal)+sp*16;}
static int add_mon(Mon m){see(m.sp,1);if(m.iris)sv.iris[m.sp>>3]|=1<<(m.sp&7);if(sv.np<6){sv.party[sv.np++]=m;return 1;}if(sv.nbox<NBOX){m.hp=mhp(&m);sv.box[sv.nbox++]=m;return 2;}return 0;}
// Roue des types : chacun domine les deux suivants. x2 de l'efficacité : 3 fort, 2 neutre, 1 faible
static int eff(int a,int d){if(a==6||d==6)return 2;int k=(d-a+6)%6;return k==1||k==2?3:k==4||k==5?1:2;}
typedef struct{Mon*m;s8 at,df;u8 br,trou,usu,tile,pal,back;s16 x,y;int show;}Side;
static u16 tint(u16 c);static Side P,E;static const Trainer*TR;static u8 shk,used[6];
static void mon_load(Side*s,int back,int slot){s->back=back;s->tile=slot;load_obj(320+slot*64,(back?mon_back:mon_front)+s->m->sp*512,512);memcpy(pal+256+slot*16,mpal(s->m->sp,s->m->iris),32);}
static void bar(int x,int y,int w,int v,int m){int f=v*w/m;if(v&&!f)f=1;rect(x-1,y-1,w+2,5,INK);rect(x,y,w,3,GRAY);rect(x,y,f,3,v*2>m?GREEN:v*4>m?YELLOW:RED);}
static void star(int x,int y){rect(x+2,y,1,5,VIOLET);rect(x,y+2,5,1,VIOLET);rect(x+1,y+1,3,3,PINK);}
static void hud(void){
  Mon*m=E.m;box(4,6,112,32);text(11,9,species[m->sp].name,INK);textr(110,9,fmt("N.%d",m->lv),INK);bar(34,24,74,E.show,mhp(m));text(11,20,"PV",RED);rect(12,31,97,2,LIGHT);rect(12,31,97*E.br/10,2,TEAL);
  if(sv.caught[m->sp>>3]>>(m->sp&7)&1&&!TR)rect(118,8,4,4,AMBER);if(m->iris)star(118,16);
  m=P.m;box(124,74,114,37);text(131,77,species[m->sp].name,INK);if(m->iris)star(196,81);textr(232,77,fmt("N.%d",m->lv),INK);bar(154,90,74,P.show,mhp(m));text(131,86,"PV",RED);textr(229,94,fmt("%d/%d",P.show,mhp(m)),INK);
  for(int i=0;i<10;i++)rect(131+i*5,98,4,4,i<P.br?TEAL:LIGHT);rect(131,105,97,2,LIGHT);rect(131,105,97*m->xp/need(m->lv),2,BLUE);
  if(E.trou)text(100,40,"troubl\351",VIOLET);else if(E.usu)text(100,40,"us\351",RED);
  if(P.trou)text(126,63,"troubl\351",VIOLET);else if(P.usu)text(126,63,"us\351",RED);
}
static void draw_sides(void){
  int j=shk?((frame&2)?3:-3):0;
  put_spr(4,E.x+(shk==1?j:0),E.y+((frame>>5)&1),320+E.tile*64,3,E.tile,1);put_spr(5,P.x+(shk==2?j:0),P.y,320+P.tile*64,3,P.tile,1);
}
static void bvs(int n){while(n--){draw_sides();vs();}}
static void msg(const char*s){s=fmt(s);box(0,112,240,48);int x=10,y=118;while(*s){const char*e=s;int W=0;while(*e&&*e!=' ')W+=cw(*e++);if(x+W>230){x=10;y+=15;}while(s<e){x+=chr(x,y,*s++,INK);if((!(keys&(K_A|K_B))||(frame&1))&&(!(sv.opt&OPT_FAST)||!((e-s)&3)))bvs(1);}if(*s==' ')x+=chr(x,y,*s++,INK);}
  for(int i=sv.opt&OPT_FAST?14:0;i<34&&!(i>5&&kdown&(K_A|K_B));i++)bvs(1);}
static void slide_hp(Side*s){while(s->show!=s->m->hp){int d=s->m->hp-s->show;s->show+=d>0?(d>20?2:1):(d<-20?-2:-1);int m=mhp(s->m);if(s->back){bar(154,90,74,s->show,m);rect(182,94,50,11,CREAM);textr(229,94,fmt("%d/%d",s->show,m),INK);}else bar(34,24,74,s->show,m);bvs(1);}}
static void refresh(void){cls();hud();box(0,112,240,48);}
// Petites images de 8x8 : flocon, goutte, feuille, luciole, étoile, grain de sable
#define PART 640
static void part_gfx(void){static const u32 G[6][8]={{0,0x00020000,0x00222000,0x00020000},{0x00300000,0x00300000,0x00030000,0x00030000,0x00003000},{0,0x00440000,0x00544000,0x00054400,0x00005000},{0,0x00600000,0x06760000,0x00600000},{0x00080000,0x00080000,0x00888000,0x88828888,0x00888000,0x00080000,0x00080000},{0,0,0x00009900}};
  static const u16 C[16]={0,0,0x7FFF,0x7F54,0x1E9F,0x0D7A,0x3BFF,0x7FFF,0x7E9F,0x5FBF};static u32 t[32];for(int i=0;i<6;i++){memset(t,0,sizeof t);memcpy(t,G[i],32);load_obj(PART+i*4,t,32);}memcpy(pal+256+14*16,C,32);}
static void battle_gfx(void){
  load_bg(bbg_tiles,sizeof bbg_tiles/4);memset(bgm,0,sizeof bgm);for(int y=0;y<32;y++)for(int x=0;x<32;x++)bgm[0][y*32+x]=bbg_map[(y<20?y:y<26?19:0)*30+(x<30?x:x==30?29:0)]; // bords répétés : le décor peut trembler
  for(int i=0;i<16;i++)pal[i]=tint(bbg_pal[maps[sv.map].mood*16+i]);bgx=bgy=0;bg_dirty=1;hide_spr(0,NSPR);ui_pal();
  load_obj(512,type_gfx,sizeof type_gfx/4);for(int i=0;i<7;i++)memcpy(pal+256+(3+i)*16,type_pal+i*16,32);part_gfx();
}
static void enter(Side*s,Mon*m,int back){s->m=m;s->at=s->df=0;s->br=10;s->trou=s->usu=0;s->show=m->hp;mon_load(s,back,back?1:0);s->y=back?48:10;}
static int best(Side*a,Side*d,int smart){
  int b=-1,bs=-1;for(int i=0;i<4;i++){int k=a->m->mv[i];if(k==255||moves[k].cost>a->br)continue;const Move*v=&moves[k];
    int s=v->pow?v->pow*eff(v->type,species[d->m->sp].type)/2*(v->type==species[a->m->sp].type?5:4)/4:(v->ef==EF_HEAL?(a->m->hp*3<mhp(a->m)?120:0):(a->at||a->df||d->trou||d->usu||d->at||d->df)?8:42);
    s+=rnd(smart>1?8:smart?22:70);if(s>bs)bs=s,b=k;}
  return b<0?a->m->mv[0]:b;
}
static void quake(int n){for(int i=0;i<n;i++){bgx=(i&2?3:-3)*(n-i)/n;bgy=(i&1?2:-2)*(n-i)/n;bvs(1);}bgx=bgy=0;}
static int tri(int p,int n){p%=2*n;return p<n?p-n/2:n+n/2-p;}
static void fx(Side*a,Side*d,int t,int big){ // particules de l'attaquant vers la cible ; chaque humeur a sa trajectoire
  if(sv.opt&OPT_NOANIM)return;
  int x0=a->x+24,y0=a->y+24,x1=d->x+24,y1=d->y+22,N=big?10:6;static const s8 CX[8]={0,3,4,3,0,-3,-4,-3},CY[8]={-4,-3,0,3,4,3,0,-3};
  for(int f=0;f<34+N;f++){for(int i=0;i<N;i++){int p=f*2-i*(big?4:6);if(p<0||p>40){spr[8+i].on=0;continue;}int s=0,u=0,c=p<20?p:40-p,X=x0+(x1-x0)*p/40,Y=y0+(y1-y0)*p/40;
      switch(t){
        case 0:s=(i%3-1)*8;break;                                       // Raison : lignes bien rangées
        case 1:s=(int)rnd(21)-10;u=(int)rnd(15)-7;break;                // Chaos : n'importe où
        case 2:s=tri(p+i*4,12)*2;break;                                 // Rêve : une vague
        case 3:X=x1+CX[i&7]*(40-p)/4;Y=y1+CY[i&7]*(40-p)/4;break;       // Silence : un cercle qui se referme
        case 4:s=-c*2+(i&1)*6;break;                                    // Coeur : une grande arche
        case 5:s=(i-N/2)*p/8;break;                                     // Verbe : un cône de mots
        default:s=(i&1?1:-1)*c*(i+1)/4;}
      put_spr(8+i,X+u,Y+s,512+t*4,0,3+t,0);}bvs(1);}
  hide_spr(8,8+N);if(big){sfx(S_HIT);quake(16);}
}
static void shine(Side*s){static const s8 X[6]={6,40,22,2,44,24},Y[6]={8,4,26,38,34,-4};sfx(S_GET);for(int f=0;f<48;f++){for(int i=0;i<6;i++)if((f+i*5)%16<8)put_spr(8+i,s->x+X[i],s->y+Y[i]+4-(f>>4),PART+4*4,0,14,0);else spr[8+i].on=0;bvs(1);}hide_spr(8,14);}
static void attack(Side*a,Side*d,int k){
  const Move*v=&moves[k];const char*n=species[a->m->sp].name,*dn=species[d->m->sp].name;
  if(a->trou){a->trou--;hud();if(rnd(100)<40){msg(fmt("%s est troubl\351 et perd le fil...",n));return;}}
  a->br=a->br>v->cost?a->br-v->cost:0;refresh();msg(fmt("%s utilise %s !",n,v->name));
  int o=a->x;if(!(sv.opt&OPT_NOANIM))for(int i=0;i<8;i++){a->x=o+(a->back?1:-1)*(i<4?i*3:(8-i)*3);bvs(1);}a->x=o;
  if(rnd(100)>=v->acc){sfx(S_NO);msg("Rat\351 !");return;}
  sfx(S_MOVE);if(v->pow||v->ef>=EF_ATKDN)if(v->ef!=EF_HEAL)fx(a,d,v->type,v->pow>=95);
  if(v->pow){
    static const u8 st[9]={2,2,3,3,4,5,6,7,8};int e=eff(v->type,species[d->m->sp].type);
    int at=stat(a->m,1)*st[a->at+4]/4,df=stat(d->m,2)*st[d->df+4]/4;if(df<1)df=1;
    int dm=((2*a->m->lv/5+2)*v->pow*at/df)/42+2;dm=dm*(e==3?3:e==1?1:2)/2;if(e==1)dm+=dm/5;if(v->type==species[a->m->sp].type)dm=dm*5/4;dm=dm*(85+rnd(16))/100;if(d->back&&!sv.diff)dm=dm*3/4;int cr=!rnd(16);if(cr)dm=dm*3/2;if(dm<1)dm=1;
    int h0=d->m->hp;d->m->hp=h0>dm?h0-dm:0;h0-=d->m->hp;sfx(S_HIT);shk=d->back?2:1;fade=-6;bvs(2);fade=0;bvs(14);shk=0;slide_hp(d);
    if(cr)msg("Coup critique !");if(e==3)msg("C'est tr\350s efficace !");if(e==1)msg("Ce n'est pas tr\350s efficace...");
    if(v->ef==EF_DRAIN&&a->m->hp<mhp(a->m)){int x=mhp(a->m),h=a->m->hp+h0/2+1;a->m->hp=h>x?x:h;sfx(S_HEAL);slide_hp(a);msg(fmt("%s puise des forces.",n));}
    if(!d->m->hp)return;
  }
  switch(v->ef){
    case EF_DEFUP:if(a->df<4)a->df++;sfx(S_UP);msg(fmt("La D\351fense de %s monte !",n));break;
    case EF_ATKUP:if(a->at<4)a->at++;sfx(S_UP);msg(fmt("L'Attaque de %s monte !",n));break;
    case EF_ATKDN:if(d->at>-4)d->at--;sfx(S_LOW);msg(fmt("L'Attaque de %s baisse !",dn));break;
    case EF_DEFDN2:if(rnd(3))break;/* fallthrough */
    case EF_DEFDN:if(d->df>-4)d->df--;sfx(S_LOW);msg(fmt("La D\351fense de %s baisse !",dn));break;
    case EF_TROUBLE:if(!d->trou){d->trou=2+rnd(3);sfx(S_LOW);hud();msg(fmt("%s est troubl\351 !",dn));}else msg("Sans effet.");break;
    case EF_USURE:if(!d->usu){d->usu=1;sfx(S_LOW);hud();msg(fmt("La rumeur use %s !",dn));}else msg("Sans effet.");break;
    case EF_SOUFFLE:d->br=d->br>4?d->br-4:0;hud();msg(fmt("%s perd du Souffle !",dn));break;
    case EF_HEAL:{int h=a->m->hp+mhp(a->m)*2/5,x=mhp(a->m);a->m->hp=h>x?x:h;sfx(S_HEAL);slide_hp(a);msg(fmt("%s reprend des forces.",n));}break;
  }
}
static void faint(Side*s){sfx(S_LOW);for(int i=0;i<14;i++){s->y+=6;bvs(1);}s->y=200;msg(fmt("%s n'a plus de forces !",species[s->m->sp].name));}
static void learn(Mon*m,int k){
  for(int i=0;i<4;i++)if(m->mv[i]==k)return;const char*n=species[m->sp].name;
  for(int i=0;i<4;i++)if(m->mv[i]==255){m->mv[i]=k;sfx(S_GET);say(fmt("%s apprend %s !",n,moves[k].name));return;}
  const char*o[5];for(int i=0;i<4;i++)o[i]=moves[m->mv[i]].name;o[4]="Ne pas apprendre";
  int r=ask(fmt("%s peut apprendre %s (puissance %d, Souffle %d). Remplacer quelle capacit\351 ?",n,moves[k].name,moves[k].pow,moves[k].cost),o,5);
  if(r<4){m->mv[r]=k;sfx(S_GET);say(fmt("%s apprend %s !",n,moves[k].name));}
}
static void gain(Mon*m,int xp,int flv){ // un Écho en retard sur son adversaire apprend plus vite
  if(m->lv>=100)return;int g=flv-m->lv;g=g<0?0:g>12?12:g;xp+=xp*g/8;if(!sv.diff)xp+=xp/2;m->xp+=xp;
  while(m->xp>=need(m->lv)&&m->lv<100){m->xp-=need(m->lv);int h=mhp(m);m->lv++;m->hp+=mhp(m)-h;sfx(S_UP);if(m==P.m){P.show=m->hp;}refresh();say(fmt("%s passe au niveau %d !",species[m->sp].name,m->lv));
    for(const u8*l=species[m->sp].learn;l[0];l+=2)if(l[0]==m->lv)learn(m,l[1]);refresh();}
}
static void evolve(Mon*m){
  int a=m->sp,b=a+1;in_battle=1;battle_gfx();cls();play(SONG_PHARE);Side s={0};s.m=m;mon_load(&s,0,0);Mon t=*m;t.sp=b;Side z={0};z.m=&t;mon_load(&z,0,1);
  put_spr(4,88,34,320,3,0,1);say(fmt("Oh ? %s r\351sonne tr\350s fort !",species[a].name));
  for(int i=0;i<90;i++){int f=(i*i/500)&1;put_spr(4,88,34,320+f*64,3,f,1);fade=i>74?-(i-74):0;vs();}
  put_spr(4,88,34,384,3,1,1);sfx(S_GET);while(fade<0){fade++;wait(2);}
  int h=mhp(m);m->sp=b;m->hp+=mhp(m)-h;see(b,1);if(m->iris)sv.iris[b>>3]|=1<<(b&7);sv.evos++;cry(b);say(fmt("%s est devenu %s !",species[a].name,species[b].name));spr[4].on=0;cls();in_battle=0;
}
static void quest_ev(int k,int a);static int is_night(void);static u8 chk; // chk : médailles et sauvegarde à revoir
static int party_menu(int mode);static int bag_menu(int battle,int*target);
static void to_battle(void){battle_gfx();mon_load(&E,0,0);mon_load(&P,1,1);refresh();draw_sides();}
static int t_catch_on(void){
#ifdef ANNEXES
  extern u8 t_catch;return t_catch;
#else
  return 0;
#endif
}
static int capture(int it){int gold=it==IT_DIAPET?4:it==IT_DIAPOR?2:1;
  int mx=mhp(E.m),r=species[E.m->sp].rate*(3*mx-2*E.m->hp)/(3*mx)*gold;if(E.trou||E.usu)r=r*3/2;
  refresh();msg("Le Diapason vibre...");int ok=(int)rnd(255)<r,n=ok?3:rnd(3);
  for(int k=0;k<=n&&k<3;k++){sfx(S_HEAL);for(int i=0;i<34;i++){for(int j=0;j<4;j++){int q=(i+j*8)%34;static const s8 dx[4]={1,-1,1,-1},dy[4]={1,1,-1,-1};put_spr(8+j,E.x+24+dx[j]*q,E.y+24+dy[j]*q*2/3,512+4*(gold>1?1:6),0,3+(gold>1?1:6),0);}bvs(1);}hide_spr(8,12);bvs(8);}
  if(!ok){msg(fmt("%s n'est pas d'accord... pas encore.",species[E.m->sp].name));return 0;}
  sfx(S_GET);msg(fmt("%s s'accorde \340 toi !",species[E.m->sp].name));return 1;
}
// 0 perdu, 1 gagné, 2 fuite, 3 accordé
static int fight(const Trainer*t,Mon*wild){
  static Mon foe[6];int nf=1,fi_=0,res=-1,runs=0;TR=t;in_battle=1;memset(used,0,6);
  if(t){nf=t->n;for(int i=0;i<nf;i++){int sp=t->team[i].sp,l0=t->team[i].lv,lv=foe_lv(l0,t->money>=1600);if(sp==255)sp=((sv.starter+1)%3)*3+(lv>=28?2:lv>=14?1:0);foe[i]=mk(sp,lv);if(l0<15)foe[i].iv=l0<10||sv.diff<2?0:12;else if(sv.diff==3)foe[i].iv=31;foe[i].hp=mhp(&foe[i]);}}else foe[0]=*wild;
  int tonic=t&&sv.diff>=2&&t->face>=0&&t->team[0].lv>9?sv.diff-1:0; // les grands dresseurs soignent leur Écho
  play(t&&(t==&trainers[TR_CLAUDE]||(t>=&trainers[TR_AR1]&&t<=&trainers[TR_AR5]))?SONG_CHAMP:t&&(t->money>=1600||t==&trainers[TR_OMBLANC]||t==&trainers[TR_VESPER]||t==&trainers[TR_MIROIR]||t==&trainers[TR_VERANE]||t==&trainers[TR_ISIDORE]||t==&trainers[TR_BAPTISTE]||t==&trainers[TR_NOE3])?SONG_BOSS:SONG_BATTLE);
  for(int i=0;i<3;i++){fade_to(-14);fade_to(0);}fade_to(16);
  int pi=alive();battle_gfx();cls();enter(&E,&foe[0],0);enter(&P,&sv.party[pi],1);used[pi]=1;see(foe[0].sp,0);E.x=240;P.x=-64;box(0,112,240,48);
  if(t&&t->face>=0){load_obj(448,face_gfx+t->face*512,512);memcpy(pal+256+2*16,face_pal+t->face*16,32);put_spr(4,152,10,448,3,2,1);fade_to(0);in_battle=2;
    static const char*nm;nm=t->name;const char*s=fmt("%s veut se battre !",nm);text(10,118,s,INK);for(int i=0;i<60&&!(i>10&&kdown&K_A);i++)vs();for(int i=0;i<24;i++){spr[4].x+=4;vs();}}
  else fade=0;
  for(int i=0;i<26;i++){E.x=240-(88*i/25);P.x=-64+92*i/25;bvs(1);}hud();cry(E.m->sp);
  msg(t?fmt("%s envoie %s !",t->name,species[E.m->sp].name):fmt("Un %s sauvage appara\356t !",species[E.m->sp].name));if(E.m->iris){shine(&E);msg("Il est iris\351 ! C'est tr\350s, tr\350s rare.");}
  static const char*const M[4]={"Attaque","Sac","\311quipe","Fuir"};int mc=0,vc=0;
  if(!t&&!has(FL_TUTO1)){set(FL_TUTO1);refresh();say("Claude : ton premier Écho sauvage ! Choisis Attaque. Chaque capacité coûte du Souffle, la barre bleue. Il en revient trois points par tour.");say("Claude : à droite de la capacité, je t'écris Fort ou Faible. Fort, c'est moitié plus de dégâts.");}
  if(t&&!has(FL_TUTO2)){set(FL_TUTO2);refresh();say("Claude : un duel ! On ne peut ni fuir, ni accorder l'Écho de quelqu'un d'autre. Vide sa barre de PV, et surveille la tienne.");}
  while(res<0){
    if(t_catch_on()){res=3;break;}
    if(!t&&!has(FL_TUTO3)&&sv.item[IT_DIAP]&&E.m->hp*2<mhp(E.m)){set(FL_TUTO3);refresh();say("Claude : il fatigue. C'est le bon moment ! Ouvre le Sac et choisis Diapason pour lui proposer de venir. Si tu continues d'attaquer, il partira.");}
    int act=-1,mv=0; // choix du joueur
    while(act<0){
      refresh();text(10,118,fmt("Que doit faire"),GRAY);text(10,131,fmt("%s ?",species[P.m->sp].name),INK);box(120,112,120,48);
      for(;;){for(int i=0;i<4;i++){int x=128+(i&1)*56,y=119+(i>>1)*17;rect(x,y,54,14,i==mc?AMBER:CREAM);text(x+4,y,M[i],i==mc?WHITE:INK);}
        do bvs(1);while(!kdown);if(kdown&(K_LEFT|K_RIGHT))mc^=1;if(kdown&(K_UP|K_DOWN))mc^=2;sfx(S_MOVE);if(kdown&K_A)break;}
      if(mc==0){
        for(;;){box(0,112,240,48);for(int i=0;i<4;i++){int k=P.m->mv[i];int x=7+(i&1)*77,y=118+(i>>1)*18;if(i==vc)rect(x-1,y-1,76,16,AMBER);if(k!=255)text(x+2,y,moves[k].name,moves[k].cost>P.br?GRAY:i==vc?WHITE:INK);else text(x+2,y,"-",GRAY);}
          int k=P.m->mv[vc];rect(163,116,1,40,AMBER);if(k!=255){rect(168,117,66,13,tcol[moves[k].type]);textc(201,117,type_name[moves[k].type],INK);text(168,131,fmt("Souffle %d",moves[k].cost),moves[k].cost>P.br?RED:INK);
            int e=eff(moves[k].type,species[E.m->sp].type);if(!moves[k].pow)text(168,143,"Soutien",INK);else{text(168,143,fmt("P. %d",moves[k].pow),INK);if(e!=2)textr(234,143,e==3?"Fort":"Faible",e==3?TEAL:RED);}}
          do bvs(1);while(!kdown);if(kdown&(K_LEFT|K_RIGHT))vc^=1;if(kdown&(K_UP|K_DOWN))vc^=2;sfx(S_MOVE);
          if(kdown&K_B)break;if(kdown&K_A&&k!=255){if(moves[k].cost>P.br&&k!=P.m->mv[0]){sfx(S_NO);continue;}act=0;mv=k;break;}}
      }else if(mc==1&&t&&sv.diff==3){sfx(S_NO);refresh();msg("Mode Tempête : pas de sac pendant un duel !");}
      else if(mc==1){int tg=-1,it=bag_menu(1,&tg);to_battle();if(it>=0){act=1;sv.item[it]--;
          if(IS_DIAP(it)){if(capture(it))res=3;}
          else if(it==IT_BOUFFEE){P.br=10;hud();sfx(S_HEAL);msg("Le Souffle est revenu !");}
          else{P.show=P.m->hp;hud();sfx(S_HEAL);msg(fmt("%s : c'est fait.",items[it].name));}}}
      else if(mc==2){int k=party_menu(1);to_battle();if(k>=0){act=2;refresh();msg(fmt("%s, repose-toi !",species[P.m->sp].name));for(int i=0;i<12;i++){P.x-=8;bvs(1);}enter(&P,&sv.party[k],1);used[k]=1;for(int i=0;i<=12;i++){P.x=-68+8*i;bvs(1);}hud();msg(fmt("\300 toi, %s !",species[P.m->sp].name));}}
      else{if(t){msg("On ne fuit pas un duel !");continue;}act=3;runs++;if(stat(P.m,3)>=stat(E.m,3)||rnd(100)<(u32)(45+runs*25)){sfx(S_DOOR);refresh();msg("Fuite r\351ussie !");res=2;}else{refresh();msg("Impossible de fuir !");}}
    }
    if(res>=0)break;
    int em=best(&E,&P,t?1+(sv.diff>=2&&E.m->lv>9):0),first=act==0&&(stat(P.m,3)>stat(E.m,3)||(stat(P.m,3)==stat(E.m,3)&&rnd(2)));
    if(first)attack(&P,&E,mv);
    if(P.m->hp&&E.m->hp){if(tonic&&E.m->hp*4<mhp(E.m)){tonic--;E.m->hp=mhp(E.m)*3/4;refresh();sfx(S_HEAL);slide_hp(&E);msg(fmt("%s soigne %s !",t->name,species[E.m->sp].name));}else attack(&E,&P,em);}
    if(act==0&&!first&&P.m->hp&&E.m->hp)attack(&P,&E,mv);
    for(int i=0;i<2;i++){Side*s=i?&E:&P;if(s->m->hp&&s->usu&&P.m->hp&&E.m->hp){int d=mhp(s->m)/12+1;s->m->hp=s->m->hp>d?s->m->hp-d:0;refresh();slide_hp(s);msg(fmt("%s s'use un peu...",species[s->m->sp].name));}s->br=s->br>7?10:s->br+3;}
    refresh();
    if(!E.m->hp){faint(&E);int xp=(E.m->lv*(E.m->lv/4+7)*(t?3:2)/2);
      if(P.m->hp){msg(fmt("%s gagne %d points d'exp.",species[P.m->sp].name,xp));}
      for(int i=0;i<sv.np;i++)if(sv.party[i].hp)gain(&sv.party[i],used[i]?xp:xp/2,E.m->lv);
      memset(used,0,6);
      if(++fi_>=nf)res=1;else{enter(&E,&foe[fi_],0);see(foe[fi_].sp,0);E.x=240;refresh();msg(fmt("%s envoie %s !",t->name,species[E.m->sp].name));for(int i=0;i<=22;i++){E.x=240-4*i;bvs(1);}hud();cry(E.m->sp);}
    }
    if(!P.m->hp){faint(&P);if(alive()<0)res=0;else if(res<0){int k;do k=party_menu(2);while(k<0);to_battle();enter(&P,&sv.party[k],1);P.x=28;hud();msg(fmt("\300 toi, %s !",species[P.m->sp].name));}}
    for(int i=0;i<sv.np;i++)if(P.m==&sv.party[i])used[i]=1;
  }
  if(res==1){sv.wins++;quest_ev(0,0);play(SONG_WIN);refresh();if(t){sv.money+=t->money;if(sv.money>60000)sv.money=60000;msg(fmt("Victoire ! Tu re\347ois %d lumens.",t->money));}else msg("Victoire !");}
  if(res==0){refresh();msg("Toute ton \351quipe est \351puis\351e...");}
  fade_to(16);hide_spr(0,NSPR);cls();
  if(res==3){in_battle=1;sv.catches++;quest_ev(1,species[E.m->sp].type);if(is_night())sv.misc|=MISC_NUIT;int k=add_mon(*E.m);battle_gfx();cls();put_spr(4,88,30,320,3,0,1);mon_load(&E,0,0);fade_to(0);say(species[E.m->sp].desc);say(k==1?"Il rejoint ton \351quipe.":k==2?"\311quipe compl\350te : il t'attend au Refuge, \340 la Halte.":"Le Refuge est plein... Il repart en agitant la patte.");fade_to(16);hide_spr(0,NSPR);cls();}
  if(res==1||res==3)for(int i=0;i<sv.np;i++){Mon*m=&sv.party[i];if(m->hp&&species[m->sp].evo&&m->lv>=species[m->sp].evo){fade=0;evolve(m);fade=16;}}
  in_battle=0;song=255;chk=1;return res;
}
