// ============================================================
// APP: o funcionamento da página (modos de estudo, quiz, progresso)
// Os dados das artérias ficam em dados.js
// ============================================================
{
if (typeof ARVORE === 'undefined' || typeof SEGMENTOS_AORTA === 'undefined') {
  document.getElementById('panel').innerHTML = '<h2>Erro no dados.js</h2><p class="sub">Tem algum erro de digitação no arquivo dados.js (geralmente uma vírgula, aspas ou colchete faltando). Abra o console do navegador (F12) para ver a linha do erro.</p>';
  throw new Error('dados.js não carregou');
}
const ROOT = ARVORE, SEG = SEGMENTOS_AORTA;
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const rnd = a => a[Math.floor(Math.random() * a.length)];
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

// Achata a árvore
const ALL = [];
(function walk(n, pai, cam) {
  const c = cam.concat(n.nome);
  n.pai = pai; n.cam = c; ALL.push(n);
  n.ramos.forEach(r => walk(r, n, c));
})(ROOT, null, []);
const byName = Object.fromEntries(ALL.map(n => [n.nome, n]));
const segDe = {}; for (const [s, l] of Object.entries(SEG)) l.forEach(a => segDe[a] = s);
const origem = n => n.pai === ROOT ? segDe[n.nome] : n.pai.nome;
const PAIS = ALL.filter(n => n.ramos.length >= 2 && n !== ROOT);

// Progresso
let prog = {};
try { prog = JSON.parse(localStorage.getItem('arterias-prog') || '{}'); } catch (e) {}
const save = () => { try { localStorage.setItem('arterias-prog', JSON.stringify(prog)); } catch (e) {} };
function reg(k, ok) { const p = prog[k] ||= { a: 0, e: 0 }; ok ? p.a++ : p.e++; save(); stats(); }
const peso = k => { const p = prog[k] || { a: 0, e: 0 }; return Math.max(0.2, 1 + 3 * p.e - Math.min(p.a, 3) * 0.25 - (p.a > p.e + 2 ? 0.6 : 0)); };
function pick(list, key) {
  const w = list.map(x => peso(key(x))), t = w.reduce((a, b) => a + b, 0);
  let r = Math.random() * t;
  for (let i = 0; i < list.length; i++) { r -= w[i]; if (r <= 0) return list[i]; }
  return list[list.length - 1];
}
function stats() {
  const v = Object.values(prog), a = v.reduce((s, p) => s + p.a, 0), e = v.reduce((s, p) => s + p.e, 0);
  $('#sResp').textContent = a + e;
  $('#sPct').textContent = a + e ? Math.round(100 * a / (a + e)) + '%' : '–';
  $('#sDom').textContent = v.filter(p => p.a >= 2 && p.a > 2 * p.e).length;
  const ruins = Object.entries(prog).filter(([, p]) => p.e).sort((x, y) => (y[1].e - y[1].a / 2) - (x[1].e - x[1].a / 2)).slice(0, 6);
  const nomes = { origem: 'Origem', ramo: 'Ramos', seg: 'Segmento', flash: 'Flashcard', trajeto: 'Trajeto', escrever: 'Escrever' };
  $('#weak').innerHTML = ruins.length ? ruins.map(([k, p]) => {
    const [t, n] = k.split(':'); const pct = Math.round(100 * p.a / (p.a + p.e));
    return `<div class="bar"><span><b>${esc(n)}</b> · ${esc(nomes[t] || t)}</span><span title="${pct}% de acerto"><div><i style="width:${pct}%"></i></div></span></div>`;
  }).join('') : '<p class="empty">Nada ainda. Os itens que você errar aparecem aqui, e voltam mais vezes nos quizzes.</p>';
}

// Comparar resposta digitada
const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
  .replace(/\b(arterias|arteria|art\.?|a\.|ramos|ramo)(?=\s|$)/g, ' ').replace(/[()\/.,]/g, ' ').split(/\s+/).filter(Boolean);
const STOP = new Set(['da', 'de', 'do', 'dos', 'das', 'e']);
function bate(dig, certo) {
  const d = norm(dig); if (!d.length) return false;
  const alts = [certo, ...(certo.match(/\(([^)]+)\)/g) || []).map(x => x.slice(1, -1))];
  return alts.some(alt => {
    const c = norm(alt.replace(/\([^)]*\)/g, '')).filter(w => !STOP.has(w));
    const dd = d.filter(w => !STOP.has(w));
    return dd.length === c.length && dd.every((w, i) => c[i].startsWith(w) && (w.length >= 3 || w === c[i]));
  });
}

