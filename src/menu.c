// Menus : équipe, sac, carnet, boutique, refuge.
static int count_bits(const u8*p,int n);
static void menu_bg(const char*t){hide_spr(0,NSPR);ui_pal();rect(0,0,240,160,DARK);rect(0,0,240,17,AMBER);rect(0,17,240,1,INK);text(8,2,t,WHITE);}
static void icon(int i,const Mon*m,int x,int y){load_obj(512+i*16,mon_icon+m->sp*128,128);memcpy(pal+256+i*16,mpal(m->sp,m->iris),32);put_spr(i,x,y,512+i*16,2,i,0);}
static void summary(Mon*m){
  menu_bg(species[m->sp].name);textr(232,2,fmt("Niveau %d",m->lv),WHITE);rect(8,24,68,68,INK);rect(9,25,66,66,NIGHT);load_obj(448,mon_front+m->sp*512,512);memcpy(pal+256+15*16,mpal(m->sp,m->iris),32);put_spr(0,10,26,448,3,15,0);if(m->iris)star(68,28);cry(m->sp);
  int t=species[m->sp].type;rect(8,96,68,13,tcol[t]);textc(42,96,type_name[t],INK);box(82,22,154,56);text(90,26,"PV",RED);bar(110,31,70,m->hp,mhp(m));textr(230,26,fmt("%d/%d",m->hp,mhp(m)),INK);
  text(90,38,fmt("Attaque %d",stat(m,1)),INK);text(164,38,fmt("D\351fense %d",stat(m,2)),INK);text(90,50,fmt("Vitesse %d",stat(m,3)),INK);text(90,62,fmt("Exp. %d/%d",m->xp,need(m->lv)),GRAY);
  box(82,80,154,78);for(int i=0;i<4;i++)if(m->mv[i]!=255){const Move*v=&moves[m->mv[i]];rect(89,87+i*17,5,9,tcol[v->type]);text(98,85+i*17,v->name,INK);textr(230,85+i*17,v->pow?fmt("%d / S%d",v->pow,v->cost):fmt("S%d",v->cost),GRAY);}
  wrap(8,114,70,m->iris?"Iris\351 ! Tr\350s rare.":m->hp?"S : co\373t en Souffle":"Il a besoin de repos.",LIGHT,12);
  do vs();while(!(kdown&(K_A|K_B)));spr[0].on=0;
}
static void party_draw(int c,int sel){
  menu_bg("\311quipe");
  for(int i=0;i<sv.np;i++){Mon*m=&sv.party[i];int x=4+(i&1)*118,y=21+(i>>1)*40;rect(x,y,114,38,INK);rect(x+1,y+1,112,36,i==c?AMBER:i==sel?TEAL:CREAM);if(i==c)rect(x+3,y+3,108,32,CREAM);icon(i,m,x+2,y+3);text(x+37,y+4,species[m->sp].name,INK);text(x+37,y+15,fmt("N.%d",m->lv),GRAY);textr(x+109,y+15,fmt("%d/%d",m->hp,mhp(m)),m->hp?INK:RED);bar(x+38,y+29,68,m->hp,mhp(m));}
}
// mode 0 consultation, 1 changer en combat, 2 remplacement forcé, 3 choisir une cible
static int party_menu(int mode){
  int c=0,sel=-1;
  for(;;){party_draw(c,sel);text(8,145,mode==3?"Sur qui ?":sel>=0?"\311changer avec qui ?":"A : choisir   B : retour",LIGHT);do vs();while(!kdown);sfx(S_MOVE);
    if(kdown&K_LEFT&&c)c--;if(kdown&K_RIGHT&&c+1<sv.np)c++;if(kdown&K_UP&&c>1)c-=2;if(kdown&K_DOWN&&c+2<sv.np)c+=2;
    if(kdown&K_B){if(sel>=0){sel=-1;continue;}if(mode==2){sfx(S_NO);continue;}hide_spr(0,NSPR);cls();return -1;}
    if(kdown&K_A){Mon*m=&sv.party[c];
      if(mode==3){hide_spr(0,NSPR);cls();return c;}
      if(sel>=0){Mon t=*m;*m=sv.party[sel];sv.party[sel]=t;sel=-1;continue;}
      static const char*const O[3]={"R\351sum\351","D\351placer","Retour"},*const F[3]={"Au combat !","R\351sum\351","Retour"};
      int r=choose(150,100,86,mode?F:O,3,0,1);
      if(mode){if(r==0){if(m->hp&&m!=P.m){hide_spr(0,NSPR);cls();return c;}sfx(S_NO);}if(r==1)summary(m);}
      else{if(r==0)summary(m);if(r==1)sel=c;}}
  }
}
static int bag_menu(int battle,int*tg){
  int c=0;for(;;){int id[NITEM],n=0;for(int i=0;i<NITEM;i++)if(sv.item[i])id[n++]=i;if(c>=n)c=n?n-1:0;int t0=c>5?c-5:0;
    menu_bg("Sac");textr(232,2,fmt("%d lumens",sv.money),WHITE);box(6,22,228,92);box(6,118,228,38);
    if(!n)text(16,30,"Le sac est vide.",GRAY);for(int j=0;j<6&&t0+j<n;j++){int i=t0+j;if(i==c)rect(12,27+j*14,216,14,AMBER);text(18,27+j*14,items[id[i]].name,i==c?WHITE:INK);textr(222,27+j*14,fmt("x%d",sv.item[id[i]]),i==c?WHITE:INK);}
    if(n)text(16,130,items[id[c]].desc,INK);
    do vs();while(!kdown);sfx(S_MOVE);if(kdown&K_B||!n){cls();return -1;}if(kdown&K_UP&&c)c--;if(kdown&K_DOWN&&c+1<n)c++;
    if(kdown&K_A){int it=id[c];
      if(IS_DIAP(it)){if(battle&&!TR){cls();return it;}sfx(S_NO);rect(12,124,216,26,CREAM);text(16,130,battle?"Cet \311cho a d\351j\340 un partenaire.":"\300 utiliser face \340 un \311cho sauvage.",RED);wait(50);continue;}
      if(it==IT_BOUFFEE){if(battle){cls();return it;}sfx(S_NO);continue;}
      if(it==IT_ENCENS){if(battle){sfx(S_NO);continue;}sv.encens=200;sv.item[it]--;sfx(S_HEAL);continue;}
      if(it==IT_INFUS){int q=0;for(int i=0;i<sv.np;i++)q|=sv.party[i].hp<mhp(&sv.party[i]);if(battle||!q){sfx(S_NO);continue;}heal_all();sv.item[it]--;sfx(S_HEAL);continue;}
      int k=party_menu(3);if(k<0)continue;Mon*m=&sv.party[k];int mx=mhp(m);
      if((it==IT_SOUVENIR)==(m->hp!=0)||m->hp==mx){sfx(S_NO);continue;}
      int h=it==IT_SOUVENIR?mx/2:m->hp+(it==IT_BAUME?30:it==IT_GBAUME?90:200);m->hp=h>mx?mx:h;sfx(S_HEAL);*tg=k;if(battle){cls();return it;}sv.item[it]--;}
  }
}
// Où trouver une espèce : cartes sauvages, sinon l'espèce dont elle évolue
static const char*where(int sp){
  static char b[200];char*o=b;const char*last="";int n=0;
  for(int m=0;m<NMAP&&n<4;m++)for(const Wild*w=maps[m].wild;w->w;w++)if(w->sp==sp){const char*s=maps[m].name;int c=0;while(s[c]&&s[c]!=',')c++;int same_=1;for(int q=0;q<c;q++)if(s[q]!=last[q]){same_=0;break;}if(same_&&c)break;if(n++){*o++=',';*o++=' ';}for(int q=0;q<c;q++)*o++=s[q];last=s;break;}
  *o=0;if(n)return b;if(sp&&species[sp-1].evo)return fmt("\311volution de %s, niveau %d.",species[sp-1].name,species[sp-1].evo);return "Rencontre unique. Claude a peut-\352tre une piste.";
}
static void dex(void){int c=0,pg=0;for(;;){
    menu_bg("Carnet");textr(232,2,fmt("Vus %d   Accord\351s %d",count_bits(sv.seen,NSP),count_bits(sv.caught,NSP)),WHITE);box(4,21,92,136);int t=c-4;if(t>NSP-9)t=NSP-9;if(t<0)t=0;
    for(int i=0;i<9;i++){int k=t+i,v=sv.seen[k>>3]>>(k&7)&1;if(k==c)rect(9,26+i*14,82,14,AMBER);text(13,26+i*14,v?species[k].name:"- - -",k==c?WHITE:v?INK:GRAY);if(sv.caught[k>>3]>>(k&7)&1)rect(84,31+i*14,4,4,GREEN);}
    int ir=sv.iris[c>>3]>>(c&7)&1;if(pg==2&&!ir)pg=0;
    spr[0].on=0;if(sv.seen[c>>3]>>(c&7)&1){rect(134,22,68,68,INK);rect(135,23,66,66,NIGHT);load_obj(448,mon_front+c*512,512);memcpy(pal+256+15*16,mpal(c,pg==2),32);put_spr(0,136,24,448,3,15,0);int ty=species[c].type;rect(204,24,34,13,tcol[ty]);textc(221,24,type_name[ty],INK);if(ir)star(218,42);
      text(206,64,"A :",LIGHT);text(206,76,pg==0?"lieux":pg==1&&ir?"iris\351":"notes",LIGHT);
      if(pg==1)wrap(102,94,134,where(c),YELLOW,12);else if(sv.caught[c>>3]>>(c&7)&1)wrap(102,94,134,species[c].desc,WHITE,12);else text(102,96,"Accorde-le pour en savoir plus.",LIGHT);}
    do vs();while(!kdown);if(kdown&K_A&&sv.seen[c>>3]>>(c&7)&1){pg=(pg+1)%(ir?3:2);cry(c);continue;}sfx(S_MOVE);if(kdown&K_UP)c=(c+NSP-1)%NSP;if(kdown&K_DOWN)c=(c+1)%NSP;if(kdown&K_LEFT)c=c>9?c-9:0;if(kdown&K_RIGHT)c=c+9<NSP?c+9:NSP-1;if(kdown&K_B){spr[0].on=0;cls();return;}}}
