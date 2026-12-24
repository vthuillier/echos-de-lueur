#!/usr/bin/env python3
"""Construit tout : python3 build.py            (GBA + web)
Premier lancement : installe zig, numpy et binaryen dans .toolchain/ (rien dans le système)."""
import subprocess as sp,sys,os,pathlib,base64,re,shutil,urllib.request
R=pathlib.Path(__file__).resolve().parent; os.chdir(R); V=R/'.toolchain/venv'; PY=V/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
run=lambda *a: sp.run([str(x) for x in a],check=True)
if not PY.exists(): run(sys.executable,'-m','venv',V); run(PY,'-m','pip','-q','install','ziglang','numpy')
WO=R/'.toolchain/node/node_modules/binaryen/bin/wasm-opt'
if not WO.exists(): sp.run('npm --prefix .toolchain/node install binaryen',shell=True,check=True)
for d in('build/src','dist'): (R/d).mkdir(parents=True,exist_ok=True)
T='TEST' if '--test' in sys.argv else ''; S='-test' if T else ''
run(PY,'tools/gen.py')
for f in(R/'src').glob('*'):   # la police est en latin-1 : œ et … ont une case à part
    t=f.read_text('utf-8')
    if f.suffix=='.c': t=t.replace('œ','\\001').replace('…','\\002').replace('../build/','../')
    (R/'build/src'/f.name).write_bytes(t.encode('latin-1','replace'))
Z=[PY,'-m','ziglang']; W=['-Wno-invalid-source-encoding','-Wno-multichar','-Wno-invalid-utf8','-std=gnu11','-ffreestanding','-fno-sanitize=all','-fno-stack-protector']+(['-DTEST'] if T else [])+[a for a in sys.argv if a.startswith('-D')]
run(*Z,'cc','-target','wasm32-freestanding','-O2',*W,'-nostdlib','-Wl,--no-entry','-Wl,-z,stack-size=65536','-o','build/game.wasm','build/src/main.c','build/src/web.c')
run('node',WO,'build/game.wasm','-O2','--asyncify','--pass-arg=asyncify-imports@env.frame','--enable-bulk-memory','--enable-nontrapping-float-to-int','--enable-sign-ext','--enable-mutable-globals','--enable-multivalue','--enable-reference-types','-o',f'build/game{S}.async.wasm')
A=['-target','thumb-freestanding-eabi','-mcpu=arm7tdmi','-O2',*W,'-fno-unwind-tables','-fno-asynchronous-unwind-tables','-c']
for s in('main.c','gba.c'): run(*Z,'cc',*A,'-mthumb','-o',f'build/{s}.o',f'build/src/{s}')
run(*Z,'cc','-target','arm-freestanding-eabi','-mcpu=arm7tdmi','-c','-o','build/crt0.o','src/crt0.s')
run(*Z,'ld.lld','-T','src/gba.ld','-o','build/game.elf','build/crt0.o','build/main.c.o','build/gba.c.o')
run(*Z,'objcopy','-O','binary','build/game.elf','build/game.gba')
# En-tête exigé par la vraie console : outil gbafix de devkitPro
fx=R/'.toolchain/gbafix'
if not fx.exists():
    urllib.request.urlretrieve('https://raw.githubusercontent.com/devkitPro/gba-tools/master/src/gbafix.c',R/'.toolchain/gbafix.c')
    run(*Z,'cc','-w','-DPACKAGE_VERSION="1"','-DPACKAGE_STRING="gbafix"','-o',fx,R/'.toolchain/gbafix.c')
out=R/('build/test.gba' if T else 'dist/echos-de-lueur.gba'); b=(R/'build/game.gba').read_bytes(); b+=b'\0'*(-len(b)%4); out.write_bytes(b); run(fx,out,'-tECHOSLUEUR','-cELUF','-mCL','-r0')
print('ROM',out.stat().st_size//1024,'Ko')
if not T:
    h=(R/'web/index.html').read_text('utf-8'); w=base64.b64encode((R/'build/game.async.wasm').read_bytes()).decode()
    (R/'dist/index.html').write_text(h.replace('/*WASM*/',w),'utf-8'); print('Web',(R/'dist/index.html').stat().st_size//1024,'Ko')