// ---------- Modos ----------
let modo = 'arvore', foco = ROOT, busca = '';
const P = () => $('#panel');

function arvore() {
  const q = norm(busca).join(' ');
  const casa = n => !q || norm(n.nome + ' ' + n.nota).join(' ').includes(q);
  const temCasa = n => casa(n) || n.ramos.some(temCasa);
  const li = n => {
    if (!temCasa(n)) return '';
    const txt = `<span class="nm">${casa(n) && q ? '<mark>' + esc(n.nome) + '</mark>' : esc(n.nome)}</span>${n.nota ? `<span class="nt">${esc(n.nota)}</span>` : ''}`;
    if (!n.ramos.length) return `<li class="leaf">${txt}</li>`;
    return `<li><details open><summary>${txt}</summary><ul>${n.ramos.map(li).join('')}</ul></details></li>`;
  };
  const base = q ? ROOT : foco;
  P().innerHTML = `
    <h2>${esc(base === ROOT ? 'Árvore completa' : foco.nome)}</h2>
    <p class="sub">${base === ROOT ? 'Todos os ramos, na ordem em que saem (de proximal para distal).' : esc(foco.nota || 'Ramos na ordem em que saem.')}</p>
    <div class="crumbs">${q ? '' : foco.cam.slice(0, -1).map(c => `<button data-f="${esc(c)}">${esc(c)}</button> ›`).join(' ')}</div>
    <div class="tools"><input type="search" id="busca" placeholder="Buscar artéria (ex.: cística, glútea)" value="${esc(busca)}" aria-label="Buscar artéria">
    ${foco !== ROOT && !q ? '<button class="btn alt" data-f="Aorta">Ver tudo</button>' : ''}</div>
    <div class="tree"><ul>${li(base)}</ul></div>`;
  const b = $('#busca');
  b.oninput = () => { busca = b.value; arvore(); const nb = $('#busca'); nb.focus(); nb.setSelectionRange(nb.value.length, nb.value.length); };
}

function novaQuestao() {
  const tipo = rnd(['origem', 'origem', 'ramo', 'seg']);
  if (tipo === 'origem') {
    const cands = ALL.filter(n => n !== ROOT);
    const n = pick(cands, x => 'origem:' + x.nome), cert = origem(n);
    const pool = [...new Set(cands.map(origem))].filter(x => x !== cert && x !== n.nome);
    return { k: 'origem:' + n.nome, kind: 'De onde sai?', txt: `De onde sai: ${n.nome}?`, cert, ops: shuffle([cert, ...shuffle(pool).slice(0, 3)]), tip: n.nota };
  }
  if (tipo === 'ramo') {
    const p = pick(PAIS, x => 'ramo:' + x.nome), filhos = p.ramos.map(r => r.nome), cert = rnd(filhos);
    const pool = ALL.map(n => n.nome).filter(x => !filhos.includes(x) && x !== p.nome && x !== 'Aorta');
    return { k: 'ramo:' + p.nome, kind: 'Qual é ramo?', txt: `Qual destas é ramo direto de: ${p.nome}?`, cert, ops: shuffle([cert, ...shuffle(pool).slice(0, 3)]), tip: 'Ramos: ' + filhos.join('; ') };
  }
  const arts = Object.keys(segDe), a = pick(arts, x => 'seg:' + x);
  return { k: 'seg:' + a, kind: 'Qual segmento da aorta?', txt: `De qual parte da aorta sai: ${a}?`, cert: segDe[a], ops: Object.keys(SEG), tip: byName[a].nota };
}
let Q = null, placar = { a: 0, t: 0 };
function quiz() {
  Q ||= novaQuestao();
  P().innerHTML = `
    <h2>Quiz</h2><p class="sub">Mistura origem, ramos e segmentos da aorta. O que você erra volta mais vezes.</p>
    <div class="q"><div class="kind">${esc(Q.kind)}</div><h3>${esc(Q.txt)}</h3>
    <div class="opts">${Q.ops.map((o, i) => `<button class="opt" data-i="${i}">${esc(o)}</button>`).join('')}</div>
    <div id="fb"></div>
    <div class="row"><button class="btn" id="prox" hidden>Próxima</button><span class="score">${placar.a} de ${placar.t} nesta sessão</span></div></div>`;
  P().querySelectorAll('.opt').forEach(b => b.onclick = () => {
    if (Q.feito) return; Q.feito = true;
    const ok = Q.ops[b.dataset.i] === Q.cert;
    P().querySelectorAll('.opt').forEach(x => { if (Q.ops[x.dataset.i] === Q.cert) x.classList.add('ok'); });
    if (!ok) b.classList.add('bad');
    placar.t++; if (ok) placar.a++;
    reg(Q.k, ok);
    $('#fb').innerHTML = `<div class="fb ${ok ? 'ok' : 'bad'}">${ok ? 'Certo!' : 'Resposta: ' + esc(Q.cert)}${Q.tip ? `<div class="tip">${esc(Q.tip)}</div>` : ''}</div>`;
    P().querySelector('.score').textContent = `${placar.a} de ${placar.t} nesta sessão`;
    const px = $('#prox'); px.hidden = false; px.focus();
    px.onclick = () => { Q = null; quiz(); };
  });
}