static void shop(void){int c=0,N=has(FL_FIN)?NITEM:IT_DIAPET;for(;;){int t=c>5?c-5:0;
    menu_bg("March\351");textr(232,2,fmt("%d lumens",sv.money),WHITE);box(6,22,228,92);box(6,118,228,38);
    for(int j=0;j<6&&t+j<N;j++){int i=t+j;if(i==c)rect(12,27+j*14,216,14,AMBER);text(18,27+j*14,fmt("%s  (x%d)",items[i].name,sv.item[i]),i==c?WHITE:INK);textr(222,27+j*14,fmt("%d",items[i].price),i==c?WHITE:INK);}
    text(16,123,items[c].desc,INK);text(16,137,"A : acheter   B : partir",GRAY);
    do vs();while(!kdown);sfx(S_MOVE);if(kdown&K_B){cls();return;}if(kdown&K_UP)c=(c+N-1)%N;if(kdown&K_DOWN)c=(c+1)%N;
    if(kdown&K_A){if(sv.money>=items[c].price&&sv.item[c]<99){sv.money-=items[c].price;sv.item[c]++;sfx(S_GET);}else sfx(S_NO);}}}
static void box_del(int c){for(int i=c;i<sv.nbox-1;i++)sv.box[i]=sv.box[i+1];sv.nbox--;}
static void refuge(void){int c=0;for(;;){if(c>=sv.nbox)c=sv.nbox?sv.nbox-1:0;
    menu_bg("Refuge");textr(232,2,fmt("%d/%d",sv.nbox,NBOX),WHITE);box(6,22,152,116);if(!sv.nbox)wrap(16,30,130,"Personne ne t'attend ici.",GRAY,13);
    int t=c>7?c-7:0;for(int i=0;i<8&&t+i<sv.nbox;i++){Mon*m=&sv.box[t+i];if(t+i==c)rect(12,26+i*13,140,13,AMBER);text(18,26+i*13,species[m->sp].name,t+i==c?WHITE:INK);if(m->iris)star(104,30+i*13);textr(146,26+i*13,fmt("N.%d",m->lv),t+i==c?WHITE:INK);}
    if(sv.nbox){Mon*m=&sv.box[c];int ty=species[m->sp].type;rect(164,24,68,68,INK);rect(165,25,66,66,NIGHT);load_obj(448,mon_front+m->sp*512,512);memcpy(pal+256+15*16,mpal(m->sp,m->iris),32);put_spr(0,166,26,448,3,15,0);rect(164,98,68,14,tcol[ty]);textc(198,98,type_name[ty],INK);}
    text(8,143,"A : choisir   START : d\351poser   B : retour",LIGHT);do vs();while(!kdown);sfx(S_MOVE);spr[0].on=0;if(kdown&K_B){cls();return;}
    if(kdown&K_UP&&c)c--;if(kdown&K_DOWN&&c+1<sv.nbox)c++;if(kdown&K_LEFT)c=c>8?c-8:0;if(kdown&K_RIGHT&&sv.nbox)c=c+8<sv.nbox?c+8:sv.nbox-1;
    if(kdown&K_START){if(sv.np>1&&sv.nbox<NBOX){int k=party_menu(3);if(k>=0){sv.party[k].hp=mhp(&sv.party[k]);sv.box[sv.nbox++]=sv.party[k];for(int i=k;i<sv.np-1;i++)sv.party[i]=sv.party[i+1];sv.np--;}}else sfx(S_NO);}
    else if(kdown&K_A&&sv.nbox){static const char*const O[]={"Prendre","R\351sum\351","Trier","Rel\342cher"},*const S[]={"Le garder","Le rel\342cher"};int r=choose(150,76,84,O,4,0,1);
      if(r==0){if(sv.np<6){sv.party[sv.np++]=sv.box[c];box_del(c);}else{int k=party_menu(3);if(k>=0){Mon a=sv.party[k];a.hp=mhp(&a);sv.party[k]=sv.box[c];sv.box[c]=a;}}}
      if(r==1)summary(&sv.box[c]);
      if(r==2)for(int i=1;i<sv.nbox;i++){Mon m=sv.box[i];int k=i;while(k&&(sv.box[k-1].sp>m.sp||(sv.box[k-1].sp==m.sp&&sv.box[k-1].lv<m.lv))){sv.box[k]=sv.box[k-1];k--;}sv.box[k]=m;}
      if(r==3){box(6,118,140,38);text(14,123,fmt("%s partira",species[sv.box[c].sp].name),INK);text(14,136,"pour toujours.",RED);if(choose(150,100,84,S,2,0,1)==1){box_del(c);sfx(S_LOW);}}}}}
