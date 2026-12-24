ENTRY(_start)
MEMORY
{
  rom   : ORIGIN = 0x08000000, LENGTH = 32M
  iwram : ORIGIN = 0x03000000, LENGTH = 0x6C00
  ewram : ORIGIN = 0x02000000, LENGTH = 256K
}
SECTIONS{
 .text : { KEEP(*(.crt0)) *(.text*) *(.rodata*) . = ALIGN(4); } >rom
 /DISCARD/ : { *(.ARM.exidx*) *(.ARM.extab*) *(.comment) *(.ARM.attributes) }
 .data : { __data_start = .; *(.data*) . = ALIGN(4); __data_end = .; } >ewram AT>rom
 __data_lma = LOADADDR(.data);
 .iwram : { __iw_start = .; *(.iwram*) . = ALIGN(4); __iw_end = .; } >iwram AT>rom
 __iw_lma = LOADADDR(.iwram);
 .iwbss (NOLOAD) : { __ib_start = .; *(.iwbss*) . = ALIGN(4); __ib_end = .; } >iwram
 .bss (NOLOAD) : { __bss_start = .; *(.bss*) *(COMMON) . = ALIGN(4); __bss_end = .; } >ewram
}