let F = null, virado = false;
function flash() {
  const cands = ALL.filter(n => n.ramos.length);
  F ||= pick(cands, x => 'flash:' + x.nome);
  P().innerHTML = `
    <h2>Flashcards</h2><p class="sub">Tente lembrar os ramos antes de virar. Depois diga se acertou.</p>
    ${virado ? `<div class="card back"><h3>${esc(F.nome)}</h3><ol>${F.ramos.map(r => `<li>${esc(r.nome)}${r.nota ? ` <span>· ${esc(r.nota)}</span>` : ''}</li>`).join('')}</ol></div>
      <div class="row"><button class="btn alt" id="errei">Errei</button><button class="btn" id="acertei">Acertei</button></div>`
    : `<button class="card" id="virar"><span style="opacity:.8">Quais são os ${F.ramos.length} ramos de</span><h3>${esc(F.nome)}?</h3><span style="opacity:.8;margin-top:14px">Toque para virar</span></button>`}`;
  if (!virado) $('#virar').onclick = () => { virado = true; flash(); };
  else ['errei', 'acertei'].forEach(id => $('#' + id).onclick = () => { reg('flash:' + F.nome, id === 'acertei'); F = null; virado = false; flash(); });
}

let T = null;
function trajeto() {
  if (!T) {
    const n = pick(ALL.filter(x => x.cam.length >= 4), x => 'trajeto:' + x.nome);
    const meio = n.cam.slice(1, -1); let emb = shuffle(meio);
    while (emb.length > 1 && emb.join() === meio.join()) emb = shuffle(meio);
    T = { n, meio, emb, sel: [] };
  }
  const fim = T.sel.length === T.meio.length;
  const ok = fim && T.sel.join() === T.meio.join();
  P().innerHTML = `
    <h2>Trajeto</h2><p class="sub">Toque nos vasos na ordem em que o sangue passa, da aorta até o alvo.</p>
    <div class="q"><div class="kind">Alvo</div><h3>${esc(T.n.nome)}</h3>
    <div class="path"><span>Aorta</span>${T.sel.map(i => `<i>→</i><span>${esc(T.emb[i])}</span>`).join('')}${fim ? `<i>→</i><span>${esc(T.n.nome)}</span>` : '<i>→ …</i>'}</div>
    <div class="chips">${T.emb.map((c, i) => `<button class="chip" data-i="${i}" ${T.sel.includes(i) || fim ? 'disabled' : ''}>${esc(c)}</button>`).join('')}</div>
    ${fim ? `<div class="fb ${ok ? 'ok' : 'bad'}">${ok ? 'Trajeto certo!' : 'Não é bem assim. O certo:'}<div class="tip">${esc(T.n.cam.join(' → '))}</div></div>` : ''}
    <div class="row">${fim ? '<button class="btn" id="prox">Próximo</button>' : '<button class="btn alt" id="desf">Desfazer</button>'}</div></div>`;
  P().querySelectorAll('.chip').forEach(b => b.onclick = () => {
    T.sel.push(+b.dataset.i);
    if (T.sel.length === T.meio.length) reg('trajeto:' + T.n.nome, T.sel.map(i => T.emb[i]).join() === T.meio.join());
    trajeto();
  });
  if (fim) { $('#prox').onclick = () => { T = null; trajeto(); }; }
  else $('#desf').onclick = () => { T.sel.pop(); trajeto(); };
}