static u32 checksum(const void*v,u32 n){u32 s=0x4C554555;const u8*p=v;for(u32 i=8;i<n;i++)s=(s<<5|s>>27)^p[i];return s;}
static void save_game(void){sv.magic=0x4C554533;sv.sum=checksum(&sv,sizeof sv);save_write(&sv,sizeof sv);}
static int load_v1(void){ // convertit une partie de la première version
  static SaveV1 o;save_read(&o,sizeof o);if(o.magic!=0x4C554531||o.sum!=checksum(&o,sizeof o)||o.np>6||o.nbox>30)return 0;
  memset(&sv,0,sizeof sv);sv.time=o.time;memcpy(sv.name,o.name,10);sv.map=o.map;sv.x=o.x;sv.y=o.y;sv.dir=o.dir;sv.rmap=o.rmap;sv.rx=o.rx;sv.ry=o.ry;sv.hmap=o.hmap;sv.hx=o.hx;sv.hy=o.hy;memcpy(sv.hr,o.hr,3);
  sv.starter=o.starter;sv.np=o.np;sv.nbox=o.nbox;memcpy(sv.item,o.item,6);sv.money=o.money;sv.end=o.end;sv.diff=1;
  memcpy(sv.flag,o.flag,8);memcpy(sv.flag+16,o.flag+8,8);memcpy(sv.seen,o.seen,4);memcpy(sv.caught,o.caught,4);memcpy(sv.party,o.party,sizeof o.party);memcpy(sv.box,o.box,sizeof o.box);
  for(int i=0;i<NCHAP;i++)if(chaps[i].flag&&has(chaps[i].flag))sv.chap=i;
  return 1;
}
static int load_game(void){save_read(&sv,sizeof sv);if(sv.magic==0x4C554533&&sv.sum==checksum(&sv,sizeof sv))return 1;
  if(sv.magic==0x4C554532&&sv.sum==checksum(&sv,SAVE_V2)){memset(&sv.opt,0,(u8*)(&sv+1)-&sv.opt);return 1;} // version 2 : la suite n'existait pas
  if(load_v1())return 1;memset(&sv,0,sizeof sv);return 0;}
