// Ponto de partida. Exemplo completo com 7 ambientes: projetos/001-farmacias-na-mesma-rua/composicao/cena.js
import { THREE, palco, rende, chaves, prog } from "../../../componentes-visuais/nucleo.js";
import * as W from "../../../componentes-visuais/mundo.js";
import tempos from "../narracao/tempos.json";
const M = tempos.marcas, raiz = document.getElementById("root"), L = +raiz.dataset.width, A = +raiz.dataset.height, vertical = A > L;

export function cena() {
  const s = new THREE.Scene(); W.ceu(s, "#3f8fd0", "#a9d8ea", "#ffe3b0"); W.luz(s);
  s.add(W.rua({ sul: false, sem: 5, semArvore: [-20, 20] })); return { s, c: new THREE.PerspectiveCamera(vertical ? 62 : 42, L / A, 0.1, 900) };
}

if (!window.__MINIATURA) palco({ L, A, tempos, montar: ({ renderer }) => {
  const k = cena();
  return (t, { g }) => {
    const [x, y, z] = chaves(t, [[0, -12, 2.4, 8], [tempos.duracao, 6, 6, 18]]); k.c.position.set(x, y, z); k.c.lookAt(x * 0.4, 4, -8.5); rende(renderer, k.s, k.c);
    g.placa({ x: L / 2, y: vertical ? 330 : 90, titulo: "2 números", px: 90, k: prog(t, M.dado, 0.7), ancora: "center" });
    g.legenda(t, tempos.legendas, vertical ? { y: 1250, px: 54 } : {});
  };
} });
