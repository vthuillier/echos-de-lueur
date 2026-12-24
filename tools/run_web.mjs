// node tools/run_web.mjs jeu.wasm images dossier [touches: image:masque,...]   Exécute le jeu sans navigateur.
import fs from 'fs';import zlib from 'zlib';
const [,,file,N,dir,script='',shots='']=process.argv;let disk,mem,ex,st=0,n=0,k=0;
const ev=script?script.split(',').map(s=>s.split(':').map(Number)):[];const shot=new Set(shots.split(',').filter(Boolean).map(Number));
const mod=await WebAssembly.instantiate(fs.readFileSync(file),{env:{frame(){if(st==2){ex.asyncify_stop_rewind();st=0;return}st=1;ex.asyncify_start_unwind(ap)},note(){},save(p,l){disk=new Uint8Array(ex.memory.buffer,p,l).slice()},load(p,l){const d=new Uint8Array(ex.memory.buffer,p,l);d.fill(0);if(disk)d.set(disk.subarray(0,l))}}});
ex=mod.instance.exports;const ap=ex.astack();new Uint32Array(ex.memory.buffer,ap,2).set([ap+8,ap+65536]);
const crc=b=>zlib.crc32(b)>>>0;
function png(f){const s=new Uint8Array(ex.memory.buffer,ex.fb(),153600),r=Buffer.alloc(160*721);for(let y=0;y<160;y++)for(let x=0;x<240;x++)for(let c=0;c<3;c++)r[y*721+1+x*3+c]=s[(y*240+x)*4+c];
 const ch=(t,d)=>{const h=Buffer.alloc(4);h.writeUInt32BE(d.length);const b=Buffer.concat([Buffer.from(t),d]),e=Buffer.alloc(4);e.writeUInt32BE(crc(b));return Buffer.concat([h,b,e])};const i=Buffer.alloc(13);i.writeUInt32BE(240);i.writeUInt32BE(160,4);i[8]=8;i[9]=2;
 fs.writeFileSync(f,Buffer.concat([Buffer.from([137,80,78,71,13,10,26,10]),ch('IHDR',i),ch('IDAT',zlib.deflateSync(r)),ch('IEND',Buffer.alloc(0))]))}
ex.main();ex.asyncify_stop_unwind();let since=0;let T=ex.tstat?ex.tstat():0,lg=-1;const t0=Date.now();
for(n=1;n<=+N;n++){for(const[a,b]of ev)if(a==n)k=b;ex.input(k);st=2;ex.asyncify_start_rewind(ap);ex.main();if(st!=1){console.log('fin',n);break}ex.asyncify_stop_unwind();
 if(shot.has(n))png(`${dir}/w${n}.png`);
 if(T){const s=new Uint32Array(ex.memory.buffer,T,256);if(s[2]!=lg||s[10]==0xF1F1F1F1||s[12]){lg=s[2];since=n;console.log(`image ${n} but ${s[2]} carte ${s[4]} (${s[5]},${s[6]}) défaites ${s[7]} combats ${s[8]} soins ${s[11]} niveau ${lg?s[15+lg]>>16:0}`);if(s[12]){console.log('BLOQUÉ',s[12]);png(`${dir}/stuck.png`);process.exit(1)}if(s[10]){console.log('niveaux naturels avant ajustement',[...s.slice(136,136+80)].join(' '));console.log('HISTOIRE TERMINÉE, tests internes '+s[13]+'/31, annexes '+s[14].toString(2)+' étape '+s[15]+' détail '+s[60].toString(16)+' '+s[61].toString(16));png(`${dir}/end.png`);break}}else if(n-since>(+process.env.PATIENCE||45000)){console.log('SANS PROGRÈS carte',s[4],s[5],s[6],'défaites',s[7],'combats',s[8],'annexes',s[14].toString(2),'étape',s[15]);break}}
}
png(`${dir}/last.png`);console.log(n,'images en',Date.now()-t0,'ms');
