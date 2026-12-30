// Núcleo: tempo, curvas, palco (HyperFrames + Three.js + Canvas 2D), placas, legendas e transições.
// Tudo é função pura de t: os quadros podem ser renderizados fora de ordem.
import * as THREE from "three";
export { THREE };

export const COR = {
  noite: "#141b34", placa: "#1a459c", placaEsc: "#12327a", cal: "#f8f3e6", amarelo: "#ffc22e",
  goiaba: "#f2603c", azul: "#2f7de1", verde: "#1f9d68", vinho: "#7c2140", asfalto: "#3b3a4d", cinza: "#8d8fa6",
};
export const FONTE = "Archivo Estudio";

export const lim = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const mix = (a, b, k) => a + (b - a) * k;
export const prog = (t, i, d = 0.6) => lim((t - i) / d);
export const suave = (k) => k * k * (3 - 2 * k);
export const sai = (k) => 1 - Math.pow(1 - k, 4);
export const mola = (k) => (k <= 0 ? 0 : k >= 1 ? 1 : 1 + Math.pow(2, -9 * k) * Math.sin((k * 9 - 0.75) * 2.094));
export const entra = (t, i, d = 0.6) => sai(prog(t, i, d));
export const vai = (t, i, d = 1) => suave(prog(t, i, d));
export function sorte(sem) { let a = sem >>> 0; return () => { a = (a + 0x6d2b79f5) | 0; let x = Math.imul(a ^ (a >>> 15), 1 | a); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296; }; }
/** Interpola quadros-chave [[t, v1, v2...], ...] com suavização entre eles. */
export function chaves(t, ks, curva = suave) {
  if (t <= ks[0][0]) return ks[0].slice(1);
  for (let i = 1; i < ks.length; i++) if (t < ks[i][0]) { const k = curva((t - ks[i - 1][0]) / (ks[i][0] - ks[i - 1][0])); return ks[i].slice(1).map((v, j) => mix(ks[i - 1][j + 1], v, k)); }
  return ks.at(-1).slice(1);
}
export const milhar = (n) => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".");

