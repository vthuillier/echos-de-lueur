// node tools/ecoute.mjs jeu-de-test.wasm dossier secondes [m:numéro | b:numéro ...]   Écrit des morceaux en .wav.
// m : musiques, dans l'ordre de tools/musique.py. b : bruitages, voir ecoute_bruit dans src/moteur/bruitages.c.
import fs from 'fs';
const [, , fichier, dossier, secondes, ...quoi] = process.argv;
const module = new WebAssembly.Module(fs.readFileSync(fichier));
const CADENCE = 44100, N = CADENCE / 60;
for (const q of quoi) {
  const ex = new WebAssembly.Instance(module, { env: { frame() {}, save() {}, load() {} } }).exports;
  const [genre, n] = q.split(':');
  ex.cadence(CADENCE);
  genre === 'm' ? ex.ecoute(+n) : ex.ecoute_bruit(+n);
  const total = Math.round(secondes * 60), wav = Buffer.alloc(44 + total * N * 4);
  wav.write('RIFF', 0); wav.writeUInt32LE(36 + total * N * 4, 4); wav.write('WAVEfmt ', 8);
  wav.writeUInt32LE(16, 16); wav.writeUInt16LE(1, 20); wav.writeUInt16LE(2, 22); wav.writeUInt32LE(CADENCE, 24);
  wav.writeUInt32LE(CADENCE * 4, 28); wav.writeUInt16LE(4, 32); wav.writeUInt16LE(16, 34);
  wav.write('data', 36); wav.writeUInt32LE(total * N * 4, 40);
  let o = 44;
  for (let i = 0; i < total; i++) {
    const p = ex.son(N), g = new Float32Array(ex.memory.buffer, p, N), d = new Float32Array(ex.memory.buffer, p + 8192, N);
    for (let k = 0; k < N; k++) {
      wav.writeInt16LE(Math.max(-32768, Math.min(32767, g[k] * 32767)), o);
      wav.writeInt16LE(Math.max(-32768, Math.min(32767, d[k] * 32767)), o + 2);
      o += 4;
    }
  }
  fs.writeFileSync(`${dossier}/${genre}${n.padStart(2, '0')}.wav`, wav);
}
