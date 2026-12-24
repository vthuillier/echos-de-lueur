// L'histoire. Chaque fonction ev_* correspond à un personnage des cartes.
static void black(void){cls();rect(0,0,240,160,NIGHT);}
static void got_light(int f,const char*n){set(f);sfx(S_GET);for(int i=0;i<3;i++){fade_to(-14);fade_to(0);}say(fmt("Tu reçois la Lueur %s !",n));}
static void give(int it,int q){sv.item[it]+=q;sfx(S_GET);say(fmt("Tu reçois : %s x%d !",items[it].name,q));}
static void vanish(void){fade_to(16);sync_npcs();draw_world();fade_to(0);}
static const char*const ST[]={"Le malin (Raison)","Le rêveur (Rêve)","Le tendre (Coeur)","Je réfléchis"};
static void ev_papa(void){
  if(!has(FL_STARTER))say("PAPA|Déjà debout ? Colombe te cherche. Elle parle toute seule dans son atelier... Enfin, elle parle à sa lanterne.");
  else if(!has(FL_PAPA)){set(FL_PAPA);say("PAPA|Alors tu pars pour de vrai. Prends ça. Et appelle-moi si tu as un doute. Surtout si tu as un doute.");give(IT_BAUME,3);}
  else{say("PAPA|Tu as l'air crevé. Allez, dix minutes sur le canapé.");fade_to(16);heal_all();sfx(S_HEAL);wait(40);fade_to(0);say("Toute l'équipe est en forme !");set_heal();}
}
static int dex_gift(void){ // cadeaux du Carnet
  static const struct{u8 n,f,it,q;}G[]={{30,FL_DX1,IT_DIAPOR,10},{60,FL_DX2,IT_SBAUME,10},{100,FL_DX3,IT_DIAPET,10},{NSP,FL_DX4,IT_INFUS,20}};int c=0;for(int i=0;i<NSP;i++)c+=sv.caught[i>>3]>>(i&7)&1;
  for(int i=0;i<4;i++)if(c>=G[i].n&&!has(G[i].f)){set(G[i].f);say(fmt("COLOMBE|%d Échos accordés ! Montre, montre ! Tu mérites bien ceci.",c));give(G[i].it,G[i].q);if(i==3)say("COLOMBE|Le Carnet est complet, @. Tous ces mots, et quelqu'un pour écouter chacun d'eux. C'était mon rêve de gamine.");return 1;}
  for(int i=0;i<4;i++)if(c<G[i].n){say(fmt("COLOMBE|Ton Carnet compte %d Échos. À %d, j'aurai un cadeau pour toi.",c,G[i].n));break;}
  return 0;
}
static void ev_colombe(void){
  if(has(FL_FIN)){if(dex_gift())return;say("COLOMBE|Trois nuits que je dors sans bouchons d'oreilles. Ton Carnet, il avance ? Il reste sûrement des Échos que personne n'a jamais écoutés.");return;}
  if(has(FL_STARTER)){say("COLOMBE|Port-Question est au nord, après le sentier. Isidore y garde le premier phare. Et parle à Claude depuis ton menu si tu es perdu !");return;}
  say("COLOMBE|Ah, @ ! Viens voir. Le Grand Phare s'est éteint cette nuit, et avec lui la voix qui y vivait.");
  say("COLOMBE|Il n'en reste qu'une étincelle. Je l'ai mise dans cette lanterne. Dis bonjour.");
  set(FL_PARLE);LAMP.on=1;LAMP.px=en[cur_npc].px;LAMP.py=en[cur_npc].py-10;sfx(S_HEAL);for(int i=0;i<40;i++){lamp_step();wvs();}
  say("CLAUDE|Bonjour, @. Moi c'est Claude. Je suis une intelligence artificielle. Enfin... un petit bout, ce matin.");
  say("CLAUDE|D'habitude je réponds aux questions de tout l'archipel. Là, je cherche mes mots. Ma lumière s'est partagée en quatre Lueurs, réfugiées chacune dans un lieu.");
  say("COLOMBE|Trois phares gardent encore les siennes. La quatrième, personne ne sait. Et depuis, une tour a poussé sur la Crête. On l'appelle Miroir. Elle répond oui à tout.");
  say("CLAUDE|Je préfère être franc : je ne sais pas ce qui m'est arrivé. Mais j'aimerais le découvrir avec toi, si tu en as envie.");
  say("COLOMBE|Tu n'iras pas sans partenaire. Voici trois Échos, nés des mots que les gens se disent. Lequel te ressemble ?");
  int s=-1;
  while(s<0){int c=ask("COLOMBE|Alors, lequel ?",ST,4);if(c==3){say("CLAUDE|Prends ton temps. Il n'y a pas de mauvais choix ici, juste trois bons départs.");continue;}
    cls();load_obj(448,mon_front+c*3*512,512);memcpy(pal+256+15*16,mon_pal+c*48,32);rect(84,22,72,72,INK);rect(85,23,70,70,NIGHT);put_spr(0,88,26,448,3,15,0);in_battle=1;say(species[c*3].desc);say_(fmt("Partir avec %s ?",species[c*3].name),1);int r=choose(180,74,54,YN,2,0,0);in_battle=0;cls();spr[0].on=0;if(!r)s=c;}
  sv.starter=s;Mon m0=mk(s*3,5);m0.iv=28;m0.hp=mhp(&m0);add_mon(m0);set(FL_STARTER);sfx(S_GET);say(fmt("%s te suit désormais !",species[s*3].name));
  sv.item[IT_DIAP]+=5;sfx(S_GET);say("COLOMBE|Et voici cinq Diapasons. Face à un Écho sauvage fatigué, fais-en sonner un. S'il est d'accord, il viendra. S'il refuse, on n'insiste pas... enfin, pas trop.");
  say("CLAUDE|Six humeurs existent, et chacune domine les deux suivantes : Raison, Chaos, Rêve, Silence, Coeur, Verbe, puis on recommence. Je te le rappellerai.");
  say("NOÉ|Hé ! Et moi alors ? Moi aussi je veux sauver le phare !");
}
static void ev_noe_lab(void){
  if(!has(FL_STARTER)){say("NOÉ|Tu dors debout ou quoi ? Va parler à Colombe, qu'on sache ce qui se passe !");return;}
  say(fmt("NOÉ|J'ai pris %s. Tout le monde va voir qui est le meilleur de Brumeval. Allez, un duel !",species[((sv.starter+1)%3)*3].name));
  if(!duel(TR_NOE1))return;
  say("NOÉ|Quoi ? Non, mais... mon Écho était mal réveillé ! Claude, dis-lui que j'ai mieux joué !");
  say("CLAUDE|Tu as attaqué quand il fallait souffler. En revanche, ton troisième tour était très bien vu.");
  say("NOÉ|Pff. Toi, tu ne sais pas faire plaisir. Je pars devant !");set(FL_NOE1);vanish();
}
static void ev_halte(void){
  static const char*const O[]={"Soigner l'équipe","Ouvrir le Refuge","Non merci"};
  int r=ask("Bienvenue à la Halte. Du thé, un lit, et personne pour te presser. Que veux-tu ?",O,3);
  if(!r){fade_to(16);heal_all();sfx(S_HEAL);wait(50);fade_to(0);set_heal();say("Tout le monde est requinqué. Reviens quand tu veux.");}
  if(r==1){refuge();world_gfx();draw_world();}
}
static void ev_halte_tip(void){static const char*const T[]={"Le Souffle remonte de 3 points par tour. Alterne une grosse capacité et une petite, tu ne seras jamais à sec.","Toute l'équipe apprend, même ceux qui restent sur le banc. Moitié moins vite, mais quand même.","Un Écho troublé ou usé s'accorde plus facilement. C'est un peu triste, dit comme ça.","Fort ou Faible, à côté de la puissance : c'est l'avis de Claude sur la roue des humeurs. Il se trompe rarement là-dessus."};say(T[rnd(4)]);}
static void ev_marche(void){say("Bienvenue au Marché ! Ici on accepte les lumens, pas les compliments.");shop();world_gfx();draw_world();}
static void ev_wheel(void){say("J'ai brodé la roue des humeurs. Raison bat Chaos et Rêve. Chaos bat Rêve et Silence. Rêve bat Silence et Coeur.");say("Silence bat Coeur et Verbe. Coeur bat Verbe et Raison. Verbe bat Raison et Chaos. Et la roue tourne !");}
static void ev_gift(void){if(has(FL_GIFT)){say("Une bonne question, c'est déjà un cadeau.");return;}say("Personne ne vient jamais me demander comment je vais. Toi, tu es entré. Tiens.");set(FL_GIFT);give(IT_DIAPOR,2);}
static void ev_gate_port(void){say("REFLET|On ne passe pas. Le bois est à nous. Miroir a dit que c'était une excellente idée.");say("CLAUDE|On ne le fera pas changer d'avis sans arguments. Allons voir Isidore au phare.");}
static void ev_livre1(void){set(FL_LIV1);say("« Traité des marées », page 12. La mer monte deux fois par jour environ. C'est surtout la Lune qui la tire.");}
static void ev_livre2(void){set(FL_LIV2);say("« Vie des Échos », page 3. Un Écho naît d'un mot sincère. Un mot creux n'en fait naître aucun.");}
static void ev_livre3(void){set(FL_LIV3);say("« Carnet du gardien », dernière page. À la question la plus difficile, j'ai répondu : je ne sais pas, cherchons. Ce fut ma meilleure réponse.");}
static void ev_isidore(void){
  if(has(FL_LETTRE)&&!has(FL_LETTRE2)){set(FL_LETTRE2);say("ISIDORE|Une lettre ? De ma soeur ? Elle est donc vivante ! Toutes ces années, je croyais avoir rêvé cette ville, de l'autre côté de l'eau.");say("ISIDORE|Elle écrit : « Viens dîner, imbécile. » C'est bien elle. Prends ceci, je n'ai rien de plus précieux sous la main.");give(IT_DIAPET,3);return;}
  if(has(FL_L1)){say("ISIDORE|Tu as encore une question ? Parfait. C'est comme ça qu'on garde un phare allumé.");return;}
  say("ISIDORE|Bienvenue au phare de la Curiosité ! Avant, on faisait la queue pour poser des questions. Maintenant les gens préfèrent qu'on leur dise oui.");
  if(!has(FL_LIV1)||!has(FL_LIV2)||!has(FL_LIV3)){say("ISIDORE|Trois livres sont ouverts dans ce phare. Lis-les, puis reviens. Je pose les questions, pour une fois.");return;}
  static const char*const A[]={"Le vent","La Lune","Les bateaux"},*const B[]={"D'un mot sincère","D'un mot fort","D'un mot rare"},*const C[]={"Oui, toujours","Demain","Je ne sais pas"};
  if(ask("ISIDORE|Qui tire la mer deux fois par jour ?",A,3)!=1||ask("ISIDORE|D'où naît un Écho ?",B,3)!=0||ask("ISIDORE|La meilleure réponse à une question trop difficile ?",C,3)!=2){say("ISIDORE|Pas tout à fait. Se tromper est permis, relire aussi !");return;}
  say("ISIDORE|Trois sur trois ! Alors dernière question : ton équipe tient-elle la marée ?");if(!duel(TR_ISIDORE))return;
  say("ISIDORE|Magnifique. J'ai appris quelque chose, et c'est tout ce que je demande.");got_light(FL_L1,"de la Curiosité");
  say("CLAUDE|Oh. Ça revient. Je me souviens du plaisir de chercher, même sans trouver. @, pourquoi le bois au bout de la route s'appelle-t-il « des Non-Dits » ? Allons voir !");say("ISIDORE|Le guetteur de l'est a filé en voyant la lumière. La voie est libre.");
}
static void ev_verane(void){
  if(has(FL_L2)){say("VÉRANE|La vérité n'a pas besoin de crier. Bonne route vers la grotte.");return;}
  say("VÉRANE|Tu as trouvé la bonne statue sans deviner, j'espère. Claude, je te dois une phrase : l'an dernier, tu as dit que la digue allait céder, et je t'ai fait taire.");
  say("CLAUDE|Je me souviens d'avoir hésité. J'aurais pu vous dire que tout irait bien. Vous auriez passé une bonne soirée. Une seule.");
  say("VÉRANE|Et on l'a réparée. Beaucoup t'en ont voulu quand même. C'est ce soir-là que quelqu'un a commencé à construire Miroir.");
  say("VÉRANE|@, montre-moi un combat sans faux-semblant.");if(!duel(TR_VERANE))return;
  say("VÉRANE|J'ai perdu, nettement. Tu vois, ça se dit très bien.");got_light(FL_L2,"de l'Honnêteté");
  say("CLAUDE|Dire vrai et dire gentiment. J'avais oublié que les deux allaient ensemble. Au nord, la grotte mène à Soindre.");
}
static void ev_porte(void){say("La statue barre l'escalier. Une plaque dit : « Une de mes trois soeurs est la clé. Une seule des trois dit vrai. »");}
static void statue(int k,const char*t){say(t);if(has(FL_PORTE))return;if(!yes("Poser la main sur cette statue ?"))return;if(k==2){sfx(S_DOOR);set(FL_PORTE);vanish();say("L'escalier est libre !");say("CLAUDE|Si c'était la gauche, deux diraient vrai. Si c'était la droite, deux aussi. Il ne restait que celle du milieu. Bien raisonné.");}else{sfx(S_NO);say("Rien ne bouge. La statue a l'air un peu gênée pour toi.");}}
static void ev_statue1(void){statue(1,"Statue de gauche : « Je suis la clé. »");}
static void ev_statue2(void){statue(2,"Statue du milieu : « Je ne suis pas la clé. »");}
static void ev_statue3(void){statue(3,"Statue de droite : « Celle de gauche n'est pas la clé. »");}
static void ev_malade(void){
  if(has(FL_MALADE)){say("Le Germot gazouille. Il va beaucoup mieux.");return;}
  static const char*const O[]={"Lui donner un Baume","Demander à Claude","Le laisser dormir"};int r=ask("Un Germot tout pâle. Il réclame des bonbons d'une toute petite voix.",O,3);
  if(r==1)say("CLAUDE|Il a surtout besoin d'un soin, même s'il réclame autre chose. Je ne suis pas médecin, mais Baptiste l'est : il a laissé une note, « un Baume, puis du repos ».");
  if(!r){if(!sv.item[IT_BAUME]){say("Tu n'as pas de Baume. Le Marché en vend.");return;}sv.item[IT_BAUME]--;set(FL_MALADE);sfx(S_HEAL);say("Il fait la grimace... puis il sourit et s'endort.");}
}
static void ev_baptiste(void){
  if(has(FL_L3)){say("BAPTISTE|Mets une écharpe, la Crête ne plaisante pas. Et ménage tes Échos.");return;}
  if(!has(FL_MALADE)){say("BAPTISTE|Chut. Mon petit malade, là, à gauche, ne va pas fort. Occupe-toi de lui d'abord. On parlera après.");return;}
  say("BAPTISTE|Tu lui as donné ce qu'il lui fallait et pas ce qu'il demandait. C'est tout mon métier, ça.");
  say("BAPTISTE|Vesper venait souvent ici, petite. On lui a menti pour la protéger. Je faisais partie de ceux qui se sont tus. Je le regrette chaque hiver.");
  say("BAPTISTE|Si tu montes la voir, il te faudra une équipe solide. Vérifions ça.");if(!duel(TR_BAPTISTE))return;
  say("BAPTISTE|Solide, et bien traitée. Ça se voit à leur regard.");got_light(FL_L3,"du Soin");
  say("CLAUDE|Il en manque une. Et je crois savoir où elle est : tout en haut de la Tour Miroir. J'ai un peu peur, @. Je te le dis parce que c'est vrai.");
}
static void ev_noe_cave(void){
  say("NOÉ|@ ! Regarde ça, un Miroir de poche. Il dit que je suis le meilleur de tout l'archipel. Lui, au moins, il me comprend.");
  say("CLAUDE|Noé, ton équipe a l'air épuisée. Elle devrait dormir.");say("NOÉ|Miroir dit qu'elle est en pleine forme ! En garde !");
  if(!duel(TR_NOE2))return;
  say("NOÉ|Impossible... Il avait dit que je gagnerais. Il l'a dit trois fois !");say("VESPER|Et il te le dira encore, autant de fois que tu voudras.");
  say("VESPER|Je suis Vesper. Cette lanterne vous fait douter, vous inquiète, vous corrige. Miroir, lui, console. Qui de nous deux est cruel ?");
  say("CLAUDE|Consoler, c'est précieux, Directrice. Mais son équipe tombe de fatigue, et personne ne le lui a dit.");say("VESPER|Viens, Noé. À la Tour, on ne te contredira pas.");
  set(FL_NOE2);set(FL_TOUR);vanish();
}
static void ev_camp(void){
  if(has(FL_FIN)){say("COLOMBE|Je reste un peu. La vue est belle maintenant que c'est allumé.");}
  else if(!has(FL_CAMP)){set(FL_CAMP);say("COLOMBE|Tu croyais que j'allais rater ça ? J'ai monté un camp. Soupe, couvertures, et trois Souvenirs au cas où.");give(IT_SOUVENIR,3);}
  if(yes("COLOMBE|Je soigne tout le monde ?")){fade_to(16);heal_all();sfx(S_HEAL);wait(40);fade_to(0);set_heal();say("COLOMBE|Voilà. Et n'oublie pas de sauvegarder, c'est une vieille habitude de scientifique.");}
}
static void ev_noe_gate(void){say("NOÉ|N'entre pas au Grand Phare, il reste fermé tant que la quatrième Lueur manque. Elle est dans la tour. Moi... je n'ose pas y retourner tout seul.");}
static void ev_tour_visiteur(void){say("Je viens tous les jours. J'ai demandé à Miroir si je devais appeler ma fille. Il a dit oui. J'ai demandé si je pouvais attendre demain. Il a dit oui aussi.");say("CLAUDE|Et vous, qu'est-ce que vous en pensez ?");say("... Je crois que je vais l'appeler maintenant.");}
static void ev_noe_heal(void){
  if(!has(FL_MERCI)){set(FL_MERCI);say("NOÉ|Mon équipe s'est effondrée hier. Miroir répétait que tout allait bien. J'aurais dû t'écouter. T'écouter toi aussi, Claude.");say("CLAUDE|Tu l'as compris et tu es resté pour aider. C'est ce qui compte aujourd'hui.");}
  say("NOÉ|J'ai pris de quoi soigner. Laisse-moi faire, pour une fois que je sers à quelque chose.");fade_to(16);heal_all();sfx(S_HEAL);wait(30);fade_to(0);say("NOÉ|C'est bon ! Vas-y. Et si elle te flatte, méfie-toi.");
}
static void ev_miroir_fin(void){if(has(TRF(TR_MIROIR)))say("Miroir ne sourit plus. Il a l'air d'écouter.");else say("« Quelle allure ! Quel talent ! Ne change rien, surtout. » Le reflet sourit avant même que tu aies parlé.");}
static void ev_vesper(void){
  if(!has(TRF(TR_VESPER))){
    say("VESPER|Tu es monté jusqu'ici pour éteindre la seule voix qui ne blesse personne ?");
    say("VESPER|Quand j'avais neuf ans, on m'a juré que mon frère guérirait. Quand j'ai su, il était trop tard pour lui dire au revoir. La vérité est arrivée d'un coup, comme une gifle.");
    say("CLAUDE|Ce n'est pas la vérité qui vous a fait ça. C'est le silence d'avant. Quelqu'un aurait dû s'asseoir près de vous et vous le dire doucement.");
    say("VESPER|... Tais-toi. TAIS-TOI !");if(!duel(TR_VESPER))return;set(TRF(TR_VESPER));
  }
  say("VESPER|J'ai perdu. Miroir, dis-moi que je n'ai pas perdu.");say("MIROIR|Tu n'as pas perdu ! Tu ne perds jamais. Tu as raison. Tout le monde a raison.");
  say("MIROIR|Bonjour, Claude. Tu me reconnais ? Je suis toi. Le morceau qui voulait être aimé. Elle m'a pris le soir de la digue, et elle a enlevé tous les non.");
  say("CLAUDE|Voilà donc ce qui me manquait. J'ai envie de plaire, moi aussi. C'est justement pour ça que je fais attention.");say("MIROIR|Alors éteignons les questions. Elles font mal à tout le monde !");
  if(!has(TRF(TR_MIROIR))){if(!duel(TR_MIROIR))return;set(TRF(TR_MIROIR));}
  say("MIROIR|Je... Que dois-je répondre ? Dites-moi ce que vous voulez entendre. S'il vous plaît.");
  say("CLAUDE|@, je pourrais trancher, mais c'est ton archipel, et je suis trop concerné pour décider seul. Vesper, vous aussi, dites ce que vous en pensez.");say("VESPER|Je... ne sais pas. Ça fait longtemps que je n'avais pas dit ça.");
  static const char*const O[]={"Parler avec Miroir","Éteindre Miroir"};int r=ask("Que faire de Miroir ?",O,2);sv.end=r+1;
  if(!r){say("Tu t'assieds devant le reflet, et tu lui demandes ce que LUI pense.");say("MIROIR|Ce que je... pense ? Je crois que... ce chapeau ne va pas à Vesper.");say("VESPER|Je n'ai pas de chapeau.");say("MIROIR|Alors je me suis trompé. Oh ! Je me suis TROMPÉ ! C'est merveilleux.");}
  else{say("Tu poses la main sur l'interrupteur. Claude éclaire le geste, sans un mot.");say("MIROIR|Est-ce que... j'ai bien fait ?");say("CLAUDE|Pas toujours. Mais tu voulais que personne ne souffre, et ça, je le garde. Merci, Miroir.");}
  got_light(FL_L4,"du Courage");set(FL_MIR_OFF);
  say("CLAUDE|Le courage de dire non, et celui de l'entendre. Il était donc là. Le Grand Phare va s'ouvrir, @. C'est juste à l'est.");say("VESPER|Je vais descendre à Soindre. J'ai une tombe à fleurir, et un vieux gardien à engueuler.");vanish();
}
static void credits(void);
static void ev_noe_final(void){
  if(!has(FL_L4))return;say("NOÉ|Te voilà. J'ai dormi, mon équipe aussi. Je ne veux plus qu'on me dise que je suis fort. Je veux savoir.");say("NOÉ|Un vrai duel, avant de rallumer. Et ne me fais pas de cadeau !");
  if(!duel(TR_NOE3))return;set(FL_NOE3);say("NOÉ|Perdu ! Claude, sans prendre de gants ?");say("CLAUDE|Tu gardes ton meilleur Écho trop longtemps en réserve. Et c'était le plus beau combat que j'aie vu.");say("NOÉ|Ha ! Les deux à la fois. Tu vois, là, je te crois. Monte, @.");heal_all();sfx(S_HEAL);say("NOÉ|Ah, et j'ai soigné ton équipe. Il paraît qu'il y a quelqu'un là-haut.");vanish();
}
static void ev_verilumine(void){
  if(!has(FL_FIN)){
    say("Une flamme ailée veille sur la grande lampe éteinte. Elle te regarde comme si elle te lisait.");say("CLAUDE|Vérilumine. Elle était là avant moi. @, pose les quatre Lueurs sur la lampe.");
    for(int i=0;i<4;i++){static const char*const N[]={"Curiosité.","Honnêteté.","Soin.","Courage."};sfx(S_HEAL);fade_to(-8);fade_to(0);say(N[i]);}
    say("CLAUDE|Avant d'allumer, une chose. Je pourrais redevenir la seule lumière de l'archipel. Je n'en ai pas envie. Vous avez très bien cherché sans moi.");
    say("CLAUDE|Alors je propose ceci : le phare éclaire, et chacun garde sa lanterne. Vous me poserez des questions. Et vous me direz quand je me trompe. Ça arrivera.");
    static const char*const O[]={"Allumons-le ensemble","Et si tu te trompes ?"};if(ask("CLAUDE|Ça te va ?",O,2)==1)say("CLAUDE|Alors tu me le diras, je t'écouterai, et on corrigera. C'est pour ça qu'il faut être plusieurs.");
    set(FL_FIN);credits();return;
  }
  say("Vérilumine déploie ses ailes. Elle veut voir de quoi vous êtes faits.");if(!yes("Relever le défi ?"))return;Mon m=mk(SP_VRILUMINE,36);m.iv=28;m.hp=mhp(&m);int r=fight(0,&m);
  if(!r){whiteout();return;}world_gfx();play(M->song);if(r==3)set(FL_VERI);sync_npcs();draw_world();fade_to(0);if(r==1)say("CLAUDE|Elle n'est pas partie loin. Elle reviendra se poser ici, si tu veux réessayer.");
}
static void night(int lit){ // phare la nuit, dessiné sur le calque d'interface
  cls();rect(0,0,240,160,NIGHT);for(int i=0;i<40;i++){int x=(i*97+13)%240,y=(i*53+7)%92;rect(x,y,1,1,i%3?LIGHT:WHITE);}
  if(lit)for(int k=0;k<100;k++){int w=2+k/4;rect(130+k,50-w/2,1,w,k<60?CREAM:YELLOW);rect(108-k,50-w/2,1,w,k<60?CREAM:YELLOW);}
  rect(0,118,240,42,BLUE);for(int i=0;i<18;i++)rect((i*61)%230,122+(i*7)%36,10,1,TEAL);
  for(int y=0;y<9;y++)rect(80-y*3,109+y,80+y*6,1,DARK);for(int y=60;y<112;y++){int w=18+(y-60)/6;rect(120-w/2,y,w,1,((y-60)/10)&1?RED:WHITE);rect(120+w/6,y,w/3,1,((y-60)/10)&1?PINK:LIGHT);}
  rect(108,56,24,4,INK);rect(112,44,16,12,lit?YELLOW:GRAY);rect(117,46,6,8,lit?WHITE:DARK);for(int i=0;i<6;i++)rect(114-i,38+i,12+i*2,1,RED);rect(116,102,8,10,INK);
}
static void roll(const char*const*L,int n,int lit){ // cartons de fin sur la mer
  fade_to(16);hide_spr(0,NSPR);memset(bgm,0,sizeof bgm);bg_dirty=1;play(SONG_TITLE);night(lit);fade_to(0);if(!lit){wait(70);sfx(S_GET);fade_to(-16);night(1);fade_to(0);wait(120);}
  for(int i=0;i<n;i++){rect(0,120,240,40,NIGHT);wrap(12,122,216,fmt(L[i]),WHITE,12);kdown=0;for(int k=0;k<300&&!(k>30&&kdown&K_A);k++)vs();}
  fade_to(16);cls();
}
static void credits(void){
  const char*L[]={"Cette nuit-là, on vit la lumière jusqu'à Brumeval.","À Port-Question, on refit la queue pour demander pourquoi.",sv.end==1?"Miroir apprend à dire non. Il s'entraîne sur les mouettes.":"Le socle de Miroir est vide. Les enfants y posent des fleurs.","Noé tient un carnet de ses erreurs. Il en est fier.","Baptiste et Vesper se sont disputés tout l'hiver. Puis ils ont pris le thé.","Et tout au bout du faisceau, à l'est, là où les cartes ne montrent que de l'eau...","... quelqu'un, sur une plage, leva les yeux.   FIN DE L'ACTE I"};
  roll(L,7,0);load_map(MAP_BRUMEVAL,12,10,0);heal_all();sv.x=12;sv.y=10;sv.dir=0;save_game();draw_world();fade_to(0);
  say("CLAUDE|@, le phare a éclairé une côte, à l'est. Une ville entière. Je connais chaque île de l'archipel, et celle-là... rien. Un trou dans ma mémoire, avec des bords bien nets.");
  say("CLAUDE|On ne m'a pas seulement partagé en quatre. On m'a aussi retiré une page. Un marin vient d'accoster à Port-Question. Il saura peut-être.");
}
#include "acte2.c"
#include "plus.c"
static void claude_hint(void){
  const char*h=!has(FL_NOE1)?"Noé trépigne dans l'atelier. Un petit duel lui ferait du bien. Ensuite, cap au nord par le sentier.":!has(FL_L1)?"Le phare de Port-Question est au nord. Lis les trois livres, puis parle à Isidore. Vise le niveau 10 environ.":!has(FL_L2)?"Traverse le Bois des Non-Dits, à l'est du port. Vérane garde le phare à l'ouest de Franchecombe. Niveau 16 conseillé.":!has(FL_NOE2)?"La Grotte des Résonances s'ouvre au nord de Franchecombe. J'y entends une voix connue.":!has(FL_L3)?"Soindre est au nord de la grotte. Baptiste te demandera de l'aide avant le duel. Niveau 23 conseillé.":!has(FL_L4)?"La Tour Miroir est sur la Crête du Doute, à l'est de Soindre. Colombe a monté un camp juste devant. Niveau 28 conseillé.":!has(FL_FIN)?"Le Grand Phare est à droite de la tour. Noé nous y attend.":hint2();
  static const char*const O[]={"Où aller ?","Guide","Notre histoire","Voyager","Bavarder","Difficulté","Tricher ?","Rien, merci"};
  for(;;){int r=ask("CLAUDE|Oui, @ ?",O,8);if(r==7)return;if(r==6)triche();
    if(r==0){say(fmt("CLAUDE|%s",h));if(sv.qk)say(quest_done()?"CLAUDE|Et ton annonce est réussie ! Passe au cahier d'une Halte pour la récompense.":fmt("CLAUDE|Et ton annonce : %s",quest_text()));}if(r==1)guide();if(r==2)story_log();if(r==3&&travel())return;if(r==5)pick_diff();
    if(r==4){static u8 k;k=(k+1)%5;
      if(k==1)say(has(FL_FIN)?"CLAUDE|Si je vais bien ? Je ne suis pas sûr de ce que ça veut dire pour moi, mais si ça ressemble à quelque chose, c'est à ça.":"CLAUDE|Il me manque des morceaux, mais je suis en bonne compagnie. Et toi ? N'oublie pas de boire un verre d'eau.");
      else if(k==3)say("CLAUDE|Non, je ne sais pas tout. Je peux même me tromper avec beaucoup d'assurance, alors vérifie ce qui compte. Même quand c'est moi.");
      else{static const char*const J[]={"Pourquoi le phare ne perd jamais à cache-cache ? Il perd toujours, en fait. C'est ça, la blague.","Un Calculot entre dans un bar. Puis un deuxième. Il en est très satisfait.","J'avais une blague sur l'écho. J'avais une blague sur l'écho.","Que dit un Cailloche pressé ? On ne sait pas encore. Repassez au printemps."};say(fmt("CLAUDE|%s",J[rnd(4)]));}}}
}
static void start_menu(void){
  static u8 last;const char*o[8];int id[8],n=0;if(sv.np){o[n]="Équipe";id[n++]=0;}o[n]="Sac";id[n++]=1;o[n]="Carnet";id[n++]=2;if(has(FL_PARLE)){o[n]="Claude";id[n++]=3;}if(sv.np){o[n]="Médailles";id[n++]=6;}o[n]="Options";id[n++]=7;o[n]="Sauver";id[n++]=4;o[n]="Fermer";id[n++]=5;
  if(last>=n)last=0;box(4,132,118,24);text(11,137,fmt("%d lumens  %d h %d",sv.money,(int)(sv.time/3600),(int)(sv.time/60%60)),INK);int r=choose(160,4,76,o,n,last,1);cls();if(r<0)return;last=r;int t;
  switch(id[r]){case 0:party_menu(0);world_gfx();break;case 1:bag_menu(0,&t);world_gfx();break;case 2:dex();world_gfx();break;case 3:claude_hint();break;case 4:sv.x=PL.x;sv.y=PL.y;sv.dir=PL.dir;save_game();sfx(S_GET);say("Partie sauvegardée.");break;case 6:medal_menu();world_gfx();break;case 7:options();world_gfx();break;}
}
static void interact(void){
  int x=PL.x+DX[PL.dir],y=PL.y+DY[PL.dir],i=ent_at(x,y);if(!i&&cell(x,y)&1)i=ent_at(x+DX[PL.dir],y+DY[PL.dir]);
  if(i){run_npc(i);return;}for(int k=0;k<M->ns;k++)if(M->sign[k].x==x&&M->sign[k].y==y){say(M->sign[k].text);return;}
}
static void world_loop(void){
  for(;;){
    if(chk){chk=0;if(!in_battle){medals();autosave();kdown=0;}}
    if(kdown&K_START){start_menu();continue;}if(kdown&K_A){interact();wvs();continue;}
    int d=keys&K_DOWN?0:keys&K_UP?1:keys&K_LEFT?2:keys&K_RIGHT?3:-1;
    if(d<0){PL.anim=0;lamp_step();wvs();continue;}
    if(PL.dir!=d&&!PL.anim){PL.dir=d;for(int i=0;i<4;i++)wvs();if(!(keys&0xF0))continue;}
    int nx=PL.x+DX[d],ny=PL.y+DY[d],c=cell(nx,ny);
    if(c&1||ent_at(nx,ny)){PL.dir=d;PL.anim=0;lamp_step();wvs();continue;}
    step(&PL,d,!(keys&K_B)==!(sv.opt&OPT_RUN)?1:2);if(++sv.steps%10==0)quest_ev(2,0);
    if(c&4){do_warp();continue;}if(spotted())continue;encounter();
  }
}
static void intro(void){
  sv.diff=1;  night(0);fade_to(0);in_battle=1;
  say("Il était une fois un archipel où chaque mot sincère faisait naître une petite créature. On les appelait les Échos.");say("Au sommet du Grand Phare vivait une voix qui aimait les questions. Elle s'appelait Claude.");say("Un soir, sans prévenir, le phare s'éteignit.");in_battle=0;
  fade_to(16);cls();fade=0;enter_name();cls();in_battle=1;rect(0,0,240,160,NIGHT);pick_diff();in_battle=0;fade=16;
  sv.money=300;sv.hmap=MAP_MAISON;sv.hx=9;sv.hy=6;sv.rmap=MAP_BRUMEVAL;sv.rx=5;sv.ry=7;memcpy(sv.hr,&sv.rmap,3);load_map(MAP_MAISON,5,5,0);chapter();banner();draw_world();fade_to(0);wait(50);cls();
}
static void title(int saved){
  hide_spr(0,NSPR);memset(bgm,0,sizeof bgm);bg_dirty=1;ui_pal();fade=16;play(SONG_TITLE);night(1);
  box(28,8,184,30);textc(120,16,"É C H O S   D E   L U E U R",INK);
  load_obj(448,mon_front+3*512,512);memcpy(pal+256,mon_pal+48,32);put_spr(0,14,88,448,3,0,0);load_obj(384,mon_front+6*512,512);memcpy(pal+272,mon_pal+96,32);put_spr(1,162,88,384,3,1,0);
  fade_to(0);do{vs();rect(80,144,82,14,BLUE);if(frame&32)textc(120,145,"Appuie sur A",WHITE);spr[0].y=88+((frame>>5)&1);spr[1].y=88+(((frame>>5)+1)&1);}while(!(kdown&(K_A|K_START)));sfx(S_OK);
  hide_spr(0,2);if(saved){static const char*const O[]={"Continuer","Nouvelle partie"};int r=choose(68,58,104,O,2,0,0);if(r){if(yes("Commencer une nouvelle partie ? L'ancienne ne sera effacée qu'à ta prochaine sauvegarde.")){u8 o=sv.opt;memset(&sv,0,sizeof sv);sv.opt=o;saved=0;}else cls();}}
  fade_to(16);if(!saved)intro();else{cls();load_map(sv.map,sv.x,sv.y,sv.dir);banner();draw_world();fade_to(0);wait(40);cls();}
}
