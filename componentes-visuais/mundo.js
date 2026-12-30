// Peças 3D reutilizáveis: prédios, farmácias, pessoas, carros, árvores, postes, luz e céu.
import { THREE, COR, FONTE, sorte, lim, mix } from "./nucleo.js";
const G = {}, geo = (k, f) => (G[k] ??= f());
const caixa = () => geo("cx", () => new THREE.BoxGeometry(1, 1, 1));
export const mat = (cor, o = {}) => new THREE.MeshLambertMaterial({ color: cor, ...o });
export const basico = (cor, o = {}) => new THREE.MeshBasicMaterial({ color: cor, ...o });
export function bloco(pai, x, y, z, l, a, p, m, sombra = true) { const b = new THREE.Mesh(caixa(), m); b.scale.set(l, a, p); b.position.set(x, y, z); b.castShadow = b.receiveShadow = sombra; pai.add(b); return b; }
export function textura(l, a, f) { const c = document.createElement("canvas"); c.width = l; c.height = a; f(c.getContext("2d"), l, a); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; }

export function ceu(cena, cima, meio, baixo) {
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new THREE.Color(cima) }, b: { value: new THREE.Color(meio) }, c: { value: new THREE.Color(baixo) } },
    vertexShader: "varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
    fragmentShader: "varying vec3 p;uniform vec3 a,b,c;void main(){float h=normalize(p).y;vec3 k=h>.16?mix(b,a,smoothstep(.16,.62,h)):mix(c,b,smoothstep(-.02,.16,h));gl_FragColor=vec4(k,1.);\n#include <colorspace_fragment>\n}" });
  const e = new THREE.Mesh(new THREE.SphereGeometry(400, 24, 16), m); cena.add(e); cena.fog = new THREE.Fog(baixo, 60, 260); return m;
}
export function luz(cena, { sol = "#ffd9a8", forca = 2.6, dir = [-30, 38, 34], ceuCor = "#9fb4e8", chao = "#8a6a5c", amb = 1.5, area = 46, alvo = [0, 0, 0] } = {}) {
  const h = new THREE.HemisphereLight(ceuCor, chao, amb), d = new THREE.DirectionalLight(sol, forca); d.position.set(dir[0] + alvo[0], dir[1], dir[2] + alvo[2]); d.target.position.set(...alvo); d.castShadow = true;
  d.shadow.mapSize.set(4096, 4096); Object.assign(d.shadow.camera, { left: -area, right: area, top: area, bottom: -area, near: 1, far: 160 }); d.shadow.bias = -0.0006; d.shadow.normalBias = 0.05; d.shadow.radius = 2.5; cena.add(h, d, d.target); return { h, d };
}

export function letreiro(txt, fundo, frente = "#fff", icone = "mais", l = 1024, a = 190) {
  return textura(l, a, (c) => { c.fillStyle = fundo; c.fillRect(0, 0, l, a); c.fillStyle = frente; const r = a * 0.29, x = a * 0.62, y = a / 2;
    if (icone === "mais") { c.fillRect(x - r, y - r * 0.34, r * 2, r * 0.68); c.fillRect(x - r * 0.34, y - r, r * 0.68, r * 2); }
    if (icone === "pilula") { c.save(); c.translate(x, y); c.rotate(-0.7); c.beginPath(); c.roundRect(-r * 1.15, -r * 0.5, r * 2.3, r, r * 0.5); c.fill(); c.fillStyle = fundo; c.fillRect(-3, -r * 0.5, 6, r); c.restore(); }
    if (icone === "folha") { c.beginPath(); c.moveTo(x - r, y + r); c.quadraticCurveTo(x - r, y - r, x + r, y - r); c.quadraticCurveTo(x + r, y + r, x - r, y + r); c.fill(); }
    if (icone === "gota") { c.beginPath(); c.moveTo(x, y - r * 1.15); c.quadraticCurveTo(x + r * 1.5, y + r, x, y + r); c.quadraticCurveTo(x - r * 1.5, y + r, x, y - r * 1.15); c.fill(); }
    let px = a * 0.6; c.textBaseline = "middle"; c.fontStretch = "expanded"; do { c.font = `800 ${px}px "${FONTE}"`; px -= 2; } while (c.measureText(txt).width > l - a * 1.35); c.fillStyle = frente; c.fillText(txt, a * 1.12, y + a * 0.03); });
}
const FACH = ["#e58a5f", "#e6b64c", "#6fa38c", "#5c86b8", "#e9dcc0", "#c96f6a", "#a3b36a", "#d8a7a0", "#8f86b5"];

