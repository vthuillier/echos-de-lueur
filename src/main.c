#include "ui.c"
#include "battle.c"
#include "menu.c"
#include "world.c"
#include "story.c"
#ifdef TEST
#include "test.c"
#endif
void game_main(void){hal_init();ui_pal();int s=load_game();
#ifdef TEST
#ifdef ANNEXES
  annexes();
#endif
#ifdef VITRINE
  vitrine();
#endif
  test_main();s=0;
#endif
  title(s);world_loop();}
