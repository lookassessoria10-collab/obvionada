import { THREE, COR, palco, rende } from "../../../componentes-visuais/nucleo.js";
import { cenaRua, cenaSimulacao } from "../composicao/cena.js";
import tempos from "../narracao/tempos.json";
const M = tempos.marcas, L = 3840, A = 2160;
palco({ L, A, tempos, montar: ({ renderer }) => {
  const R = cenaRua({ postes: [-60, -40, -24, 34, 50] }), S = cenaSimulacao();
  return (n, { g }) => {
    if (n === 0) { R.anda(3); R.f.forEach((f) => f.luz(1)); R.lv.abre(0); R.lf.abre(1); R.vaga.luz(0); R.c.fov = 44; R.c.updateProjectionMatrix(); R.c.position.set(0.75, 2.2, 10.5); R.c.lookAt(0.75, 5.0, -8.5); rende(renderer, R.s, R.c); g.placa({ x: L / 2, y: 130, titulo: "Cabe mais uma?", px: 330, ancora: "center" }); }
    if (n === 1) { S.d(M.colam + 1.2); S.c.fov = 27; S.c.updateProjectionMatrix(); S.c.position.set(0, 5.5, 25); S.c.lookAt(0, 3.4, 0); rende(renderer, S.s, S.c, true); g.placa({ x: L / 2, y: 120, titulo: "De propósito", px: 370, ancora: "center", cor: COR.vinho }); }
    if (n === 2) { R.anda(12); R.f.forEach((f, i) => f.luz(i === 3 ? 0 : 1)); R.lf.abre(0); R.vaga.luz(0); R.c.fov = 40; R.c.updateProjectionMatrix(); R.c.position.set(17.5, 2.6, 3.4); R.c.lookAt(16.4, 4.6, -8.5); rende(renderer, R.s, R.c); g.placa({ x: L / 2, y: 110, titulo: "6.355 fecharam", px: 330, ancora: "center", cor: "#a92f22" }); }
  };
} });