/** Prédio comercial brasileiro de bairro: platibanda, janelas, toldo, caixa-d'água. Frente em +z. */
export function predio(l, r, { terreo = "loja", andares } = {}) {
  const g = new THREE.Group(), n = andares ?? 1 + Math.floor(r() * 3), h0 = 3.6, hA = 2.9, H = h0 + (n - 1) * hA, P = 9, cor = FACH[Math.floor(r() * FACH.length)], mc = mat(cor), claro = mat("#f3ead8"), vid = mat("#33415f"), esc = mat("#4a4860");
  if (n > 1) bloco(g, 0, h0 + (H - h0) / 2, -P / 2, l, H - h0, P, mc);
  if (terreo === "loja") { bloco(g, 0, h0 / 2, -P / 2, l, h0, P, mc);
    const porta = r() < 0.5; bloco(g, porta ? -l * 0.14 : 0, 1.35, 0.03, l * (porta ? 0.56 : 0.8), 2.3, 0.1, r() < 0.45 ? mat("#8a90a5") : vid, false); if (porta) bloco(g, l * 0.32, 1.2, 0.03, 1.1, 2.3, 0.12, esc, false);
    const t = new THREE.Mesh(caixa(), mat(["#c94f3d", "#2f6b57", "#d9a032", "#3f5f97"][Math.floor(r() * 4)])); t.scale.set(l * 0.88, 0.1, 1.5); t.position.set(0, 2.95, 0.7); t.rotation.x = 0.3; t.castShadow = true; g.add(t); }
  bloco(g, 0, H + 0.35, 0.06, l + 0.1, 0.9, 0.3, claro);
  for (let i = 1; i < n; i++) { const q = Math.max(2, Math.round(l / 2.4)); for (let j = 0; j < q; j++) { const x = (j - (q - 1) / 2) * (l / q), y = h0 + (i - 1) * hA + 1.5; bloco(g, x, y, 0.03, 1.25, 1.5, 0.1, claro, false); const acesa = r() < 0.4; bloco(g, x, y, 0.07, 1.02, 1.28, 0.08, acesa ? basico("#ffcf7a") : vid, false); if (r() < 0.25) bloco(g, x, y - 1.1, 0.3, 0.8, 0.5, 0.5, claro); } }
  const cx = new THREE.Mesh(geo("agua", () => new THREE.CylinderGeometry(0.8, 0.65, 1.1, 14)), mat("#2e6fc0")); cx.position.set((r() - 0.5) * l * 0.6, H + 0.9, -3 - r() * 3); cx.castShadow = true; g.add(cx); g.userData = { l, H }; return g;
}
const PROD = ["#f2603c", "#2f7de1", "#ffc22e", "#1f9d68", "#f8f3e6", "#e88fb0", "#7a5cc0"];
/** Farmácia com interior iluminado. luz(0..1) acende letreiro, vitrine e calçada. */
export function farmacia({ nome = "FARMÁCIA", cor = COR.azul, icone = "mais", l = 9, sem = 1, andares = 1, reflexo = true } = {}) {
  const g = new THREE.Group(), r = sorte(sem), h = 4.4, P = 7, casca = mat("#f3efe6"), acende = [];
  const ac = (m, apag) => { acende.push([m, m.color.clone(), new THREE.Color(apag)]); return m; };
  bloco(g, 0, h / 2, -P, l, h, 0.3, casca); for (const s of [-1, 1]) bloco(g, s * (l / 2 - 0.12), h / 2, -P / 2, 0.25, h, P, casca); bloco(g, 0, h - 0.1, -P / 2, l, 0.3, P, casca);
  bloco(g, 0, 1.7, -P + 0.25, l - 0.5, 3.4, 0.1, ac(basico("#fdf6e2"), "#1d2238"), false); bloco(g, 0, 0.04, -P / 2, l - 0.4, 0.08, P, ac(basico("#e9e2cf"), "#191d31"), false); bloco(g, 0, 3.28, -P / 2, l - 0.4, 0.05, P - 0.2, ac(basico("#ffffff"), "#1a1f35"), false);
  for (const s of [-1, 1]) bloco(g, s * (l / 2 - 0.3), 1.65, -P / 2, 0.08, 3.2, P - 0.3, ac(basico("#efe7d3"), "#1b2036"), false);
  // prateleiras com produtos instanciados
  const itens = []; for (let p = 0; p < 4; p++) for (let i = 0; i < Math.floor((l - 1) / 0.36); i++) itens.push([-l / 2 + 0.65 + i * 0.36, 0.75 + p * 0.68, -P + 0.6]); for (const gx of [-l * 0.2, l * 0.2]) for (let p = 0; p < 3; p++) for (let i = 0; i < 9; i++) itens.push([gx, 0.35 + p * 0.5, -P + 2.2 + i * 0.36, 1]);
  const mp = basico("#fff"), im = new THREE.InstancedMesh(caixa(), mp, itens.length), o = new THREE.Object3D(); itens.forEach(([x, y, z, gd], i) => { o.position.set(x, y, z); o.scale.set(gd ? 0.7 : 0.26, 0.3 + r() * 0.16, 0.26); o.updateMatrix(); im.setMatrixAt(i, o.matrix); im.setColorAt(i, new THREE.Color(PROD[Math.floor(r() * PROD.length)])); }); g.add(im); ac(mp, "#23283f");
  for (let p = 0; p < 4; p++) bloco(g, 0, 0.56 + p * 0.68, -P + 0.6, l - 0.8, 0.05, 0.5, ac(basico("#cfd6e2"), "#1d2239"), false);
  // fachada
  const mCor = ac(basico(cor), new THREE.Color(cor).multiplyScalar(0.22)); bloco(g, 0, 4.05, 0.12, l, 1.5, 0.5, mCor); for (const s of [-1, 1]) bloco(g, s * (l / 2 - 0.18), 1.7, 0.02, 0.36, 3.4, 0.36, mCor);
  const ml = ac(basico("#ffffff", { map: letreiro(nome, cor, "#fff", icone) }), "#30344a"), le = new THREE.Mesh(new THREE.PlaneGeometry(l * 0.9, l * 0.9 * 0.1855), ml); if (l * 0.9 * 0.1855 > 1.4) le.scale.setScalar(1.4 / (l * 0.9 * 0.1855)); le.position.set(0, 4.05, 0.39); g.add(le);
  const vidro = new THREE.Mesh(new THREE.PlaneGeometry(l - 0.7, 3.2), basico("#bcd3f2", { transparent: true, opacity: 0.1, depthWrite: false })); vidro.position.set(0, 1.65, 0.02); g.add(vidro); for (const x of [-l * 0.17, l * 0.17]) bloco(g, x, 1.65, 0.03, 0.09, 3.25, 0.12, casca, false);
  if (andares > 1) { const s = predio(l, r, { andares, terreo: "x" }); s.position.y = 1.25; g.add(s); }
  if (reflexo) { const m = basico("#ffe9bd", { transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, map: textura(256, 128, (c, a, b) => { const d = c.createLinearGradient(0, 0, 0, b); d.addColorStop(0, "rgba(255,255,255,.55)"); d.addColorStop(1, "rgba(255,255,255,0)"); c.fillStyle = d; c.beginPath(); c.moveTo(a * 0.14, 0); c.lineTo(a * 0.86, 0); c.lineTo(a, b); c.lineTo(0, b); c.fill(); }) }); m.fog = false; const q = new THREE.Mesh(new THREE.PlaneGeometry(l * 1.35, 6), m); q.rotation.x = -Math.PI / 2; q.position.set(0, 0.06, 3.1); g.add(q); g.userData.poca = m; }
  g.luz = (k) => { for (const [m, on, off] of acende) m.color.copy(off).lerp(on, k); if (g.userData.poca) g.userData.poca.opacity = k * 0.75; }; g.luz(1); g.userData.l = l; return g;
}