/** Grafismos 2D. Cada texto registra sua caixa em `caixas` para o controle de qualidade. */
export class Grafismo {
  constructor(ctx, L, A) { this.c = ctx; this.L = L; this.A = A; this.caixas = []; }
  limpa() { this.c.setTransform(1, 0, 0, 1, 0, 0); this.c.globalAlpha = 1; this.c.clearRect(0, 0, this.L, this.A); this.caixas = []; }
  fonte(px, peso = 700, larg = "normal") { this.c.font = `${peso} ${px}px "${FONTE}"`; this.c.fontStretch = larg; }
  texto(s, x, y, { px = 48, peso = 700, larg = "normal", cor = COR.cal, alinha = "left", a = 1, id = null, sombra = 0 } = {}) {
    const c = this.c; if (a <= 0.01) return 0;
    c.save(); this.fonte(px, peso, larg); c.globalAlpha *= a; c.textAlign = alinha; c.textBaseline = "alphabetic"; c.fillStyle = cor;
    if (sombra) { c.shadowColor = "rgba(12,16,34,.75)"; c.shadowBlur = sombra; }
    c.fillText(s, x, y); const w = c.measureText(s).width; const m = c.getTransform();
    const x0 = alinha === "center" ? x - w / 2 : alinha === "right" ? x - w : x;
    if (a > 0.5) { const p = m.transformPoint({ x: x0, y: y - px * 0.74 }), q = m.transformPoint({ x: x0 + w, y: y + px * 0.2 }); this.caixas.push({ s, id: id ?? s, x: p.x, y: p.y, w: q.x - p.x, h: q.y - p.y }); }
    c.restore(); return w;
  }
  mede(s, px, peso, larg) { this.fonte(px, peso, larg); return this.c.measureText(s).width; }
  ret(x, y, w, h, r, cor, a = 1) { const c = this.c; c.save(); c.globalAlpha *= a; c.fillStyle = cor; c.beginPath(); c.roundRect(x, y, w, h, r); c.fill(); c.restore(); }
  /** Placa de rua esmaltada: a assinatura gráfica do canal. k = entrada (0..1), s = saída (0..1). */
  placa({ x, y, titulo, sub = "", px = 84, k = 1, s = 0, ancora = "left", cor = COR.placa, corTitulo = COR.cal }) {
    if (k <= 0 || s >= 1) return; const nCx = this.caixas.length, c = this.c, pad = px * 0.42, spx = Math.max(26, px * 0.36);
    const w = Math.max(this.mede(titulo, px, 800, "expanded"), sub ? this.mede(sub, spx, 500) : 0) + pad * 2, h = px * 1.32 + (sub ? spx * 1.5 : px * 0.16) + pad * 0.3;
    const X = ancora === "center" ? x - w / 2 : ancora === "right" ? x - w : x;
    c.save(); // a placa gira presa no parafuso superior, como se tivesse sido pendurada
    c.translate(X + w / 2, y); c.rotate((1 - mola(k)) * 0.16); c.scale(1, mix(0.2, 1, sai(k))); c.translate(-w / 2, mix(-30, 0, sai(k)) - s * 40); c.globalAlpha *= lim(k * 5) * (1 - s);
    c.shadowColor = "rgba(10,14,32,.45)"; c.shadowBlur = 28; c.shadowOffsetY = 12; this.ret(0, 0, w, h, 14, cor); c.shadowColor = "transparent";
    c.strokeStyle = COR.cal; c.lineWidth = 4; c.beginPath(); c.roundRect(10, 10, w - 20, h - 20, 7); c.stroke();
    c.fillStyle = COR.cal; for (const px0 of [w * 0.12, w * 0.88]) { c.beginPath(); c.arc(px0, 10, 7, 0, 7); c.fill(); }
    this.texto(titulo, w / 2, pad * 0.3 + px * (sub ? 1.0 : 1.03), { px, peso: 800, larg: "expanded", cor: corTitulo, alinha: "center" });
    if (sub) this.texto(sub, w / 2, pad * 0.3 + px * 1.06 + spx * 1.2, { px: spx, peso: 500, alinha: "center" });
    if (k < 0.3) this.caixas.length = nCx; // ainda desdobrando: medida não representa a leitura
    c.restore(); return { x: X, y, w, h };
  }
  fonteDado(txt, a = 1) { if (a <= 0.01) return; const w = this.mede(txt, 24, 500); this.ret(56, 32, w + 32, 46, 8, "rgba(16,21,43,.78)", a); this.texto(txt, 72, 64, { px: 24, peso: 500, a, cor: COR.cal, id: "fonte" }); }
  legenda(t, legs, { y, px = 46, maxL } = {}) {
    const l = legs.find((l) => t >= l.ini && t < l.fim); if (!l) return; const c = this.c;
    const w = this.mede(l.txt, px, 650), W = w + 52, H = px * 1.62, X = this.L / 2, Y = y ?? this.A - 118, k = lim((t - l.ini) / 0.1);
    c.save(); c.globalAlpha = mix(0.7, 1, k); this.ret(X - W / 2, Y - H * 0.69, W, H, 12, "rgba(16,21,43,.86)"); this.texto(l.txt, X, Y, { px, peso: 650, alinha: "center", id: "legenda" }); c.restore();
  }
  /** Transição-assinatura: porta de enrolar desce e sobe. centro = instante do corte. */
  porta(t, centro, d = 0.42) {
    const k = t < centro ? 1 - suave(lim((centro - t) / d)) : 1 - suave(lim((t - centro) / d)); if (k <= 0) return;
    const c = this.c, H = this.A * k, n = 18, p = this.A / n; c.save(); c.beginPath(); c.rect(0, 0, this.L, H); c.clip();
    for (let i = 0; i <= n; i++) { const y = H - (i + 1) * p, g = c.createLinearGradient(0, y, 0, y + p); g.addColorStop(0, "#5d6379"); g.addColorStop(0.35, "#aeb3c4"); g.addColorStop(0.8, "#7f859a"); g.addColorStop(1, "#3c4157"); c.fillStyle = g; c.fillRect(0, y, this.L, p + 1); }
    c.fillStyle = "#2a2f45"; c.fillRect(0, H - 26, this.L, 26); c.fillStyle = COR.amarelo; c.fillRect(this.L / 2 - 90, H - 20, 180, 12); c.restore();
  }
}

/** Monta o palco. montar({THREE, tempos}) deve devolver desenhar(t, {renderer, g}). */
export function palco({ L = 1920, A = 1080, tempos, montar }) {
  window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {};
  const tela = document.getElementById("mundo"), over = document.getElementById("grafica");
  for (const c of [tela, over]) { c.width = L; c.height = A; }
  const renderer = new THREE.WebGLRenderer({ canvas: tela, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(L, A, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.shadowMap.autoUpdate = false;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.12;
  const g = new Grafismo(over.getContext("2d"), L, A); let desenhar = null, ultimo = 0;
  const em = (t) => { ultimo = t; if (!desenhar) return; g.limpa(); desenhar(t, { renderer, g }); };
  window.__estudio = { em, g, tempos };
  window.addEventListener("hf-seek", (e) => em(e.detail.time));
  window.__hf.buildReady.estudio = (async () => {
    await Promise.all([400, 500, 650, 700, 800].map((p) => document.fonts.load(`${p} 40px "${FONTE}"`)));
    desenhar = await montar({ THREE, tempos, renderer, L, A }); em(ultimo); window.__estudio.pronto = true;
  })();
}
/** Renderiza uma cena; a sombra só é recalculada quando muda (caro sem GPU). */
export function rende(renderer, cena, camera, sombraViva = false) {
  renderer.shadowMap.needsUpdate = sombraViva || !cena.userData.sombraPronta; cena.userData.sombraPronta = true; renderer.render(cena, camera);
}
export const projeta = (v, cam, L, A) => { const p = v.clone().project(cam); return { x: (p.x + 1) * L / 2, y: (1 - p.y) * A / 2 }; };
