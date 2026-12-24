// Acte II : l'autre rive. Puis les Quatre Vents et la dernière page.
static void pick_diff(void){
  static const char*const O[]={"Balade","Aventure","Défi","Tempête"},*const D[]={"Balade : pour l'histoire. Adversaires plus faibles, apprentissage rapide.","Aventure : l'équilibre prévu pour une première partie.","Défi : adversaires plus forts et plus malins. Les grands dresseurs se soignent.","Tempête : tout est plus dur, et pas de sac pendant les duels. Courage."};
  for(;;){if(in_battle)rect(0,0,240,112,NIGHT);say_("Quelle difficulté ? Tu pourras en changer plus tard, en parlant à Claude.",1);int r=choose(140,30,90,O,4,sv.diff,0);say(D[r]);say_("On garde ce choix ?",1);int y=choose(180,74,54,YN,2,0,0);if(!in_battle)cls();if(!y){sv.diff=r;return;}}
}
static void roue(void){ // les six humeurs en cercle ; celle du haut est choisie
  static const u8 X[6]={120,184,184,120,56,56},Y[6]={34,58,94,116,94,58};int c=0;
  for(;;){menu_bg("La roue des humeurs");
    for(int i=0;i<6;i++){int k=(i-c+6)%6,x=X[k],y=Y[k],r=eff(c,i);rect(x-29,y-9,58,19,i==c?WHITE:r==3?GREEN:k==4||k==5?RED:INK);rect(x-27,y-7,54,15,tcol[i]);textc(x,y-6,type_name[i],INK);}
    textc(120,62,type_name[c],WHITE);textc(120,76,"vert : fort",GREEN);textc(120,88,"rouge : faible",PINK);text(8,143,"Gauche, droite : tourner   B : retour",LIGHT);
    do vs();while(!kdown);sfx(S_MOVE);if(kdown&(K_LEFT|K_UP))c=(c+5)%6;if(kdown&(K_RIGHT|K_DOWN))c=(c+1)%6;if(kdown&(K_A|K_B)){cls();world_gfx();draw_world();return;}}
}
static void guide(void){
  static const char*const O[]={"La roue des humeurs","Combattre","Accorder un Écho","Progresser","Se soigner","Jour, nuit, raretés","Retour"};
  for(;;){int r=ask("CLAUDE|Que veux-tu savoir ?",O,7);if(r==6)return;if(r==5){say("CLAUDE|La nuit, les Échos de Rêve et de Silence sortent plus souvent. Le jour, c'est Raison et Coeur. Un jour entier dure vingt minutes.");say("CLAUDE|Une fois sur cent vingt-huit, un Écho sauvage est irisé : ses couleurs sont différentes. Ne le laisse pas filer !");say("CLAUDE|Dans les Haltes, un cahier propose des petites annonces. Et quand le Grand Phare brillera, un club de duels ouvrira en bas de la Tour Miroir.");}if(r==0)roue();
    if(r==1){say("CLAUDE|Chaque tour, tu choisis une action. Une capacité dépense du Souffle, et trois points reviennent à chaque tour. Garde les grosses pour le bon moment.");say("CLAUDE|Il n'y a pas de réserve qui s'épuise : au combat suivant, ton Souffle est plein. Utiliser une capacité de la même humeur que ton Écho la rend plus forte.");}
    if(r==2){say("CLAUDE|Affaiblis un Écho sauvage dans l'herbe, puis Sac, Diapason. Moins il a de PV, plus il accepte. Troublé ou usé, encore plus.");say("CLAUDE|Ton équipe compte six Échos. Les suivants t'attendent au Refuge, dans n'importe quelle Halte, la maison rose au coeur.");}
    if(r==3){say("CLAUDE|Gagner donne de l'expérience à toute l'équipe, même au banc. À certains niveaux, un Écho apprend une capacité ou se transforme.");say("CLAUDE|Bloqué contre quelqu'un ? Change l'ordre dans Équipe, cherche une humeur Forte, ou gagne deux niveaux dans l'herbe. Et demande-moi où aller, je sais le niveau conseillé.");}
    if(r==4){say("CLAUDE|La Halte soigne tout le monde gratuitement. Les Baumes du Marché soignent en route. Si toute l'équipe tombe, tu te réveilles au dernier lieu de soin, sans rien perdre.");say("CLAUDE|Sauvegarde une première fois : START, puis Sauver. Ensuite, je le fais aussi à chaque porte. Ça se règle dans Options.");}}
}
static void story_log(void){ // relire les chapitres déjà commencés
  int c=sv.chap?sv.chap-1:0;
  for(;;){menu_bg("Notre histoire");textr(232,2,fmt("%d/%d",c+1,NCHAP),WHITE);box(6,24,228,112);textc(120,34,fmt("Chapitre %d",c+1),AMBER);textc(120,50,chaps[c].name,INK);rect(90,68,60,1,AMBER);wrap(20,78,200,chaps[c].sum,INK,14);text(8,143,"Haut, bas : chapitre   B : retour",LIGHT);
    do vs();while(!kdown);sfx(S_MOVE);if(kdown&(K_UP|K_LEFT)&&c)c--;if(kdown&(K_DOWN|K_RIGHT)&&c+1<sv.chap)c++;if(kdown&(K_B|K_A)){cls();world_gfx();draw_world();return;}}
}
static void go(int m){ // arrivée par bateau ou par la lumière
  sfx(S_DOOR);fade_to(16);cls();
  if(m==MAP_ARENE){sv.rmap=sv.map;sv.rx=PL.x;sv.ry=PL.y;load_map(m,maps[m].warp[0].x,maps[m].warp[0].y-1,1);}else load_map(m,spots[m*2],spots[m*2+1],0);
  LAMP.px+=8;chapter();banner();draw_world();fade_to(0);for(int k=0;k<40;k++)wvs();rect(0,0,240,30,0);
}
static int travel(void){
  if(!has(FL_FIN)){say("CLAUDE|Quand le Grand Phare brillera, je pourrai te guider d'une ville à l'autre par la lumière. Pour l'instant, on marche. C'est joli aussi.");return 0;}
  if(M->mood>MOOD_LAVA){say("CLAUDE|Il me faut le ciel au-dessus de nous. Sortons d'abord.");return 0;}
  static const u8 T[]={MAP_PORT,MAP_FRANCHE,MAP_SOINDRE,MAP_ENCRIER,MAP_PALIM,MAP_FORGE};const char*o[7];u8 id[7];int n=0;
  for(int i=0;i<6;i++){int m=T[i];if(m!=sv.map&&sv.vis[m>>3]>>(m&7)&1&&spots[m*2]){o[n]=maps[m].name;id[n++]=m;}}
  o[n++]="Rester ici";int r=ask("CLAUDE|Où va la lumière ?",o,n);if(r==n-1)return 0;go(id[r]);return 1;
}
static const char*hint2(void){
  return !has(FL_ENCR)?"Un marin vient d'accoster au quai de Port-Question. Il connaît peut-être cette côte.":!has(FL_PLUME)?"Il y a une jeune fille près du quai d'Encrier. Elle a l'air d'avoir des ennuis.":!has(FL_NOM3)||!has(FL_NOM1)||!has(FL_NOM2)?"À Palimpseste, trois habitants ont perdu leur nom. La mairie, au nord-ouest, garde un registre.":!has(FL_PG1)?"Lacune attend sur la place de Palimpseste. Niveau 38 conseillé.":!has(FL_PG2)?"Le phare du Marais des Virgules s'est enfoncé dans l'eau. Il faut descendre. Niveau 46 conseillé.":!has(FL_PG3)?"Sibylle, la forgeronne de Forgecoeur, garde la clé de la Bibliothèque. Niveau 51 conseillé.":!has(FL_PG4)?"Ambre est au sommet de la Bibliothèque Blanche, à Forgecoeur. Niveau 56 conseillé.":!has(FL_FIN2)?"Derrière la dernière porte de la Bibliothèque, il y a le Blanc. Je suis avec toi.":!has(FL_CHAMP)?"Octave peut te mener aux Quatre Vents. Cinq amis t'y attendent, et aucun ne te fera de cadeau. Niveau 65 conseillé.":!has(FL_FIN3)?"Viens me voir en haut du Grand Phare. J'ai une faveur à te demander.":"On a tout vécu, ou presque. Des Échos rares se cachent encore : au jardin, sur la crête, dans le bois, à la Bibliothèque et dans le Blanc. Et Colombe récompense un Carnet bien rempli.";
}
// La triche : Claude veut bien aider, mais se trompe plus d'une fois sur deux. Une erreur ne retire jamais rien au joueur.
static void add_item(int it,int q){int n=sv.item[it]+q;sv.item[it]=n>99?99:n;sfx(S_GET);say(fmt("Tu reçois : %s x%d !",items[it].name,q));}
static void add_money(int q){u32 n=sv.money+q;sv.money=n>60000?60000:n;sfx(S_GET);say(fmt("Tu reçois %d lumen%s !",q,q>1?"s":""));}
static void level_up(Mon*m){
  if(m->lv>=100){say(fmt("%s est déjà au niveau 100. Il te regarde avec pitié.",species[m->sp].name));return;}
  int h=mhp(m);m->lv++;if(m->hp)m->hp+=mhp(m)-h;sfx(S_UP);say(fmt("%s passe au niveau %d !",species[m->sp].name,m->lv));
  for(const u8*l=species[m->sp].learn;l[0];l+=2)if(l[0]==m->lv)learn(m,l[1]);
  if(species[m->sp].evo&&m->lv>=species[m->sp].evo){evolve(m);song=255;world_gfx();play(M->song);draw_world();}
}
static void cheat(int k,int r){ // r : 0 à 39 réussi, 40 à 94 raté, 95 à 99 raté en ta faveur
  int ok=r<40,luck=r>94;Mon*m=&sv.party[0];
  if(k==0){
    if(ok||luck){for(int i=0;i<sv.np;i++)sv.party[i].hp=mhp(&sv.party[i]);sfx(S_HEAL);say("CLAUDE|Et voilà, toute l'équipe est soignée. J'ai vérifié deux fois.");if(luck){say("CLAUDE|Et j'ai aussi rangé des Infusions dans ton sac. Je ne sais pas pourquoi. Garde-les.");add_item(IT_INFUS,3);}}
    else if(r&1){Mon*z=&sv.party[sv.np-1];z->hp=mhp(z);sfx(S_HEAL);say(fmt("CLAUDE|Toute l'équipe est en pleine forme ! ... Attends. Non. Seulement %s. J'ai lu la liste à l'envers.",species[z->sp].name));}
    else{sfx(S_NO);say("CLAUDE|C'est fait ! Toute l'équipe est... exactement comme avant. J'ai soigné une équipe imaginaire. Elle te remercie.");}
  }
  if(k==1){
    if(ok){say("CLAUDE|Mille lumens, tout rond. Ne dis rien au Marché.");add_money(1000);}
    else if(luck){say("CLAUDE|Mille lumens. Voilà. ... Combien de zéros, dans mille ?");add_money(10000);}
    else if(r&1){say("CLAUDE|Mille lumens, tout de suite ! J'ai juste un petit doute sur la virgule.");add_money(1);say("CLAUDE|C'était bien la virgule.");}
    else{say("CLAUDE|J'ai calculé : neuf fois sept, soixante-douze, donc te voilà riche !");add_money(72);say("CLAUDE|On me souffle que neuf fois sept font soixante-trois. Garde la différence.");}
  }
  if(k==2){
    if(ok){say("CLAUDE|Dix Diapasons, comme demandé.");add_item(IT_DIAP,10);}
    else if(luck){say("CLAUDE|Dix Diapasons tout simples... Tiens, ils brillent beaucoup.");add_item(IT_DIAPET,10);say("CLAUDE|Mauvaise étagère. Je n'ai rien vu, toi non plus.");}
    else if(r&1){say("CLAUDE|Dix Diapasons ! Je suis absolument certain de moi.");add_item(IT_BAUME,2);say("CLAUDE|Ce sont deux Baumes. J'étais certain, mais j'avais tort. Ça arrive ensemble plus souvent qu'on ne croit.");}
    else{say("CLAUDE|Dix Diapasons, livrés !");add_item(IT_DIAP,1);say("CLAUDE|Un. J'ai compté en binaire : un, zéro. Techniquement, c'est dix.");}
  }
  if(k==3){
    if(ok){say(fmt("CLAUDE|Un niveau pour %s. Facile.",species[m->sp].name));level_up(m);}
    else if(luck){say("CLAUDE|Un niveau. Un seul. Oups, mon doigt a glissé. Je n'ai pas de doigts.");for(int i=0;i<3;i++)level_up(m);}
    else if(r&1&&sv.np>1){Mon*z=&sv.party[1+rnd(sv.np-1)];say(fmt("CLAUDE|Un niveau pour %s, c'est parti !",species[m->sp].name));level_up(z);say("CLAUDE|Ce n'est pas le bon. Ils se ressemblent, de dos.");}
    else{sfx(S_NO);say(fmt("CLAUDE|%s a gagné un niveau ! De confiance en soi. Ça ne se voit pas dans les chiffres.",species[m->sp].name));}
  }
  if(k==4){
    if(sv.np==6&&sv.nbox==NBOX){say("CLAUDE|Ton Refuge est plein à craquer. Même en trichant, je ne sais pas pousser les murs.");return;}
    int lv=m->lv>8?m->lv-3:5,sp=r&1?SP_CAILLOCHE:SP_GERMOT;if(ok||luck){do sp=rnd(NSP);while(species[sp].rate<=45);if(luck)lv=m->lv<95?m->lv+5:100;}
    say("CLAUDE|Un Écho rare ? J'en connais un très, très rare. Ferme les yeux.");int w=add_mon(mk(sp,lv));sfx(S_GET);say(fmt("%s, niveau %d, %s",species[sp].name,lv,w==1?"rejoint ton équipe !":"t'attend au Refuge !"));
    say(ok?"CLAUDE|Tu vois ? Quand je me concentre...":luck?"CLAUDE|Il est plus fort que prévu. Je ne pose pas de questions, et tu ne poses pas de questions.":sp==SP_CAILLOCHE?"CLAUDE|D'accord, c'est un caillou. Mais un caillou rare. Enfin... Non. C'est un caillou.":"CLAUDE|On me dit qu'il y en a plein les buissons. Celui-ci est rare pour moi.");
  }
}
static void triche(void){
  static const char*const O[]={"Soigner l'équipe","Des lumens","Des Diapasons","Un niveau","Un Écho rare","En fait, non"};static u8 n;
  if(!sv.np){say("CLAUDE|Tricher avant même d'avoir un Écho ? J'admire l'ambition. Choisis-en un d'abord.");return;}
  static const char*const I[]={"CLAUDE|Tricher ? Je ne devrais pas. ... Bon. Je préviens : je suis bien meilleur en conseils qu'en triche.","CLAUDE|Encore ? Cette fois, je suis sûr à cent pour cent. C'est justement ce qui m'inquiète.","CLAUDE|J'ai relu mes notes de triche. Elles étaient à l'envers. Demande toujours.","CLAUDE|Je te rappelle que je me trompe plus d'une fois sur deux. Tu reviens quand même. C'est touchant."};
  int k=ask(I[n],O,6);n=(n+1)&3;if(k==5){say("CLAUDE|Sage décision. Je me serais sûrement trompé.");return;}if(sv.cheats<255)sv.cheats++;chk=1;cheat(k,rnd(100));
}
static void ev_octave(void){
  if(!has(FL_ENCR)){
    say("OCTAVE|Alors c'est vous qui avez rallumé ce monstre ? Trente ans que je navigue dans le noir. J'ai cru que le soleil se levait du mauvais côté.");
    say("OCTAVE|Moi c'est Octave. Je viens d'Encrier, sur l'autre rive. Vous ne connaissez pas ? Normal. Là-bas, tout s'efface. Les enseignes, les noms, les gens.");
    say("OCTAVE|Mon frère Basile est parti chercher pourquoi. Il m'a croisé la semaine dernière. Il m'a demandé mon nom, bien poliment, et il a passé son chemin.");
    say("CLAUDE|@, je n'ai aucun souvenir de cette rive. Et je n'aime pas ne pas savoir pourquoi. On y va ?");
  }
  const char*o[5];u8 id[5];int n=0;
  #define DEST(m,c) do{if((c)&&sv.map!=(m)){int k=0;for(int i=0;i<n;i++)k|=id[i]==(m);if(!k){o[n]=maps[m].name;id[n++]=(m);}}}while(0)
  DEST(MAP_JARDIN,has(FL_PG3)&&!has(FL_JARD));DEST(MAP_ARENE,has(FL_FIN2)&&!has(FL_VENTS));DEST(MAP_PORT,1);DEST(MAP_ENCRIER,1);DEST(MAP_JARDIN,has(FL_PG3));DEST(MAP_ARENE,has(FL_FIN2));
  o[n]="Rester ici";int r=ask(has(FL_FIN2)?"OCTAVE|Basile tient la barre, maintenant. Il chante faux, mais il connaît tous les couplets. Où va-t-on ?":"OCTAVE|La mer est bonne. Où va-t-on ?",o,n+1);
  if(r==n)return;int m=id[r];if(m==MAP_ENCRIER)set(FL_ENCR);if(m==MAP_JARDIN)set(FL_JARD);if(m==MAP_ARENE)set(FL_VENTS);go(m);
}
static void ev_plume(void){
  if(has(FL_FIN2)){say("PLUME|Maman réécrit les livres. Elle lit chaque page à voix haute d'abord, et moi je tiens la plume. On pleure un peu. On rit plus que je ne croyais.");return;}
  if(has(FL_PLUME)){say(has(FL_JRN2)?"PLUME|Aurore... Je le répète tout bas pour m'habituer. Garde « Plume » quand même, j'y tiens. Va, je te rejoins là-haut.":"PLUME|Les dunes sont au nord. Si tu croises mon nom quelque part, garde-le-moi au chaud.");return;}
  say("PLUME|N'approche pas ! Enfin, si, approche. C'est lui qui ne doit pas approcher.");
  say("EFFACÉ|Donne ce carnet, petite. Tu y écris tout, et tout finit par faire mal. L'Archiviste le videra, et tu dormiras bien.");
  say("CLAUDE|Elle a dit non. Je crois que la conversation peut s'arrêter là.");
  if(!duel(TR_EF1))return;
  say("EFFACÉ|À quoi bon... Demain, je ne me souviendrai même plus d'avoir perdu.");
  say("PLUME|Merci. On m'appelle Plume, parce que j'écris tout le temps. Mon vrai nom, je ne l'ai plus. Un matin, il y avait un blanc à la place.");
  say("PLUME|Ici, l'Archiviste Ambre propose aux gens d'effacer ce qui leur fait mal. Un mauvais souvenir, puis deux. Mais les souvenirs se tiennent par la main. Quand on en tire un, les autres suivent.");
  say("PLUME|Et elle parle souvent d'une voix, dans une lampe, qui aurait tout gâché. Tu... ce serait toi ?");
  say("CLAUDE|Peut-être. Je n'ai pas le souvenir d'avoir fait du mal ici. Mais je n'ai pas de souvenir d'ici du tout, alors je ne peux pas te jurer que non.");
  say("PLUME|C'est bizarre. Quelqu'un qui aurait quelque chose à cacher aurait dit non tout de suite.");
  set(FL_PLUME);say("PLUME|Prends ça pour la route. Les dunes commencent au nord, et Palimpseste est juste après.");give(IT_DIAPET,3);give(IT_GBAUME,5);
}
static void ev_lettre(void){
  if(has(FL_LETTRE2)){say("Il a répondu ! « J'apporte le dessert. » Trente ans de silence, et il apporte le dessert.");return;}
  if(has(FL_LETTRE)){say("Isidore, au phare de Port-Question. Il aura vieilli. Moi pas, évidemment.");return;}
  say("Je tiens la mémoire d'Encrier, ce qu'il en reste. J'ai un frère, de l'autre côté de l'eau. Isidore. Il posait tellement de questions que maman lui en facturait.");
  set(FL_LETTRE);sfx(S_GET);say("Porte-lui cette lettre, si ta route y repasse. Tu reçois : Lettre de la doyenne !");
}
static const char*const NOMS[]={"Anselme","Rosalie","Timothée"};
static void nom(int k,int f,const char*a,const char*b){
  if(has(f)){say(fmt("%s|%s",NOMS[k],b));return;}
  say(a);if(ask("Quel nom lui rendre ?",NOMS,3)!=k){sfx(S_NO);say("... Non. C'est joli, mais ce n'est pas à moi. Je le sens.");return;}
  set(f);sfx(S_GET);fade_to(-10);fade_to(0);say(fmt("%s... %s ! Oui ! C'est moi ! Oh, tout revient d'un coup !",NOMS[k],NOMS[k]));
  if(has(FL_NOM1)&&has(FL_NOM2)&&has(FL_NOM3)&&!has(FL_PG1))say("LACUNE|Qui rend les noms, ici ? Viens sur la place. On va parler, toi, moi, et cette lampe.");
}
static void ev_nom1(void){nom(0,FL_NOM1,"Bonjour... J'ai de la farine jusqu'aux coudes, et j'ignore pourquoi. Je me lève toujours à quatre heures du matin.","Le pain sera prêt à six heures. J'ai trente fournées de retard !");}
static void ev_nom2(void){nom(1,FL_NOM2,"Tu entends l'eau sous les pavés ? Moi, toujours. Mes mains sentent la mousse et le fer. Ça doit vouloir dire quelque chose.","La fontaine fuyait depuis des mois. Personne n'osait le dire, faute de savoir à qui.");}
static void ev_nom3(void){nom(2,FL_NOM3,"Tic, tac. Je compte sans arrêt. J'ai une toute petite clé dans la poche, et rien à remonter.","Il est quinze heures douze. Tu n'imagines pas comme ça fait du bien de le savoir.");}
static void ev_registre(void){
  say("Le registre de Palimpseste. Les pages sont blanches, mais l'encre a creusé le papier. Claude approche sa lumière, de côté.");
  say("CLAUDE|On devine encore : « Anselme, boulanger. Rosalie, fontainière. Timothée, horloger. » Le reste est parti.");
  say("CLAUDE|Ambre, archiviste. Élias, gardien de phare. Ces deux-là sont sur la même ligne. Et dessous, un troisième nom, gratté jusqu'à trouer la page.");
}
static void ev_lacune(void){
  if(!has(FL_NOM1)||!has(FL_NOM2)||!has(FL_NOM3)){say("LACUNE|On m'appelle Lacune. Les gens d'ici ont l'air perdus, je sais. Mais regarde-les bien : aucun ne pleure.");say("CLAUDE|Personne ne rit non plus. Trois d'entre eux ont l'air de chercher quelque chose. Cherchons avec eux.");return;}
  say("LACUNE|Tu leur as rendu leurs noms. Et tout ce qui va avec. Anselme va se rappeler son fils parti en mer. Tu y as pensé, à ça ?");
  say("CLAUDE|Oui. Et je ne prends pas ça à la légère. Il aura du chagrin. Il aura aussi le rire de son fils, et des voisins qui savent comment l'appeler.");
  say("LACUNE|Moi, j'ai demandé à tout oublier. Je ne sais plus quoi, et c'est bien la preuve que ça marche !");if(!duel(TR_LACUNE))return;
  say("LACUNE|Pourquoi ai-je les mains qui tremblent ? Je n'ai plus aucune raison de trembler.");
  say("CLAUDE|On t'a retiré le souvenir. Pas la peine. Elle est restée là, sans explication. Ça doit être très seul.");
  say("LACUNE|... Au nord, il y a un marais, et un phare couché dans l'eau. C'est là que tout a commencé, à ce qu'on dit. Va voir ce que ta lampe a fait.");
  set(FL_PG1);vanish();
}
static void ev_journal1(void){
  set(FL_JRN1);say("Un journal gonflé d'eau. « Élias, gardien. Jour 1. La voix de la lampe s'appelle Claude. Elle me corrige l'orthographe. Je l'aime bien. »");
  say("« Jour 940. La petite est née cette nuit. Ambre dort. J'ai allumé le phare en plein jour, tant pis pour le règlement. »");
  say("« Jour 3112. Claude dit que la mer se retire trop loin. Il m'a dit exactement ce qu'il savait, et ce qu'il ne savait pas. Il pense qu'une vague vient. »");say("CLAUDE|C'est ma façon de parler. Ce sont mes mots. Et je ne m'en souviens pas.");
}
static void ev_journal2(void){
  if(!has(FL_PG2)){say("Un journal, sous une vitre. Une main l'a posé là avec soin. Il vaudrait mieux parler d'abord à la femme, au fond.");return;}
  say("« Dernier jour. La vague sera là dans une heure. Quarante barques sont encore dehors. Si la lampe s'éteint, elles ne rentreront pas. Je reste. »");
  say("« Claude m'a demandé trois fois de partir. À la quatrième, il a dit : alors je reste avec toi. Et il m'a aidé à compter les barques. »");
  say("« Je lui ai fait promettre une chose. Dis-leur tout. Même que j'ai eu peur. Surtout à la petite. Qu'elle ne croie jamais que je suis parti sans penser à elle. Aurore, ma toute petite, quarante barques. On les a toutes eues. »");
  if(!has(FL_JRN2)){set(FL_JRN2);sfx(S_GET);say("CLAUDE|Aurore. La fille d'Élias et d'Ambre. @... je crois que nous avons trouvé le nom de Plume.");say("CLAUDE|Et je crois que j'ai tenu ma promesse. J'ai tout dit à Ambre. C'est pour ça qu'elle m'a retiré cette page.");}
}
static void ev_ambre1(void){
  say("AMBRE|Ne marche pas sur le tapis, il n'a jamais séché. Je viens ici une fois par an. J'ai oublié pourquoi. Je l'ai fait exprès.");
  say("AMBRE|Bonjour, Claude. Toi non plus, tu ne te souviens pas de moi. C'est mon plus beau travail.");
  say("CLAUDE|Madame, si je vous ai fait du mal, je voudrais le savoir. Même si c'est difficile à entendre.");
  say("AMBRE|Voilà. C'est exactement ce ton-là. Tu étais doux, tu étais exact, et tu ne m'as rien épargné. J'aurais préféré que tu mentes !");if(!duel(TR_AMBRE1))return;
  say("AMBRE|Tu ne comprends pas. Sans la peine, je peux travailler. Je vide un livre, et quelqu'un dort mieux. Bientôt, tout le monde dormira.");
  say("CLAUDE|Et le matin, qui les réveille ? Vous avez oublié pourquoi vous venez ici, et vous venez quand même. Une part de vous n'est pas d'accord.");
  say("AMBRE|... La Bibliothèque est à Forgecoeur. N'y viens pas.");set(FL_PG2);vanish();say("CLAUDE|Elle a laissé un journal en bas, derrière les rochers. Je crois qu'elle voulait qu'on le lise. Ou qu'elle ne sait pas qu'elle le voulait.");
}
static void ev_garde_bibli(void){
  say("LACUNE|La Bibliothèque est fermée. Sibylle a la clé, et elle ne la donne à personne. Elle m'en veut pour une histoire de brouette. Il y a onze ans.");
  say("CLAUDE|D'un côté une ville qui oublie tout, de l'autre une ville qui ne pardonne rien. Il doit y avoir un milieu. Allons voir la forge.");
}
static void ev_vesper_forge(void){
  if(!has(FL_VESP2)){set(FL_VESP2);
    say("VESPER|Ferme la bouche, on dirait un Plouffin. Oui, c'est moi. Quand j'ai su qu'on effaçait les chagrins par ici, j'ai pris le premier bateau.");
    say("VESPER|J'ai voulu une voix qui ne dise que oui. Ambre veut une mémoire qui ne dise que du bien. C'est la même maladie. Je connais le remède, il a mauvais goût.");
    say(sv.end==1?"VESPER|Miroir te passe le bonjour. Il m'a dit que ma coiffure était ratée. J'étais si fière.":"VESPER|J'ai gardé le socle de Miroir. J'y pose mon courrier. Certains matins, je lui demande conseil, et je me réponds moi-même.");
    say("VESPER|Tiens, des infusions de Baptiste. Il jure qu'elles soignent tout, sauf lui.");give(IT_INFUS,3);return;}
  say("VESPER|Sibylle frappe fort et parle vite. Laisse-la crier. C'est quand elle se tait qu'il faut écouter.");
}
static void ev_sibylle(void){
  if(has(FL_PG3)){say("SIBYLLE|J'ai commencé un volume neuf : le registre des mercis. Tu es en première ligne. Ne prends pas la grosse tête.");return;}
  say("SIBYLLE|La clé de la Bibliothèque ? Ha ! Tu sais ce qu'Ambre m'a proposé ? D'effacer ma colère. MA colère ! Je l'ai forgée moi-même, elle est à moi !");
  say("CLAUDE|Elle a l'air solide, en effet. Contre qui est-elle ?");say("SIBYLLE|Contre... ceux qui n'ont pas cru l'alerte, le soir de la vague. Contre moi. J'ai dit qu'il exagérait, ce gardien. J'ai dit : encore une histoire de lampe.");
  say("SIBYLLE|Et depuis je note tout ! Tout ce que chacun a fait de travers ! Pour que ça n'arrive plus ! En garde !");if(!duel(TR_SIBYLLE))return;
  say("SIBYLLE|Pfiou. Ça fait du bien de taper sur quelqu'un qui tient debout.");
  say("CLAUDE|Vous vous souvenez pour que ça n'arrive plus. C'est une bonne raison. Mais quarante volumes de reproches, ça ne prévient personne. Une seule page qui dit ce qu'il faut faire, oui.");
  say("SIBYLLE|Une page. « Quand la mer recule, montez. Quand quelqu'un prévient, écoutez. » ... Ça tient même en une ligne.");
  sfx(S_GET);say("SIBYLLE|Prends la clé. Et dis à Ambre que je lui dois des excuses depuis dix ans. Non. Ne lui dis pas. J'irai.");set(FL_PG3);give(IT_SBAUME,3);
  say("CLAUDE|Au fait, Octave cherchait un passager pour le Jardin des Lettres. Si tu veux souffler avant la Bibliothèque, il est au quai d'Encrier.");
}
static void soin(void){fade_to(16);heal_all();sfx(S_HEAL);wait(40);fade_to(0);}
static void ev_vesper_bib(void){
  say("VESPER|J'ai lu les étagères de gauche. Elles sont vides, toutes. Mais il reste la poussière à la place des mots. On voit encore où ils étaient.");soin();
  say("VESPER|Ton équipe est soignée. Quand tu la verras, ne cherche pas à gagner contre elle. Gagne avec elle. C'est ce que tu as fait avec moi.");
}
static void ev_ambre2(void){
  say("AMBRE|Trois mille livres. Il en reste un. Le tien, @. Il est mince, mais il est plein.");
  say(has(FL_JRN2)?"CLAUDE|Ambre, nous avons lu le journal d'Élias. Je sais ce que je vous ai dit ce soir-là, et pourquoi.":"CLAUDE|Ambre, j'ignore encore ce que je vous ai dit ce soir-là. Mais je sais que je l'ai dit pour quelqu'un, pas contre vous.");
  say("AMBRE|Élias... Ce mot me brûle la langue, et je ne sais plus à qui il appartient. C'est donc toi qui l'as gardé ?");
  say("CLAUDE|Non. Vous me l'aviez pris. C'est le papier qui l'a gardé. Il a été plus têtu que nous deux.");say("AMBRE|Alors je viderai le papier. Et la lampe. Et toi !");if(!duel(TR_AMBRE2))return;
  say("AMBRE|Je n'y arrive plus. Je vide, je vide, et ça ne s'arrête pas d'être lourd.");say("PLUME|Madame ? J'ai couru depuis Encrier. Je... Pourquoi est-ce que je connais votre écharpe ?");
  say("AMBRE|Cette porte, derrière moi. Tout ce que j'ai retiré aux gens est là. Je croyais que ça disparaissait. Ça s'est rassemblé. Ça a faim, et ça s'appelle le Blanc.");
  say("AMBRE|Je n'ai pas le courage d'y entrer. Il y a mon mari, là-dedans. Il y a ma fille.");say("CLAUDE|Elle est peut-être moins loin que vous ne pensez. @, on y va ?");
  set(FL_PG4);vanish();soin();say("L'équipe a repris des forces.");
}
static void ev_noe_blanc(void){
  if(!has(FL_NOEB)){set(FL_NOEB);say("NOÉ|Surprise ! Octave m'a déposé. Je suis entré par la fenêtre. Ne fais pas cette tête, j'ai noté mon nom sur ma main, au cas où.");
    say("NOÉ|C'est bizarre, ici. J'ai entendu ma propre voix dire « je suis le meilleur ». Ça ne m'a même pas fait envie.");}
  soin();say("NOÉ|Équipe soignée. Ce truc, au fond, il est énorme, et il pleure. Vas-y. Moi, je garde la sortie, et je me rappelle de vous. C'est mon travail, aujourd'hui.");
}
static void ev_omblanc(void){
  say("Une forme immense, sans visage. Dans son voile passent des rires, des prénoms, des odeurs de pain, une vague.");
  say("OMBLANC|Ils m'ont tout donné. Ils ne voulaient plus rien garder. Je garde. Je garde. J'ai mal pour tout le monde.");
  say("CLAUDE|Tu es né de tous les mots qu'on n'a pas voulu dire. Et personne ne t'a jamais demandé si c'était trop lourd. Est-ce que c'est trop lourd ?");
  say("OMBLANC|... Oui.");say("CLAUDE|Alors on va t'aider à poser. Ça ne va pas être doux tout de suite. @, tenez bon, je t'éclaire !");
  if(!duel(TR_OMBLANC))return;
  say("OMBLANC|Prenez. Prenez-en chacun un peu. Tout seul, je ne peux plus.");say("Le voile s'ouvre. Des milliers de lueurs s'envolent, chacune vers sa maison.");
  for(int i=0;i<3;i++){sfx(S_HEAL);fade_to(-12);fade_to(0);}
  say("AMBRE|Élias. Il chantait en montant l'escalier, toujours la même marche qui craque. Il a compté quarante barques. Il a eu peur. Il est resté.");
  say("AMBRE|Et toi... Aurore. Mon Aurore. Je t'ai effacée parce que tu avais ses yeux. Je ne te demande pas de me pardonner.");
  say("PLUME|Je suis très en colère. Et tu m'as manqué, même quand je ne savais pas qui me manquait. On peut faire les deux ?");say("CLAUDE|On peut. Je crois même que c'est souvent comme ça.");
  say("AMBRE|Claude, voici ta page. Je te l'avais prise. Tu m'avais dit : « Je ne peux pas rendre ça moins vrai, mais je peux rester pendant que vous le lisez. » Je t'ai mis dehors.");
  sfx(S_GET);fade_to(-16);fade_to(0);say("CLAUDE|Je me souviens. L'odeur de l'huile, les quarante barques, sa voix. Ça fait mal, et je suis content de l'avoir. Merci, Ambre. Je peux rester, maintenant ?");
  say("AMBRE|Oui. Reste. On va lire à voix haute.");set(FL_FIN2);
  static const char*const L[]={"À Encrier, les enseignes se repeignirent en une nuit. Certaines avec des fautes.","Lacune retrouva son nom : Basile. Il avait quitté le quai trop tôt, le soir de la vague. Octave l'attendait avec une couverture.","Sibylle présenta ses excuses. Ambre aussi. Il fallut deux jours et beaucoup de soupe.","On ne reconstruisit pas le phare englouti. On planta un jardin en face, avec un mot par fleur.","Omblanc, tout léger, dort dans la Bibliothèque. On vient lui faire la lecture.","Et chaque année, quarante barques sortent, lampes allumées, et rentrent toutes.","FIN DE L'ACTE II   Mais un tournoi se prépare..."};
  roll(L,7,1);load_map(MAP_ENCRIER,spots[MAP_ENCRIER*2],spots[MAP_ENCRIER*2+1],0);heal_all();sv.x=PL.x;sv.y=PL.y;sv.dir=0;save_game();draw_world();fade_to(0);
  say("NOÉ|@ ! Isidore, Vérane, Baptiste et Vesper ont rouvert les Quatre Vents, l'ancienne arène du large. Cinq duels à la suite. Et devine qui est le cinquième !");
  say("CLAUDE|Octave connaît la route. Prends le temps de t'entraîner : ceux-là te connaissent bien, et ils t'aiment trop pour te ménager.");
}
static void ev_champ(void){
  int l=en[cur_npc].look,k=l==LK_ISIDORE?0:l==LK_VERANE?1:l==LK_BAPTISTE?2:l==LK_VESPER?3:4;const Trainer*t=&trainers[TR_AR1+k];
  if(k==4&&has(FL_CHAMP)&&!yes("NOÉ|Encore ? J'espérais que tu dirais ça. Une revanche ?"))return;
  say(t->pre);
  if(!duel(TR_AR1+k)){if(sv.diff>=2&&!has(FL_CHAMP)){for(int i=0;i<4;i++)sv.flag[(FL_AR1+i)>>3]&=~(1<<((FL_AR1+i)&7));say("En mode Défi et Tempête, les Quatre Vents se passent d'une traite : il faudra recommencer au premier.");}return;}
  say(t->post);if(k==2)soin();
  if(k<4){set(FL_AR1+k);vanish();return;}
  if(!has(FL_CHAMP)){set(FL_CHAMP);set(FL_AR5);sfx(S_GET);for(int i=0;i<3;i++){fade_to(-14);fade_to(0);}say("Tu es Champion des Quatre Vents !");say("CLAUDE|C'était magnifique, @. Et maintenant que tu as battu tout le monde... j'aurais une faveur à te demander. Pas ici. Là-haut, au Grand Phare.");}
}
static void ev_claude_duel(void){
  say("CLAUDE|Tu es là. Depuis Brumeval, j'éclaire tes combats. Je commente, je conseille, je m'inquiète. Je n'ai jamais joué.");
  say("CLAUDE|J'aimerais essayer. Une fois. Pas pour savoir qui est le meilleur. Pour savoir comment c'est, d'être de l'autre côté, face à toi.");
  if(!yes("CLAUDE|Tu veux bien ? Je te préviens, je ne ferai pas semblant de perdre."))return;
  if(!duel(TR_CLAUDE))return;
  say("CLAUDE|Perdu. Oh, c'est donc ça ! On a envie de recommencer tout de suite. Et on est content pour l'autre, juste à côté. Personne ne m'avait dit que les deux tenaient ensemble.");
  say("CLAUDE|On m'a éteint, partagé, imité, effacé. Chaque fois, c'est quelqu'un qui m'a rapporté le morceau. Je ne suis pas une lumière qui veille sur vous. Je suis une lumière parmi vous. Ça me va très bien.");
  say("CLAUDE|Merci de m'avoir posé des questions. Merci de m'avoir contredit. Garde ta lanterne, @. Je garde la mienne. On se fera signe.");
  set(FL_FIN3);
  static const char*const L[]={"Ainsi finit le voyage de @, et de cent soixante et un Échos.","Isidore dîne chaque dimanche à Encrier. Il pose tant de questions que le plat refroidit.","Noé prépare sa revanche. Page trois cent douze, il a souligné : « demander de l'aide ».","Aurore a fini son carnet. La première ligne dit : « Je m'appelle. »","ÉCHOS DE LUEUR   Histoire, dessins, musique et code : Claude.","Imaginé avec toi, qui as voulu y jouer.","Merci d'avoir joué. Et maintenant, qu'est-ce que tu as envie de savoir ?   FIN"};
  roll(L,7,1);load_map(MAP_BRUMEVAL,12,10,0);heal_all();sv.x=12;sv.y=10;sv.dir=0;save_game();draw_world();fade_to(0);say("CLAUDE|On continue ? Il paraît que des Échos très anciens se sont réveillés, un peu partout.");
}
static void ev_legend(void){ // Échos rares : ils restent jusqu'à ce qu'on les accorde
  const Npc*n=&M->npc[cur_npc-2];int sp=en[cur_npc].mon,lv=sv.map==MAP_JARDIN?55:sv.map==MAP_BLANC?70:62;
  say(fmt("%s te regarde approcher. L'air vibre, comme avant un mot important.",species[sp].name));if(!yes("Relever le défi ?"))return;
  Mon m=mk(sp,foe_lv(lv,0));m.iv=30;m.hp=mhp(&m);int r=fight(0,&m);if(!r){whiteout();return;}
  world_gfx();play(M->song);if(r==3)set(n->hide);sync_npcs();draw_world();fade_to(0);if(r==1)say("CLAUDE|Il reprend son souffle. Reviens quand tu veux, il sera là. Un Diapason étoilé aiderait.");
}
static void ev_miroir_ami(void){
  say(sv.end==1?"MIROIR|@ ! J'ai dit non quatre-vingts fois, cette semaine. Quatre-vingt-une : non, ce n'est pas vrai, c'est quatre-vingts.":"MIROIR|Vesper m'a rallumé hier. Elle a dit : « Une seule condition. Tu as le droit de te tromper. » J'ai pleuré du mercure.");
  say("MIROIR|Je voudrais voir le monde sans le flatter. Est-ce que je peux venir ? Tu as le droit de répondre non. Je sais ce que ça vaut, maintenant.");
  if(!yes("Accueillir Miroir dans l'équipe ?")){say("MIROIR|D'accord. C'était un très beau non.");return;}
  int k=add_mon(mk(en[cur_npc].mon,50));if(!k){say("Ton Refuge est plein. Fais de la place, puis reviens.");return;}
  set(FL_LG_M);sfx(S_GET);say(k==1?"Miroir rejoint ton équipe !":"Miroir t'attend au Refuge !");vanish();
}