/** Multidão instanciada; por(i, t) -> [x, y, z, escala, giro] ; cor(i) opcional por quadro. */
export function multidao(n, sem = 5, cores = ["#f2603c", "#2f7de1", "#ffc22e", "#1f9d68", "#f8f3e6", "#c96f9a", "#5a4a8a"]) {
  const r = sorte(sem), g = new THREE.Group(), pele = ["#8d5a3b", "#c68a5e", "#e6b48d", "#5f3b28", "#d79f74"], mk = (geo) => { const m = new THREE.InstancedMesh(geo, mat("#fff"), n); m.frustumCulled = false; g.add(m); return m; };
  const corpo = mk(geo("cp", () => { const c = new THREE.CapsuleGeometry(0.23, 0.62, 3, 8); c.translate(0, 0.95, 0); return c; })), cab = mk(geo("cb", () => { const c = new THREE.SphereGeometry(0.19, 9, 7); c.translate(0, 1.66, 0); return c; })), per = mk(geo("pr", () => { const c = new THREE.BoxGeometry(0.3, 0.62, 0.2); c.translate(0, 0.31, 0); return c; }));
  for (let i = 0; i < n; i++) { corpo.setColorAt(i, new THREE.Color(cores[Math.floor(r() * cores.length)])); cab.setColorAt(i, new THREE.Color(pele[Math.floor(r() * 5)])); per.setColorAt(i, new THREE.Color(["#2b3150", "#4b4a5c", "#6d5a4a"][Math.floor(r() * 3)])); }
  const o = new THREE.Object3D(), k = new THREE.Color();
  g.pose = (f) => { for (let i = 0; i < n; i++) { const [x, y, z, s = 1, ry = 0] = f(i); o.position.set(x, y, z); o.scale.setScalar(Math.max(s, 0.0001)); o.rotation.y = ry; o.updateMatrix(); for (const m of [corpo, cab, per]) m.setMatrixAt(i, o.matrix); } for (const m of [corpo, cab, per]) m.instanceMatrix.needsUpdate = true; };
  g.pinta = (f) => { for (let i = 0; i < n; i++) corpo.setColorAt(i, k.set(f(i))); corpo.instanceColor.needsUpdate = true; }; g.sombra = () => { corpo.castShadow = true; }; return g;
}
export function carro(cor) { const g = new THREE.Group(), m = mat(cor), v = mat("#26304a"); bloco(g, 0, 0.62, 0, 4, 0.62, 1.75, m); bloco(g, -0.15, 1.15, 0, 2.2, 0.6, 1.55, v); bloco(g, -0.15, 1.48, 0, 1.9, 0.1, 1.5, m); const c = geo("rd", () => new THREE.CylinderGeometry(0.34, 0.34, 0.22, 14)); for (const x of [-1.25, 1.25]) for (const z of [-0.85, 0.85]) { const w = new THREE.Mesh(c, mat("#1c1f2e")); w.rotation.x = Math.PI / 2; w.position.set(x, 0.34, z); g.add(w); } for (const z of [-0.55, 0.55]) { bloco(g, 2.0, 0.68, z, 0.06, 0.2, 0.35, basico("#fff3c4"), false); bloco(g, -2.0, 0.68, z, 0.06, 0.2, 0.35, basico("#ff4a3a"), false); } return g; }
export function arvore(r) { const g = new THREE.Group(), t = new THREE.Mesh(geo("tr", () => new THREE.CylinderGeometry(0.13, 0.2, 2.6, 7)), mat("#6b4a3a")); t.position.y = 1.3; t.castShadow = true; g.add(t); const c = geo("fl", () => new THREE.IcosahedronGeometry(1, 1)), m = [mat("#3f7d4e"), mat("#2f6a49"), mat("#5a9450")]; for (let i = 0; i < 6; i++) { const f = new THREE.Mesh(c, m[i % 3]); f.position.set((r() - 0.5) * 1.8, 3 + r() * 1.3, (r() - 0.5) * 1.8); f.scale.setScalar(0.7 + r() * 0.55); f.castShadow = true; g.add(f); } return g; }

