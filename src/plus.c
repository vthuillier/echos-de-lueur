// À côté de l'histoire : médailles, petites annonces, club de duels, options, sauvegarde automatique.
static int count_bits(const u8*p,int n){int c=0;for(int i=0;i<n;i++)c+=p[i>>3]>>(i&7)&1;return c;}
static int top_lv(void){int l=1;for(int i=0;i<sv.np;i++)if(sv.party[i].lv>l)l=sv.party[i].lv;return l;}
// Rien n'est écrit tant que le joueur n'a pas sauvegardé une première fois lui-même.
static void autosave(void){if(!sv.magic||sv.opt&OPT_NOAUTO)return;sv.x=PL.x;sv.y=PL.y;sv.dir=PL.dir;save_game();}

// ---- médailles
typedef struct{const char*name,*how;}Medal;
static const Medal MED[]={{"Premier pas","Choisir un partenaire."},{"Quatre Lueurs","Réunir les quatre Lueurs."},{"Phare rallumé","Finir l'acte I."},{"Les noms rendus","Finir l'acte II."},{"Champion","Gagner aux Quatre Vents."},{"Dernière page","Battre Claude."},
 {"Dix amis","Accorder 10 espèces."},{"Bonne oreille","Accorder 50 espèces."},{"Cent voix","Accorder 100 espèces."},{"Carnet complet","Accorder toutes les espèces."},{"Coup de chance","Accorder un Écho irisé."},{"Arc-en-ciel","Accorder 5 espèces irisées."},
 {"Ça pousse","Voir une évolution."},{"Bien entraîné","Gagner 50 combats."},{"Vieux loup","Gagner 300 combats."},{"Bonnes chaussures","Faire 5000 pas."},{"Partout chez soi","Visiter toutes les cartes."},{"Bas de laine","Avoir 20000 lumens."},
 {"À mi-chemin","Un Écho au niveau 50."},{"Au sommet","Un Écho au niveau 100."},{"Habitué du club","10 victoires de suite au club."},{"Légende du club","25 victoires de suite au club."},{"Coup de main","Réussir une petite annonce."},{"Voisin modèle","Réussir 10 petites annonces."},
 {"Mauvaise influence","Faire tricher Claude 10 fois."},{"Oiseau de nuit","Accorder un Écho la nuit."},{"Six raretés","Accorder les 6 Échos rares."}};
#define NMED (int)(sizeof MED/sizeof*MED)
static int medal_ok(int i){
  static const u8 L[]={SP_AUBOLE,SP_TEMPTRICE,SP_RACINELLE,SP_LOGOSAURE,SP_OMBLANC,SP_MNMORIA};int c=count_bits(sv.caught,NSP),ir=count_bits(sv.iris,NSP),n=0;
  switch(i){case 0:return has(FL_STARTER);case 1:return has(FL_L4);case 2:return has(FL_FIN);case 3:return has(FL_FIN2);case 4:return has(FL_CHAMP);case 5:return has(FL_FIN3);
    case 6:return c>=10;case 7:return c>=50;case 8:return c>=100;case 9:return c==NSP;case 10:return ir>0;case 11:return ir>4;case 12:return sv.evos>0;case 13:return sv.wins>=50;case 14:return sv.wins>=300;case 15:return sv.steps>=5000;
    case 16:return count_bits(sv.vis,NMAP)==NMAP;case 17:return sv.money>=20000;case 18:return top_lv()>=50;case 19:return top_lv()>=100;case 20:return sv.tour>=10;case 21:return sv.tour>=25;case 22:return sv.qtot>0;case 23:return sv.qtot>=10;case 24:return sv.cheats>=10;case 25:return sv.misc&MISC_NUIT;
    default:for(int k=0;k<6;k++)n+=sv.caught[L[k]>>3]>>(L[k]&7)&1;return n==6;}
}
static void medals(void){
  int n=0,k=0;for(int i=0;i<NMED;i++)if(!(sv.med[i>>3]>>(i&7)&1)&&medal_ok(i)){sv.med[i>>3]|=1<<(i&7);n++;k=i;}
  if(!n)return;sfx(S_GET);say(n==1?fmt("Médaille gagnée : %s !",MED[k].name):fmt("%d médailles gagnées ! Elles sont dans START, Médailles.",n));
}
static void medal_menu(void){int c=0;for(;;){int t=c>6?c-6:0;menu_bg("Médailles");textr(232,2,fmt("%d/%d",count_bits(sv.med,NMED),NMED),WHITE);box(6,22,228,108);
    for(int j=0;j<7&&t+j<NMED;j++){int i=t+j,g=sv.med[i>>3]>>(i&7)&1,y=27+j*14;if(i==c)rect(12,y,216,14,AMBER);rect(17,y+3,8,8,g?YELLOW:LIGHT);rect(19,y+5,4,4,g?AMBER:GRAY);text(32,y,MED[i].name,i==c?WHITE:g?INK:GRAY);}
    text(10,140,MED[c].how,LIGHT);do vs();while(!kdown);sfx(S_MOVE);if(kdown&K_UP)c=(c+NMED-1)%NMED;if(kdown&K_DOWN)c=(c+1)%NMED;if(kdown&(K_A|K_B)){cls();return;}}}