let E = null;
function escrever() {
  E ||= { p: pick(PAIS, x => 'escrever:' + x.nome), txt: '', feito: false };
  const filhos = E.p.ramos.map(r => r.nome);
  const linhas = E.txt.split(/\n|;|,/).map(s => s.trim()).filter(Boolean);
  const achou = f => linhas.some(l => bate(l, f));
  P().innerHTML = `
    <h2>Escrever ramos</h2><p class="sub">Escreva de memória, um por linha. Pode sem acento, sem "artéria" e abreviado (gastrica esq, pancreaticoduodenal sup).</p>
    <div class="q"><div class="kind">${filhos.length} ramos</div><h3>Ramos de: ${esc(E.p.nome)}</h3>
    <textarea id="txt" rows="${filhos.length + 1}" style="width:100%;border:2px solid var(--line);background:var(--card);border-radius:12px;padding:12px 14px;font:16px/1.5 Inter,sans-serif;color:inherit" aria-label="Seus ramos" ${E.feito ? 'disabled' : ''}>${esc(E.txt)}</textarea>
    ${E.feito ? `<ul class="list">${filhos.map(f => `<li class="${achou(f) ? 'ok' : 'bad'}">${esc(f)}</li>`).join('')}</ul>
      <div class="fb ${filhos.every(achou) ? 'ok' : 'bad'}">Você lembrou ${filhos.filter(achou).length} de ${filhos.length}.</div>` : ''}
    <div class="row">${E.feito ? '<button class="btn" id="prox">Próximo</button>' : '<button class="btn" id="conf">Conferir</button>'}</div></div>`;
  const t = $('#txt');
  if (!E.feito) {
    t.focus();
    $('#conf').onclick = () => { E.txt = t.value; E.feito = true; const ls = E.txt.split(/\n|;|,/).map(s => s.trim()).filter(Boolean); reg('escrever:' + E.p.nome, filhos.every(f => ls.some(l => bate(l, f)))); escrever(); };
  } else $('#prox').onclick = () => { E = null; escrever(); };
}

const MODOS = { arvore, quiz, flash, trajeto, escrever };
function ir(m) {
  modo = m;
  document.querySelectorAll('#tabs button').forEach(b => b.setAttribute('aria-pressed', b.dataset.m === m));
  MODOS[m]();
}
$('#tabs').onclick = e => { const b = e.target.closest('button'); if (b) ir(b.dataset.m); };
P().addEventListener('click', e => {
  const b = e.target.closest('[data-f]'); if (!b) return;
  foco = byName[b.dataset.f]; busca = ''; marcaMapa(); arvore();
});
function marcaMapa() { document.querySelectorAll('#mapa .hit').forEach(g => g.classList.toggle('on', g.dataset.n === foco.nome)); }
document.querySelectorAll('#mapa .hit').forEach(g => {
  g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button'); g.setAttribute('aria-label', g.dataset.n);
  const go = () => { foco = byName[g.dataset.n] || ROOT; busca = ''; marcaMapa(); ir('arvore'); if (innerWidth < 821) $('#tabs').scrollIntoView({ behavior: 'smooth' }); };
  g.onclick = go; g.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } };
});

foco = byName['Tronco celíaco']; marcaMapa();
stats(); ir('arvore');
}
