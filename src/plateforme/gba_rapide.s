@ Les calculs les plus répétés de la version GBA, écrits à la main et copiés dans la mémoire rapide (section .iwram).
@ Chacun remplace un code C qui donnait exactement le même résultat, plus lentement.
.section .iwram,"ax",%progbits
.syntax unified
.arm
.align 2

@ u32 ajoute_blocs(const s8 *son, u32 pos, u32 pas, u32 force, u32 *somme, u32 blocs)
@ Ajoute blocs x 8 échantillons d'une voix, deux par mot. Une seule multiplication sert pour les deux. Rend pos.
.global ajoute_blocs
.type ajoute_blocs,%function
ajoute_blocs:
  stmfd sp!,{r4-r11,lr}
  ldr r12,[sp,#36]
  ldr lr,[sp,#40]
1:ldmia r12,{r4-r7}
.irp somme,r4,r5,r6,r7
  mov r8,r1,lsr #16
  ldrsb r8,[r0,r8]
  add r1,r1,r2
  mov r9,r1,lsr #16
  ldrsb r9,[r0,r9]
  add r1,r1,r2
  add r8,r8,r9,lsl #16
  mla \somme,r8,r3,\somme
.endr
  stmia r12!,{r4-r7}
  subs lr,lr,#1
  bne 1b
  mov r0,r1
  ldmfd sp!,{r4-r11,lr}
  bx lr

@ void remplit_mots(u32 *ou, u32 valeur, u32 combien)
.global remplit_mots
.type remplit_mots,%function
remplit_mots:
  subs r2,r2,#8
  blo 2f
  stmfd sp!,{r4-r9}
  mov r3,r1
  mov r4,r1
  mov r5,r1
  mov r6,r1
  mov r7,r1
  mov r8,r1
  mov r9,r1
1:stmia r0!,{r1,r3-r9}
  subs r2,r2,#8
  bhs 1b
  ldmfd sp!,{r4-r9}
2:adds r2,r2,#8
  bxeq lr
3:str r1,[r0],#4
  subs r2,r2,#1
  bne 3b
  bx lr

.global memset
.type memset,%function
memset:
  mov r12,r0
  and r1,r1,#255
1:tst r12,#3          @ jusqu'à une adresse multiple de 4
  beq 2f
  subs r2,r2,#1
  bxmi lr
  strb r1,[r12],#1
  b 1b
2:orr r1,r1,r1,lsl #8
  orr r1,r1,r1,lsl #16
  stmfd sp!,{r0,r2,r12,lr}
  mov r0,r12
  movs r2,r2,lsr #2
  blne remplit_mots
  ldmfd sp!,{r0,r2,r12,lr}
  bic r3,r2,#3
  add r12,r12,r3
  ands r2,r2,#3
  bxeq lr
3:strb r1,[r12],#1
  subs r2,r2,#1
  bne 3b
  bx lr

.global memcpy
.type memcpy,%function
memcpy:
  mov r12,r0
  orr r3,r0,r1
  tst r3,#1
  bne 6f
  tst r3,#2
  bne 7f
  subs r2,r2,#32
  blo 2f
  stmfd sp!,{r4-r10}
1:ldmia r1!,{r3-r10}
  stmia r12!,{r3-r10}
  subs r2,r2,#32
  bhs 1b
  ldmfd sp!,{r4-r10}
2:add r2,r2,#32
3:subs r2,r2,#4
  ldrhs r3,[r1],#4
  strhs r3,[r12],#4
  bhs 3b
  add r2,r2,#4
6:subs r2,r2,#1       @ octet par octet
  ldrbhs r3,[r1],#1
  strbhs r3,[r12],#1
  bhs 6b
  bx lr
7:subs r2,r2,#2       @ deux par deux
  ldrhhs r3,[r1],#2
  strhhs r3,[r12],#2
  bhs 7b
  add r2,r2,#2
  b 6b

@ Divisions : l'ARM7 n'a pas d'instruction pour cela. Le quotient dans r0, le reste dans r1.
.global __aeabi_idiv
.global __aeabi_idivmod
.type __aeabi_idiv,%function
.type __aeabi_idivmod,%function
__aeabi_idiv:
__aeabi_idivmod:
  ands r12,r1,#0x80000000
  rsbmi r1,r1,#0
  eors r12,r12,r0,asr #32 @ bit 31 : signe du quotient, bit 30 : signe du reste
  rsbcs r0,r0,#0
  stmfd sp!,{r12,lr}
  bl __aeabi_uidivmod
  ldmfd sp!,{r12,lr}
  movs r12,r12,lsl #1
  rsbcs r0,r0,#0
  rsbmi r1,r1,#0
  bx lr
.global __aeabi_uidiv
.global __aeabi_uidivmod
.type __aeabi_uidiv,%function
.type __aeabi_uidivmod,%function
__aeabi_uidiv:
__aeabi_uidivmod:
  cmp r1,#0
  bxeq lr
  mov r2,r0
  mov r0,#0
  mov r3,#1
4:cmp r1,r2,lsr #1
  movls r1,r1,lsl #1
  movls r3,r3,lsl #1
  bls 4b
5:cmp r2,r1
  subhs r2,r2,r1
  addhs r0,r0,r3
  mov r1,r1,lsr #1
  movs r3,r3,lsr #1
  bne 5b
  mov r1,r2
  bx lr