// ---- options : chaque bit vaut 0 au réglage d'origine
static void options(void){
  static const char*const N[]={"Texte","Animations de combat","Sauvegarde auto","Marche","Musique"},*const V[]={"normal","rapide","oui","non","oui","non","à pied","en courant","oui","non"};
  static const char*const H[]={"Vitesse des dialogues et des combats.","Sans elles, les combats vont plus vite.","À chaque porte, duel gagné ou capture. Active après ta première sauvegarde.","En courant, B fait marcher.","Les bruitages restent."};
  int c=0;for(;;){menu_bg("Options");box(6,22,228,84);for(int i=0;i<5;i++){int y=29+i*14;if(i==c)rect(12,y,216,14,AMBER);text(18,y,N[i],i==c?WHITE:INK);textr(222,y,V[i*2+(sv.opt>>i&1)],i==c?WHITE:TEAL);}
    wrap(10,112,220,H[c],LIGHT,12);text(10,143,"A : changer   B : retour",LIGHT);do vs();while(!kdown);sfx(S_MOVE);if(kdown&K_UP)c=(c+4)%5;if(kdown&K_DOWN)c=(c+1)%5;if(kdown&K_B){cls();return;}
    if(kdown&(K_A|K_LEFT|K_RIGHT)){sv.opt^=1<<c;if(c==4)for(int i=0;i<4;i++)note(i,0,0,0);}}
}

// ---- petites annonces, sur le livre de chaque Halte
// qk : 0 aucune, 1 combats, 2 accorder une humeur, 3 amener une espèce, 4 marcher (dizaines de pas) ; qa : humeur ou espèce
static void quest_ev(int k,int a){if(sv.qd<sv.qn&&((k==0&&sv.qk==1)||(k==1&&sv.qk==2&&a==sv.qa)||(k==2&&sv.qk==4)))sv.qd++;}
static int quest_done(void){if(sv.qk==3){for(int i=0;i<sv.np;i++)if(sv.party[i].sp==sv.qa)return 1;return 0;}return sv.qd>=sv.qn;}
static const char*quest_text(void){
  switch(sv.qk){case 1:return fmt("Gagner %d combats (%d/%d).",sv.qn,sv.qd,sv.qn);case 2:return fmt("Accorder %d Échos d'humeur %s (%d/%d).",sv.qn,type_name[sv.qa],sv.qd,sv.qn);case 3:return fmt("Amener %s dans ton équipe.",species[sv.qa].name);default:return fmt("Marcher %d pas (%d/%d).",sv.qn*10,sv.qd*10,sv.qn*10);}
}
static void quest_new(void){
  sv.qd=0;sv.qk=1+rnd(4);sv.qa=0;sv.qn=sv.qk==1?6+rnd(5):sv.qk==2?2:sv.qk==4?40+rnd(41):1;
  if(sv.qk>=2&&sv.qk<=3){ // seulement ce qu'on trouve dans une zone déjà visitée
    int n=0;for(int m=0;m<NMAP;m++)if(sv.vis[m>>3]>>(m&7)&1)for(const Wild*w=maps[m].wild;w->w;w++)if(!rnd(++n))sv.qa=w->sp;
    if(!n){sv.qk=1;sv.qn=5;}else if(sv.qk==2)sv.qa=species[sv.qa].type;}
}
static void ev_annonces(void){
  if(!sv.np){say("Un cahier de petites annonces. Il faudrait déjà un partenaire.");return;}
  if(sv.qk){
    if(quest_done()){int l=top_lv(),q=200+l*25;static const u8 P[]={IT_DIAPOR,IT_GBAUME,IT_BOUFFEE,IT_SOUVENIR,IT_ENCENS};sfx(S_GET);say(fmt("Annonce réussie : %s",quest_text()));sv.qk=0;sv.qtot++;add_money(q);int r=l>40&&!rnd(3)?IT_DIAPET:P[rnd(5)];add_item(r,2);chk=1;
      say("Au dos, quelqu'un a écrit : merci, vraiment.");}
    else{static const char*const O[]={"Je continue","Changer d'annonce"};if(ask(fmt("Ton annonce : %s",quest_text()),O,2)!=1)return;}
  }else say("Le cahier des petites annonces. Chacun y écrit ce dont il a besoin.");
  static const char*const O[]={"J'accepte","Une autre","Pas maintenant"};
  for(;;){quest_new();int r=ask(quest_text(),O,3);if(r==1)continue;if(r==2)sv.qk=0;else say("CLAUDE|Je note. Demande-moi « Où aller ? » pour savoir où tu en es.");return;}
}

