.section .crt0,"ax",%progbits
.global _start
.arm
_start:
  b go
  .space 188
go:
  mov r0,#0x12
  msr cpsr_c,r0
  ldr sp,=0x03007FA0
  mov r0,#0x1F
  msr cpsr_c,r0
  ldr sp,=0x03007F00
  ldr r0,=__data_lma
  ldr r1,=__data_start
  ldr r2,=__data_end
1:cmp r1,r2
  ldrlo r3,[r0],#4
  strlo r3,[r1],#4
  blo 1b
  ldr r0,=__iw_lma
  ldr r1,=__iw_start
  ldr r2,=__iw_end
6:cmp r1,r2
  ldrlo r3,[r0],#4
  strlo r3,[r1],#4
  blo 6b
  ldr r1,=__ib_start
  ldr r2,=__ib_end
  mov r3,#0
7:cmp r1,r2
  strlo r3,[r1],#4
  blo 7b
  ldr r1,=__bss_start
  ldr r2,=__bss_end
  mov r3,#0
2:cmp r1,r2
  strlo r3,[r1],#4
  blo 2b
  ldr r0,=jeu
  mov lr,pc
  bx r0
3:b 3b
.global isr
isr:
  mov r0,#0x04000000
  add r0,r0,#0x200
  ldrh r1,[r0,#2]
  strh r1,[r0,#2]
  ldr r0,=0x03007FF8
  ldrh r2,[r0]
  orr r2,r2,r1
  strh r2,[r0]
  stmfd sp!,{lr}
  msr cpsr_c,#0x9F      @ mode du jeu, pour sa grande pile, sans autre interruption
  stmfd sp!,{r4,lr}
  mov r0,r1
  ldr r3,=interruption
  mov lr,pc
  bx r3
  ldmfd sp!,{r4,lr}
  msr cpsr_c,#0x92
  ldmfd sp!,{lr}
  bx lr
.ltorg