/** Rua completa ao longo de x. lotes: [{x, obj}] ocupam a calçada norte; o resto é preenchido com prédios. */
export function rua({ de = -60, ate = 60, lotes = [], sem = 3, sul = true, semArvore = null, postes = null } = {}) {
  const g = new THREE.Group(), r = sorte(sem), comp = ate - de, cx = (de + ate) / 2;
  bloco(g, cx, -0.12, 0, comp, 0.1, 9, mat(COR.asfalto)); for (let x = de; x < ate; x += 4) bloco(g, x, -0.06, 0, 2, 0.02, 0.16, mat("#e9c65a"), false);
  const piso = textura(256, 256, (c) => { c.fillStyle = "#d9d2c3"; c.fillRect(0, 0, 256, 256); c.strokeStyle = "#5a5766"; c.lineWidth = 34; for (const y of [64, 192]) { c.beginPath(); for (let x = -10; x <= 266; x += 4) c.lineTo(x, y + Math.sin((x / 256) * 6.283) * 26); c.stroke(); } c.fillStyle = "rgba(60,55,70,.10)"; for (let i = 0; i < 256; i += 16) { c.fillRect(i, 0, 2, 256); c.fillRect(0, i, 256, 2); } }); piso.wrapS = piso.wrapT = THREE.RepeatWrapping; piso.repeat.set(comp / 4, 1);
  for (const s of [-1, 1]) { const c = new THREE.Mesh(new THREE.PlaneGeometry(comp, 4), mat("#fff", { map: piso })); c.rotation.x = -Math.PI / 2; c.position.set(cx, 0.03, s * 6.5); c.receiveShadow = true; g.add(c); bloco(g, cx, -0.03, s * 4.55, comp, 0.12, 0.2, mat("#a7a3a6")); bloco(g, cx, -0.12, s * 18, comp, 0.12, 19, mat("#8b8290")); }
  const ocup = lotes.map((l) => [l.x - l.obj.userData.l / 2, l.x + l.obj.userData.l / 2]).sort((a, b) => a[0] - b[0]); for (const l of lotes) { l.obj.position.set(l.x, 0, -8.5); g.add(l.obj); }
  const enche = (z, giro, oc) => { let x = de; while (x < ate) { const prox = oc.find((o) => o[1] > x + 0.01); if (prox && prox[0] <= x + 0.02) { x = prox[1]; continue; } let l = 5.5 + r() * 3.5; const fim = prox ? prox[0] : ate; if (fim - x - l < 4) l = fim - x; const p = predio(l, r); p.position.set(x + l / 2, 0, z); p.rotation.y = giro; g.add(p); x += l; } };
  enche(-8.5, 0, ocup); if (sul) enche(8.5, Math.PI, []);
  for (let x = de + 7; x < ate; x += 15) { const a = arvore(r), ax = x + r() * 2; if (semArvore && ax > semArvore[0] && ax < semArvore[1]) continue; a.position.set(ax, 0, 5.4); g.add(a); }
  // postes e fiação, como em qualquer bairro brasileiro
  const mp = mat("#b9b2ab"), mf = new THREE.LineBasicMaterial({ color: "#20223a" }); const ps = postes ?? Array.from({ length: Math.floor((ate - de - 2) / 16) + 1 }, (_, i) => de + 2 + i * 16); for (let q = 0; q < ps.length; q++) { const x = ps[q], vao = (ps[q + 1] ?? x + 16) - x; bloco(g, x, 4.2, -5, 0.26, 8.4, 0.26, mp); bloco(g, x, 7.8, -5, 0.14, 0.14, 2, mp); for (let f = 0; f < 5; f++) { const pts = []; for (let i = 0; i <= 10; i++) pts.push(new THREE.Vector3(x + (vao / 10) * i, 7.85 - (f > 2 ? 1.4 : 0) - Math.sin((i / 10) * Math.PI) * (0.4 + f * 0.09), -5 + (f % 3 - 1) * 0.8)); g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), mf)); } }
  return g;
}