// ---- le club des anciens Reflets, dans la Tour Miroir : des duels à la suite, sans fin
static int grown(int sp,int lv){while(species[sp].evo&&lv>=species[sp].evo)sp++;return sp;}
static void club_team(Trainer*t,int n){
  static const char*const N[]={"Margot","Sacha","Ilyes","Nour","Basma","Colin","Yuna","Edgar","Maïa","Tristan","Awa","Loup"},*const B[]={"Isidore","Vérane","Baptiste","Vesper"};static const u8 F[]={3,4,5,6};
  int boss=n%5==0,top=top_lv(),lv=top-4+n/2;if(lv<5)lv=5;if(lv>100)lv=100;int k=rnd(4);
  t->name=boss?B[k]:N[rnd(12)];t->face=boss?F[k]:7;t->pre=t->post="";t->money=40+n*15>600?600:40+n*15;t->n=n<3?2:n<6?3:n<11?4:n<16?5:6;
  for(int i=0;i<t->n;i++){int sp;do sp=rnd(NSP);while(species[sp].rate<=45||(sp&&species[sp-1].evo));int l=lv-(i<t->n-1?rnd(3):0);if(l<5)l=5;t->team[i].sp=grown(sp,l);t->team[i].lv=l;}
}
static void ev_club(void){
  static const char*const O[]={"J'en suis","Comment ça marche ?","Non merci"},*const Q[]={"Duel suivant","Je m'arrête là"};
  say("REFLET|Avant, on répétait ce que disait Miroir. On s'ennuyait. Maintenant on se bat, et on se dit la vérité après. C'est notre club !");
  for(;;){int r=ask(fmt("REFLET|Ton record : %d de suite. Tu entres ?",sv.tour),O,3);if(r==2)return;if(r==0)break;
    say("REFLET|Des duels à la suite, réglés sur ton meilleur Écho. Chaque victoire rend le suivant un peu plus dur. On soigne ton équipe tous les trois duels.");say("REFLET|Tous les cinq duels, un visage connu, et un cadeau si tu gagnes. Perdre ne coûte rien, et tu peux t'arrêter quand tu veux.");}
  heal_all();for(int n=1;;n++){static Trainer t;club_team(&t,n);
    int r=fight(&t,0);world_gfx();sync_npcs();play(M->song);draw_world();fade_to(0);
    if(!r){heal_all();say(fmt("REFLET|Aïe ! %d de suite, c'est noté. Ton équipe est soignée. Franchement ? Tu as bien joué.",n-1));return;}
    if(n>sv.tour)sv.tour=n;
    if(n%5==0){static const u8 G[]={IT_DIAPOR,IT_SBAUME,IT_DIAPET,IT_INFUS};int g=n/5-1;say(fmt("REFLET|%d de suite ! Ça mérite quelque chose.",n));add_item(G[g>3?3:g],3);}
    if(n%3==0){heal_all();sfx(S_HEAL);say("REFLET|Pause ! Tout le monde est soigné.");}
    if(ask(fmt("REFLET|%d de suite. On continue ?",n),Q,2)==1){heal_all();say("REFLET|Sage. On garde ta place au chaud.");return;}
  }
}
// ---- revanche contre un dresseur déjà battu, à la hauteur de l'équipe
static int rematch(int id){
  if(!has(FL_FIN)||!yes("Demander une revanche ?"))return 0;
  static Trainer r;r=trainers[id];int d=top_lv()-2,m=1;for(int i=0;i<r.n;i++)if(r.team[i].lv>m)m=r.team[i].lv;d-=m;if(d<0)d=0;
  for(int i=0;i<r.n;i++){r.team[i].lv+=d;if(r.team[i].sp!=255)r.team[i].sp=grown(r.team[i].sp,r.team[i].lv);}r.money=r.money/2+d*4;if(r.money>1500)r.money=1500;
  if(duel_t(&r))say(fmt("%s|Encore perdu ! Mais de moins loin, non ?",r.name));return 1;
}
