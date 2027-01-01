/* Học Pāli căn bản – web app (PWA), không cần build. Dữ liệu: data/semesters.json + data/hkN.json */
'use strict';
const $ = (s, el = document) => el.querySelector(s);
const view = $('#view');
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const pick = a => a[Math.floor(Math.random() * a.length)];
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem('pali.' + k)) ?? d; } catch { return d; } },
  set(k, v) { localStorage.setItem('pali.' + k, JSON.stringify(v)); }
};
const sp = t => `<button type="button" class="speak" data-say="${esc(t)}" aria-label="Nghe phát âm" title="Nghe">🔊</button>`;
// Phiên âm "đọc như tiếng Việt" (theo Bài 3, HK1); bật/tắt trong Luyện đọc hoặc Giọng đọc
const showPA = () => store.get('showPA', true);
const paT = t => Speech.toViet(String(t).replace(/^-/, '')).replace(/[\s,.;:!?]+$/, '');
const pa = t => showPA() ? `<div class="pa">[${esc(paT(t))}]</div>` : '';
const paI = t => showPA() ? ` <small class="pa">[${esc(paT(t))}]</small>` : '';
const PALI_KEYS = ['ā', 'ī', 'ū', 'ṃ', 'ṅ', 'ñ', 'ṭ', 'ḍ', 'ṇ', 'ḷ'];
// So sánh câu trả lời: bỏ dấu câu, chữ hoa; "loose" bỏ luôn dấu Pāli
const norm = s => s.normalize('NFC').toLowerCase().replace(/[.,!?;:“”"'‘’()\[\]–-]/g, ' ').replace(/\s+/g, ' ').trim();
const loose = s => norm(s).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd');
function check(input, answer) {
  const alts = answer.split(' / ').map(s => s.trim());
  if (alts.some(a => norm(a) === norm(input))) return 'ok';
  if (alts.some(a => loose(a) === loose(input))) return 'near';
  return 'bad';
}

let D; // dữ liệu học kỳ đang chọn
let G; // dữ liệu gộp mọi học kỳ (ngữ pháp, tra từ)
let SEMS = []; const ALL = {};
let SEM = store.get('sem', 'hk1');
const FORMS = new Map(); // dạng biến đổi -> phân tích
const semName = id => (SEMS.find(x => x.id === id) || {}).name || id;
const doneKey = id => SEM === 'hk1' ? String(id) : SEM + ':' + id;
const TENSES = { present: 'hiện tại', future: 'tương lai', past: 'quá khứ', imperative: 'mệnh lệnh', optative: 'khả năng', conditional: 'điều kiện' };
// Ký hiệu rút gọn (theo cách ghi của Ni Sư): c1–c8 = cách; n1–n3 = ngôi; si/sn = số ít/số nhiều; ht/tl/qk = thì
const TAB = { 'hiện tại': 'ht', 'tương lai': 'tl', 'quá khứ': 'qk', 'mệnh lệnh': 'ml', 'khả năng': 'kn', 'điều kiện': 'dk' }, TCODE = { present: 'ht', future: 'tl', past: 'qk', imperative: 'ml', optative: 'kn', conditional: 'dk' };
const CASES = ['Chủ cách', 'Đối cách', 'Sử dụng cách', 'Chỉ định cách', 'Xuất xứ cách', 'Sở hữu cách', 'Định sở cách', 'Hô cách'];
const numAb = n => /nhiều|pl/.test(n) ? 'sn' : 'si';
function ab(info) {
  let m = /^(.+ cách), (số ít|số nhiều)$/.exec(info);
  if (m && CASES.includes(m[1])) return `c${CASES.indexOf(m[1]) + 1} | ${numAb(m[2])}`;
  m = /^(hiện tại|tương lai|quá khứ|mệnh lệnh|khả năng|điều kiện), ngôi (\d) (số ít|số nhiều)$/.exec(info);
  if (m) return `n${m[2]} | ${numAb(m[3])} | ${TAB[m[1]]}`;
  return '';
}
const abH = info => { const a = ab(info); return a ? `<span class="ab">${a}</span> ` : ''; };
const caseAb = (ri, n) => `c${ri + 1} | ${n === 'pl' ? 'sn' : 'si'}`;
function wordTag(w) {
  if (w.pos === 'động từ' && verbBase(w)) return '<span class="ab">n3 | si | ht</span>';
  const k = declKey(w); if (k && G.declensions[k]) return `<span class="ab">${esc(G.declensions[k].title.replace(/^Danh từ /, 'DT '))}</span>`;
  return '';
}
const declKey = w => w.pos === 'danh từ' ? (w.decl || { a: 'nam_a', i: 'nam_i' }[w.stem] || null) : null;
function setSem(id) {
  if (!ALL[id]) return; SEM = id; store.set('sem', id);
  D = { ...ALL[id], declensions: G.declensions, conjugation: G.conjugation };
}
function mergeAll() {
  const list = SEMS.map(x => { const d = ALL[x.id]; d.meta = { ...d.meta, id: x.id }; return d; });
  G = { vocab: list.flatMap(d => d.vocab.map(w => ({ ...w, sem: d.meta.id }))), declensions: {}, conjugation: {}, texts: list.flatMap(d => d.texts || []),
    pronounForms: list.flatMap(d => (d.pronounForms || []).map(p => ({ p, sem: d.meta.id }))) };
  for (const d of list) {
    for (const [k, v] of Object.entries(d.declensions || {})) G.declensions[k] = { semester: d.meta.id, ...v };
    for (const [k, v] of Object.entries(d.conjugation || {})) G.conjugation[k] = (v && !Array.isArray(v) && typeof v === 'object') ? { semester: d.meta.id, ...v } : v;
  }
}
const tensesFor = sem => Object.keys(TENSES).filter(t => G.conjugation[t] && SEMS.findIndex(x => x.id === G.conjugation[t].semester) <= SEMS.findIndex(x => x.id === sem));

/* ---------- Ngữ pháp: sinh dạng biến cách & chia động từ ---------- */
function decline(noun) {
  const t = G.declensions[declKey(noun)];
  const root = noun.pali.slice(0, -(t.strip || 1));
  return t.rows.map(r => ({ ...r, sgF: r.sg.map(e => root + e), plF: r.pl.map(e => root + e) }));
}
function verbBase(v) {
  const p = v.pali;
  if (/(ati|āti|eti|oti)$/.test(p)) return p.slice(0, -2);
  return null;
}
function conjugate(v, tense) {
  const b = verbBase(v); if (!b) return null;
  const last = b.slice(-1), stem = b.slice(0, -1);
  if (tense === 'optative') { // khả năng cách: gốc bỏ nguyên âm cuối + eyyāmi…
    const e = stem + 'eyy';
    return { sg: [e + 'āmi', e + 'āsi', e + 'a'], pl: [e + 'āma', e + 'ātha', e + 'uṃ'] };
  }
  if (tense === 'conditional') { // điều kiện cách: (i)ssaṃ…, thường thêm a- phía trước
    // gacchati dùng cả hai gốc: agamissā, āgacchissā (Bài 5, HK3)
    const g = { gacchati: 'gami', āgacchati: 'āgami' }[v.pali], c0 = last === 'e' ? b : stem + 'i';
    const roots = (g ? [g, c0] : [c0]).flatMap(c => /^[aāiīuūeo]/.test(c) ? [c] : ['a' + c, c]);
    const f = (...ends) => ends.flatMap(x => roots.map(c => c + x)).join(' / ');
    return { sg: [f('ssaṃ'), f('sse'), f('ssā', 'ssa')], pl: [f('ssamhā'), f('ssatha'), f('ssaṃsu')] };
  }
  if (tense === 'imperative') {
    if (last === 'a') return { sg: [stem + 'āmi', b + ' / ' + stem + 'āhi', b + 'tu'], pl: [stem + 'āma', b + 'tha', b + 'ntu'] };
    if (last === 'ā') return { sg: [b + 'mi', stem + 'a / ' + b + 'hi', b + 'tu'], pl: [b + 'ma', stem + 'atha / ' + b + 'tha', stem + 'antu'] };
    return { sg: [b + 'mi', b + 'hi', b + 'tu'], pl: [b + 'ma', b + 'tha', b + 'ntu'] }; // tận cùng o, e
  }
  if (tense === 'past') {
    if (last === 'e') { const r = stem + 'ay';
      return { sg: [b + 'siṃ / ' + r + 'iṃ', r + 'o', b + 'si / ' + r + 'i'], pl: [r + 'imha / ' + r + 'imhā', r + 'ittha', b + 'suṃ / ' + r + 'uṃ / ' + r + 'iṃsu'] }; }
    return { sg: [stem + 'iṃ', stem + 'o', stem + 'i'], pl: [stem + 'imha / ' + stem + 'imhā', stem + 'ittha', stem + 'uṃ / ' + stem + 'iṃsu'] };
  }
  if (tense === 'present') {
    const long = last === 'a' ? stem + 'ā' : b;
    const nti = last === 'ā' ? stem + 'a' : b;
    return { sg: [long + 'mi', b + 'si', b + 'ti'], pl: [long + 'ma', b + 'tha', nti + 'nti'] };
  }
  const fb = last === 'e' ? b + 'ss' : stem + 'iss';
  const f = { sg: [fb + 'āmi', fb + 'asi', fb + 'ati'], pl: [fb + 'āma', fb + 'atha', fb + 'anti'] };
  // dạng tương lai đặc biệt trong tài liệu
  const special = { gacchati: 'gam', āgacchati: 'āgam' }[v.pali];
  if (special) ['sg', 'pl'].forEach(n => f[n] = f[n].map(x => special + 'iss' + x.slice(fb.length) + ' / ' + x));
  return f;
}
function buildForms() {
  for (const w of G.vocab) {
    add(w.pali, { w, info: w.pos });
    if (declKey(w) && G.declensions[declKey(w)]) for (const r of decline(w)) {
      r.sgF.forEach(f => add(f, { w, info: `${r.case}, số ít` }));
      r.plF.forEach(f => add(f, { w, info: `${r.case}, số nhiều` }));
    }
    if (w.pos === 'động từ') for (const t of Object.keys(TENSES)) {
      if (!G.conjugation[t]) continue;
      const c = conjugate(w, t); if (!c) continue;
      ['sg', 'pl'].forEach(n => c[n].forEach((f, i) => f.split(' / ').forEach(x =>
        add(x, { w, info: `${TENSES[t]}, ngôi ${i + 1} ${n === 'sg' ? 'số ít' : 'số nhiều'}` }))));
    }
  }
  for (const { p: [f, vi, info], sem } of G.pronounForms) add(f, { w: { pali: f, vi, pos: 'đại từ', lesson: 9, sem }, info: 'đại từ nhân xưng, ' + info });
  // dạng lẻ xuất hiện trong câu mẫu nhưng chưa có bảng biến cách (vd. danh từ trung tánh)
  for (const x of SEMS) for (const [f, base, vi, pos, info, lesson] of ALL[x.id].extraForms || []) add(f, { w: { pali: base, vi, pos, lesson, sem: x.id }, info });
  const past = G.conjugation.past;
  if (past && past.list) for (const [f, vi] of past.list) add(f, { w: { pali: f, vi, pos: 'động từ', lesson: 1, sem: past.semester }, info: 'quá khứ, ngôi 3 số ít' });
  for (const d of Object.values(G.declensions)) if (d.model) { const m = { pali: d.model, vi: d.modelVi, pos: 'danh từ', decl: Object.keys(G.declensions).find(k => G.declensions[k] === d), sem: d.semester };
    if (!G.vocab.some(w => w.pali === m.pali)) for (const r of decline(m)) { r.sgF.forEach(f => add(f, { w: m, info: `${r.case}, số ít` })); r.plF.forEach(f => add(f, { w: m, info: `${r.case}, số nhiều` })); } }
  function add(f, a) { const k = norm(f); if (!FORMS.has(k)) FORMS.set(k, []); const l = FORMS.get(k); if (!l.some(x => (x.w === a.w || x.w.pali === a.w.pali) && x.info === a.info)) l.push(a); }
}

/* ---------- Khung ---------- */
function setTitle(t, back) { $('#title').textContent = t; $('#back').hidden = !back; }
$('#back').onclick = () => history.length > 1 ? history.back() : (location.hash = '#/');
function setTab(tab) { document.querySelectorAll('.tabs a').forEach(a => a.classList.toggle('on', a.dataset.tab === tab)); }
const lessonTitle = id => (D.lessons.find(l => String(l.id) === String(id)) || {}).title || '';
const lessonLabel = id => id === '4b' ? 'Từ loại' : 'Bài ' + id;
const semLabel = w => w.sem && w.sem !== SEM ? semName(w.sem) + ' · ' : '';
const tablesHtml = ts => (ts || []).map(t => `<div class="card"><h3>${esc(t.title)}</h3><div class="scroll"><table>${t.head ? `<tr>${t.head.map(h => `<th>${esc(h)}</th>`).join('')}</tr>` : ''}${t.rows.map(r => `<tr>${r.map(c => `<td>${esc(c)}</td>`).join('')}</tr>`).join('')}</table></div>${t.note ? `<div class="muted">${esc(t.note)}</div>` : ''}</div>`).join('');
function keypad(input) {
  const k = document.createElement('div'); k.className = 'keys';
  PALI_KEYS.forEach(c => { const b = document.createElement('button'); b.type = 'button'; b.textContent = c;
    b.onclick = () => { const s = input.selectionStart ?? input.value.length; input.value = input.value.slice(0, s) + c + input.value.slice(input.selectionEnd ?? s); input.focus(); input.setSelectionRange(s + 1, s + 1); }; k.append(b); });
  return k;
}

/* ---------- Trang chủ & bài học ---------- */
function home() {
  setTitle('Học Pāli – ' + semName(SEM)); setTab('home');
  const done = store.get('done', {});
  view.innerHTML = `
    <div class="seg" role="tablist" aria-label="Chọn học kỳ">${SEMS.map(x => `<button type="button" role="tab" class="${x.id === SEM ? 'on' : ''}" data-sem="${x.id}" aria-selected="${x.id === SEM}">${esc(x.name)}</button>`).join('')}</div>
    <div class="card"><h2>${esc(D.meta.course)}</h2>
      <div class="muted">Theo tài liệu của ${esc(D.meta.author)} · Khoa Phật học Từ xa, HVPGVN tại TP.HCM</div>
      <div class="note">${SEM === 'hk3' ? 'Học kỳ 3 đang học: app sẽ thêm bài mới khi có tài liệu. ' : ''}Bản thử nghiệm: nội dung đang chờ duyệt. Đáp án có nhãn “cần duyệt” do người soạn app tự làm.</div>
    </div>
    ${typeof Study !== 'undefined' ? Study.homeCard() : ''}
    ${typeof Account !== 'undefined' && Account.enabled && !Account.user() ? `<a class="card" href="#/account"><b>🔑 Đăng nhập (không bắt buộc)</b><div class="muted">Lưu giọng đọc, tốc độ và tiến độ học vào tài khoản để dùng trên mọi máy.</div></a>` : ''}
    <div class="row" style="margin-bottom:12px"><a class="btn" href="#/alphabet">🔤 Mẫu tự & phát âm</a><a class="btn ghost" href="#/vocab">🃏 Ôn từ vựng</a><a class="btn ghost" href="#/speak">🎤 Luyện đọc & chấm điểm</a><a class="btn ghost" href="#/settings">🔊 Giọng đọc</a></div>
    <div class="tools"><a class="btn ghost" href="#/mistakes">📕 Sổ câu sai</a><a class="btn ghost" href="#/exam">📝 Thi thử</a><a class="btn ghost" href="#/match">🖼 Ghép từ với hình</a><a class="btn ghost" href="#/parse">🧩 Phân tích câu</a><a class="btn ghost" href="#/progress">📊 Tiến độ</a><a class="btn ghost" href="#/print">🖨 In bảng</a></div>
    ${D.lessons.map(l => `<a class="card" href="#/lesson/${l.id}"><div class="row"><span class="num">${esc(l.id === '4b' ? '4' : l.id)}</span><div style="flex:1"><b>${esc(l.title)}</b>
      ${done[doneKey(l.id)] ? '<div class="muted ok">✓ Đã làm bài tập</div>' : ''}</div></div></a>`).join('')}`;
  view.querySelectorAll('[data-sem]').forEach(b => b.onclick = () => { setSem(b.dataset.sem); home(); });
}
function lesson(id) {
  const l = D.lessons.find(x => String(x.id) === id); if (!l) return home();
  setTitle(lessonLabel(l.id), true); setTab('home');
  const words = D.vocab.filter(w => String(w.lesson) === String(l.id));
  const texts = D.texts.filter(t => String(t.lesson) === String(l.id));
  const sents = D.sentences.filter(s => String(s.lesson) === String(l.id));
  const ex = D.exercises[l.id];
  const decl = l.decl || (SEM === 'hk1' && { 5: 'nam_a', 6: 'nam_a', 11: 'nam_i', 12: 'nam_i' }[l.id]);
  const tense = l.tense || (SEM === 'hk1' && { 9: 'present', 14: 'future' }[l.id]);
  view.innerHTML = `<div class="card"><h2>${esc(l.title)}</h2>${(l.summary || []).map(s => `<p>${esc(s)}</p>`).join('')}</div>
    ${Lecture.forLesson(SEM, l.id)}
    ${Teach.box(Teach.of(SEM + ':' + l.id))}
    ${l.kind === 'alphabet' ? `<a class="card" href="#/alphabet"><b>🔤 Bảng mẫu tự và cách phát âm</b><div class="muted">41 mẫu tự: 8 nguyên âm, 33 phụ âm</div></a>` : ''}
    ${[decl, l.decl2].filter(Boolean).map(k => `<a class="card" href="#/grammar/decl/${k}"><b>📐 Bảng biến cách: ${esc(D.declensions[k].title)}</b><div class="muted">mẫu: ${esc(D.declensions[k].model)} (${esc(D.declensions[k].modelVi)})</div></a>`).join('')}
    ${tablesHtml(l.tables)}
    ${tense ? `<a class="card" href="#/grammar/conj/${tense}"><b>📐 ${esc(D.conjugation[tense].title)}</b></a>` : ''}
    ${texts.map(t => `<a class="card" href="#/read/${t.id}"><b>📜 ${esc(t.title)}</b><div class="pali muted">${esc(t.lines[0].pali)}</div></a>`).join('')}
    ${sents.length ? `<div class="card"><h3>Câu ví dụ</h3>${sents.map(s => `<p class="pali verse">${sp(s.pali)} ${esc(s.pali)}${pa(s.pali)}</p><p class="vi">${esc(s.vi)}</p>`).join('')}</div>` : ''}
    ${words.length ? `<div class="card"><h3>Từ vựng (${words.length})</h3><div class="row" style="margin-bottom:8px"><a class="btn" href="#/vocab/${l.id}">🃏 Học bằng thẻ</a><a class="btn ghost" href="#/practice/vocab-${l.id}">Trắc nghiệm</a><span id="picbtns" class="row"></span></div>
      <p class="muted">Mỗi từ có một câu ví dụ. Chạm “Cách dùng từ này” để xem nghĩa từng chữ và vai trò của từ trong câu (phần giải thích do app soạn, cần duyệt).</p>
      <table>${words.map(w => `<tr><td class="tpic">${Pics.tag(w.pali, 'thumb')}</td><td class="pali">${sp(w.pali)}<b>${esc(w.pali)}</b>${pa(w.pali)}</td><td>${esc(w.vi)}<div>${wordTag(w)}</div></td></tr><tr class="exrow"><td colspan="3" data-ex="${esc(w.pali)}"></td></tr>`).join('')}</table></div>` : ''}
    ${ex ? `<a class="card" href="#/practice/${l.id}"><b>✍️ Làm bài tập (${ex.length} câu)</b></a>` : ''}`;
  if (words.length) Examples.load().then(() => view.querySelectorAll('[data-ex]').forEach(c => { c.innerHTML = Examples.row({ pali: c.dataset.ex }); })).catch(() => {});
  // chỉ hiện nút khi bài có đủ từ có hình rõ nghĩa
  if ($('#picbtns')) Pics.load().then(() => { const s = $('#picbtns'); if (s && Pics.enough(l.id)) s.innerHTML = `<a class="btn ghost" href="#/match/${l.id}">🖼 Ghép từ với hình</a><a class="btn ghost" href="#/practice/pic-${l.id}">🔎 Trắc nghiệm hình</a>`; }).catch(() => {});
}

/* ---------- Mẫu tự ---------- */
function alphabet() {
  setTitle('Mẫu tự & phát âm', true); setTab('grammar');
  const A = ALL.hk1.alphabet;
  const cell = (l, ex, mean, how) => `<button class="letter" data-i="${esc(`${l}|${how}|${ex}|${mean}`)}"><b>${esc(l)}</b></button>`;
  view.innerHTML = `${Teach.box(Teach.of('hk1:3'))}<div class="card"><h2>41 mẫu tự Pāli</h2><div class="muted">8 nguyên âm (sara) và 33 phụ âm (byañjana). Chạm vào một chữ để xem cách đọc.</div>
    <div id="info" class="note" style="min-height:3em">Chọn một chữ…</div></div>
    <div class="card"><h3>8 nguyên âm</h3><div class="letters">${A.vowels.map(v => cell(v[0], v[3], v[4], `${v[1]} · ${v[2]}`)).join('')}</div></div>
    ${A.groups.map(g => `<div class="card"><h3>${esc(g.name)}</h3>${g.how ? `<div class="muted">${esc(g.how)}</div>` : ''}<div class="letters" style="margin-top:6px">${g.letters.map(x => cell(x[0], x[2], x[3], x[1])).join('')}</div></div>`).join('')}`;
  view.querySelectorAll('.letter').forEach(b => b.onclick = () => {
    const [l, how, ex, mean] = b.dataset.i.split('|');
    const syl = /^[aāiīuūeo]$/.test(l) ? l : l === 'ṃ' ? 'aṃ' : l + 'a';
    $('#info').innerHTML = `<b class="pali" style="font-size:1.4rem">${esc(l)}</b> ${sp(syl)} — ${esc(how)}<br>Ví dụ: <b class="pali">${esc(ex)}</b> ${sp(ex)} (${esc(mean)})`;
    Speech.say(syl);
  });
}

/* ---------- Từ vựng: thẻ lật ---------- */
function vocab(filter) {
  setTitle('Từ vựng – ' + semName(SEM), !!filter); setTab('vocab');
  const lessonsWithVocab = [...new Set(D.vocab.map(w => String(w.lesson)))];
  let sel = filter || store.get('vocabFilter', 'all');
  if (sel !== 'all' && !lessonsWithVocab.includes(sel)) sel = 'all';
  const srs = store.get('srs', {});
  let deck = D.vocab.filter(w => sel === 'all' || String(w.lesson) === sel);
  const reverse = store.get('vocabReverse', false);
  deck = shuffle(deck).sort((a, b) => (srs[a.pali] || 0) - (srs[b.pali] || 0));
  const known = deck.filter(w => (srs[w.pali] || 0) >= 2).length;
  let i = 0;
  view.innerHTML = `<div class="card"><div class="row"><select id="f"><option value="all">Tất cả bài</option>${lessonsWithVocab.map(l => `<option value="${l}" ${l === sel ? 'selected' : ''}>${esc(lessonLabel(l))}: ${esc(lessonTitle(l)).slice(0, 34)}</option>`).join('')}</select>
    <label class="muted"><input type="checkbox" id="rev" ${reverse ? 'checked' : ''}> Việt → Pāli</label></div>
    <div class="muted" style="margin-top:6px">Đã thuộc ${known}/${deck.length} từ</div><div class="progress"><i style="width:${deck.length ? known / deck.length * 100 : 0}%"></i></div></div>
    <div class="flash" id="card"><div class="inner"><div class="face front"></div><div class="face back"></div></div></div>
    <div class="grade-row"><button class="grade" id="no">✗ Chưa nhớ</button><button class="grade" id="yes">✓ Đã nhớ</button></div>
    <p class="muted" style="text-align:center;margin:4px 0 0">Tự đánh giá: chọn một trong hai để sang từ tiếp theo</p>
    <div class="card exbox" id="exbox" hidden></div>
    <div id="micbox"></div><p class="muted" style="text-align:center">Chạm vào thẻ để lật và xem giải thích · <button class="ghost" id="say">🔊 Nghe</button> <button class="ghost" id="mic">🎤 Tự đọc</button> <label><input type="checkbox" id="auto" ${store.get('autoSay', false) ? 'checked' : ''}> tự đọc</label></p>`;
  $('#say').onclick = () => deck.length && Speech.say(deck[i % deck.length].pali);
  $('#mic').onclick = () => { const m = $('#micbox'); if (m.firstChild) return m.innerHTML = ''; const w = deck[i % deck.length]; m.append(micPanel(w.pali, sc => saveBest(w.pali, sc))); };
  $('#auto').onchange = e => store.set('autoSay', e.target.checked);
  $('#f').onchange = e => { store.set('vocabFilter', e.target.value); filter ? location.hash = '#/vocab' : vocab(); };
  $('#rev').onchange = e => { store.set('vocabReverse', e.target.checked); vocab(filter); };
  const card = $('#card');
  const show = () => {
    card.classList.remove('flip'); $('#exbox').hidden = true; if ($('#micbox')) $('#micbox').innerHTML = '';
    if (!deck.length) return;
    const w = deck[i % deck.length];
    if (store.get('autoSay', false) && !reverse) Speech.say(w.pali);
    const front = `<div class="big pali">${esc(w.pali)}</div>${pa(w.pali)}<div class="muted">${esc(w.pos)}</div><div>${wordTag(w)}</div>`;
    const back = `${Pics.tag(w.pali, 'fpic')}<div class="big" style="font-size:1.4rem">${esc(w.vi)}</div>`, src = `<div class="muted pali">${esc(w.pali)} · ${esc(w.pos)} · ${esc(lessonLabel(String(w.lesson)))}</div>`;
    // Câu ví dụ ngay dưới từ: mặt trước chỉ có câu cùng ngôn ngữ với từ đang hỏi, để không lộ nghĩa
    const fill = () => { if (deck[i % deck.length] !== w || !card.isConnected) return;
      $('.front', card).innerHTML = reverse ? back + `<div class="muted">${esc(w.pos)}</div>` + Examples.brief(w, 'vi') : front + Examples.brief(w, 'pali');
      $('.back', card).innerHTML = reverse ? front + `<div class="muted">${esc(w.vi)}</div>` + Examples.brief(w, 'both') : back + src + Examples.brief(w, 'both'); };
    setTimeout(() => { fill(); if (!Examples.ready()) Examples.load().then(fill).catch(() => {}); }, 150);
  };
  // phần giải thích chi tiết chỉ hiện sau khi lật thẻ, để không lộ nghĩa
  card.onclick = e => {
    if (!deck.length || e.target.closest('.speak')) return;
    const w = deck[i % deck.length], open = card.classList.toggle('flip'), box = $('#exbox');
    box.hidden = true;
    if (open) Examples.load().then(() => { if (deck[i % deck.length] !== w || !card.classList.contains('flip')) return;
      box.innerHTML = Examples.panel(w); box.hidden = !box.innerHTML; }).catch(() => {});
  };
  const grade = ok => { const w = deck[i % deck.length]; srs[w.pali] = ok ? Math.min((srs[w.pali] || 0) + 1, 5) : 0; store.set('srs', srs); i++; show(); };
  $('#yes').onclick = e => { e.currentTarget.blur(); grade(true); }; $('#no').onclick = e => { e.currentTarget.blur(); grade(false); };
  show();
}

/* ---------- Ngữ pháp ---------- */
function grammar() {
  setTitle('Ngữ pháp'); setTab('grammar');
  view.innerHTML = `
    <div class="card"><h3>Ký hiệu rút gọn</h3><p class="muted"><span class="ab">c1</span>…<span class="ab">c8</span> cách 1–8 (Chủ, Đối, Sử dụng, Chỉ định, Xuất xứ, Sở hữu, Định sở, Hô cách) · <span class="ab">n1</span><span class="ab">n2</span><span class="ab">n3</span> ngôi 1–3 · <span class="ab">si</span> số ít · <span class="ab">sn</span> số nhiều · <span class="ab">ht</span> hiện tại · <span class="ab">tl</span> tương lai · <span class="ab">qk</span> quá khứ · <span class="ab">ml</span> mệnh lệnh cách · <span class="ab">kn</span> khả năng cách · <span class="ab">dk</span> điều kiện cách.<br>Ví dụ: buddhassa = <span class="ab">c6 | si</span>; gacchanti = <span class="ab">n3 | sn | ht</span>; paciṃsu = <span class="ab">n3 | sn | qk</span>.</p></div>
    ${Lecture.homeCard()}
    <a class="card" href="#/alphabet"><b>🔤 Mẫu tự & cách phát âm</b><div class="muted">Học kỳ 1 · Bài 3</div></a>
    ${Object.entries(G.declensions).map(([k, d]) => `<a class="card" href="#/grammar/decl/${k}"><b>📐 Biến cách: ${esc(d.title)}</b><div class="muted">${esc(semName(d.semester))} · mẫu: ${esc(d.model)} (${esc(d.modelVi)})</div></a>`).join('')}
    ${Object.keys(TENSES).filter(t => G.conjugation[t]).map(t => `<a class="card" href="#/grammar/conj/${t}"><b>📐 Chia động từ: ${esc(G.conjugation[t].title)}</b><div class="muted">${esc(semName(G.conjugation[t].semester))}</div></a>`).join('')}
    ${SEMS.filter(x => ALL[x.id].lessons.some(l => l.tables && l.tables.length)).map(x => `<div class="card"><h3>Bảng tóm tắt – ${esc(x.name)}</h3>${ALL[x.id].lessons.filter(l => l.tables && l.tables.length).map(l => `<p><a href="#/sem/${x.id}/${l.id}">${esc(lessonLabel(String(l.id)))}: ${esc(l.title)}</a></p>`).join('')}</div>`).join('')}
    <div class="card"><h3>Luyện tập</h3><div class="row"><a class="btn" href="#/practice/decl">Điền biến cách</a><a class="btn" href="#/practice/conj">Chia động từ</a><a class="btn ghost" href="#/analyze">🔎 Tra & phân tích từ</a><a class="btn ghost" href="#/parse">🧩 Phân tích câu</a><a class="btn ghost" href="#/print">🖨 In bảng ra PDF</a></div></div>`;
}
function declTable(key) {
  const d = D.declensions[key]; if (!d) return grammar();
  setTitle('Bảng biến cách', true); setTab('grammar');
  const model0 = { pali: d.model, vi: d.modelVi, pos: 'danh từ', decl: key };
  const nouns = G.vocab.filter(w => declKey(w) === key);
  if (!nouns.some(w => w.pali === d.model)) nouns.unshift(model0);
  const model = nouns.find(w => w.pali === d.model);
  view.innerHTML = `${Lecture.forTable('decl', key)}${Teach.forTable('decl', key)}<div class="card"><h2>${esc(d.title)}</h2>${d.note ? `<div class="note">${esc(d.note)}</div>` : ''}
    <div class="scroll"><table><tr><th>Cách</th><th class="hide-sm">Cách dùng</th><th>Số ít (si)</th><th>Số nhiều (sn)</th></tr>
    ${d.rows.map((r, i) => `<tr><td><span class="ab">c${i + 1}</span> <b>${esc(r.case)}</b><div class="muted">${esc(r.pali)} · ${r.en}</div>${r.mean ? `<div class="muted show-sm">“${esc(r.mean)}”</div>` : ''}</td><td class="hide-sm">${esc(r.use)}${r.mean ? `<div class="muted">“${esc(r.mean)}”</div>` : ''}</td><td class="pali">-${r.sg.map(esc).join(', -')}</td><td class="pali">-${r.pl.map(esc).join(', -')}</td></tr>`).join('')}</table></div></div>
    <div class="card"><div class="muted">Chạm vào một dạng để nghe.</div><div class="row"><b>Biến cách từ:</b><select id="n">${nouns.map(w => `<option value="${esc(w.pali)}" ${w.pali === model.pali ? 'selected' : ''}>${esc(w.pali)} – ${esc(w.vi)}</option>`).join('')}</select></div><div id="t" class="scroll" style="margin-top:8px"></div></div>
    <a class="btn" href="#/practice/decl-${key}">Luyện điền biến cách</a>`;
  const draw = name => {
    const w = nouns.find(x => x.pali === name) || model;
    $('#t').innerHTML = `<table><tr><th>Cách</th><th>Số ít (si)</th><th>Số nhiều (sn)</th></tr>${decline(w).map((r, i) => `<tr><td><span class="ab">c${i + 1}</span> ${esc(r.case)}</td><td class="pali">${r.sgF.map(f => `<span class="word" data-say="${esc(f)}">${esc(f)}</span>${paI(f)}`).join(', ')}</td><td class="pali">${r.plF.map(f => `<span class="word" data-say="${esc(f)}">${esc(f)}</span>${paI(f)}`).join(', ')}</td></tr>`).join('')}</table>`;
  };
  $('#n').onchange = e => draw(e.target.value); draw(model.pali);
}
const say1 = f => /^-/.test(f) ? esc(f) : f.split(' / ').map(x => `<span class="word" data-say="${esc(x)}">${esc(x)}</span>${paI(x)}`).join(' / ');
function conjTable(t) {
  const c = G.conjugation[t]; if (!c) return grammar();
  setTitle('Chia động từ', true); setTab('grammar');
  const P = G.conjugation.persons;
  const tbl = f => `<table><tr><th>Ngôi</th><th>Số ít (si)</th><th>Số nhiều (sn)</th></tr>${P.map((p, i) => `<tr><td><span class="ab">n${i + 1}</span> ${p.label}<div class="muted">${esc(p.vi)}</div></td><td class="pali">${say1(f.sg[i])}</td><td class="pali">${say1(f.pl[i])}</td></tr>`).join('')}</table>`;
  const verbs = G.vocab.filter((w, i, a) => w.pos === 'động từ' && verbBase(w) && a.findIndex(x => x.pali === w.pali) === i);
  view.innerHTML = `${Lecture.forTable('conj', t)}${Teach.forTable('conj', t)}<div class="card"><h2>${esc(c.title)} <span class="ab">${TCODE[t]}</span></h2><h3>Vĩ ngữ</h3>${tbl({ sg: c.endings.sg.map(e => '-' + e), pl: c.endings.pl.map(e => '-' + e) })}
    <div class="note">${c.note ? esc(c.note) : 'Động từ = (tiếp đầu ngữ) + ngữ căn + động từ tướng + vĩ ngữ. Ví dụ: āharati = ā + √har + a + ti.'}</div></div>
    ${c.examples.map(e => `<div class="card"><h3 class="pali">${esc(e.base.toUpperCase())} <span class="muted">(${esc(e.vi)})</span></h3>${tbl(e.forms)}</div>`).join('')}
    ${c.list ? `<div class="card"><h3>Các động từ chia tương tự</h3><table>${c.list.map(x => `<tr><td class="pali">${sp(x[0])}${esc(x[0])}${pa(x[0])}</td><td>${esc(x[1])}</td></tr>`).join('')}</table></div>` : ''}
    <div class="card"><div class="row"><b>Chia thử:</b><select id="v">${verbs.map(w => `<option>${esc(w.pali)}</option>`).join('')}</select></div><div id="t" style="margin-top:8px"></div>
    <div class="muted">Bảng chia thử do app tự sinh theo quy tắc, có thể có ngoại lệ.</div></div>
    <a class="btn" href="#/practice/conj-${t}">Luyện chia động từ</a>`;
  const draw = name => { const w = verbs.find(x => x.pali === name); $('#t').innerHTML = `<div class="muted">${esc(w.vi)}</div>` + tbl(conjugate(w, t)); };
  $('#v').onchange = e => draw(e.target.value); draw(verbs[0].pali);
}
function analyze() {
  setTitle('Tra & phân tích từ', true); setTab('grammar');
  view.innerHTML = `<div class="card"><h2>Tra từ Pāli</h2><div class="muted">Gõ một từ (kể cả dạng đã biến cách hoặc đã chia), app sẽ cho biết từ gốc và cách/ngôi/số.</div>
    <input type="text" id="q" placeholder="vd. buddhassa, aggīhi, desessanti" autocomplete="off" autocapitalize="off"><div id="k"></div><div id="r"></div></div>`;
  const q = $('#q'); $('#k').append(keypad(q));
  const run = () => { const k = norm(q.value); if (!k) return $('#r').innerHTML = '';
    const hits = FORMS.get(k) || [...FORMS.entries()].filter(([f]) => loose(f) === loose(k)).flatMap(([, v]) => v);
    $('#r').innerHTML = hits.length ? hits.map(h => `<p>${sp(q.value)}<b class="pali">${esc(h.w.pali)}</b> – ${esc(h.w.vi)}${paI(q.value)}<br>${abH(h.info)}<span class="muted">${esc(h.info)} · ${esc(h.w.sem ? semName(h.w.sem) + ', ' : '')}${esc(lessonLabel(String(h.w.lesson)))}</span></p>`).join('') : '<p class="muted">Chưa có trong dữ liệu của app.</p>'; };
  q.oninput = run; $('#k').onclick = () => setTimeout(run);
}

/* ---------- Luyện đọc ---------- */
const saveBest = (text, sc) => { const b = store.get('best', {}); if (!(b[text] >= sc)) { b[text] = sc; store.set('best', b); } };
function readList() {
  setTitle('Luyện đọc'); setTab('read');
  view.innerHTML = G.texts.map(t => `<a class="card" href="#/read/${t.id}"><b>${esc(t.title)}</b><div class="pali muted">${esc(t.lines[0].pali)}</div></a>`).join('') +
    `<a class="card" href="#/speak"><b>🎤 Luyện đọc thành tiếng & chấm điểm</b><div class="muted">Tự đọc từ, câu, bài kệ; app ghi âm và chấm điểm phát âm</div></a>` +
    `<a class="card" href="#/parse"><b>🧩 Phân tích câu</b><div class="muted">Chọn cách, số, ngôi cho từng từ trong câu, app kiểm tra</div></a>` +
    `<a class="card" href="#/read/sentences"><b>Câu ví dụ – ${esc(semName(SEM))} (${D.sentences.length})</b><div class="muted">Đọc câu, chạm vào từng từ để phân tích</div></a>`;
}
function wordsHtml(line) {
  return line.split(/(\s+)/).map(tok => /\S/.test(tok) ? `<span class="word" data-w="${esc(tok)}">${esc(tok)}</span>` : tok).join('');
}
function readText(id) {
  const isS = id === 'sentences';
  const t = isS ? { title: 'Câu ví dụ – ' + semName(SEM), lines: D.sentences } : G.texts.find(x => x.id === id);
  if (!t) return readList();
  setTitle(t.title, true); setTab('read');
  const hide = store.get('hideVi', false);
  const PL = { rep: 1, gap: 1, loop: false, ...store.get('player', {}) };
  view.innerHTML = `<div class="card"><div class="row"><label class="muted"><input type="checkbox" id="h" ${hide ? 'checked' : ''}> Ẩn nghĩa tiếng Việt (tự dịch trước)</label><label class="muted"><input type="checkbox" id="pa" ${showPA() ? 'checked' : ''}> Hiện phiên âm</label></div>
    <div class="gloss note" id="g">Chạm vào một từ Pāli để nghe, xem nghĩa và phân tích.</div>
    <div class="player">
      <label>Tốc độ <input type="range" id="rate" min="0.4" max="1.3" step="0.05" value="${Speech.prefs().rate || 0.8}"> <b id="rateV">${Speech.prefs().rate || 0.8}×</b></label>
      <label>Lặp mỗi câu <select id="rep">${[1, 2, 3, 5, 10].map(k => `<option value="${k}" ${k === PL.rep ? 'selected' : ''}>${k} lần</option>`).join('')}</select></label>
      <label>Nghỉ để đọc theo <select id="gap">${[0, 1, 2, 3, 5, 8].map(k => `<option value="${k}" ${k === PL.gap ? 'selected' : ''}>${k ? k + ' giây' : 'không nghỉ'}</option>`).join('')}</select></label>
      <label><input type="checkbox" id="loop" ${PL.loop ? 'checked' : ''}> Lặp lại cả bài</label>
    </div>
    <div class="row"><button id="all">▶ Nghe cả bài</button><button class="ghost" id="stop">■ Dừng</button><span class="muted" id="pst"></span></div></div>
    <div class="card">${t.lines.map((l, n) => `<p class="pali verse" data-n="${n}">${sp(l.pali)}<button type="button" class="speak loopbtn" data-line="${n}" aria-label="Lặp lại câu này" title="Lặp lại câu này">🔁</button><button type="button" class="speak micbtn" data-line="${n}" aria-label="Tự đọc và chấm điểm">🎤</button> ${wordsHtml(l.pali)}${pa(l.pali)}</p><p class="vi" ${hide ? 'style="filter:blur(5px)"' : ''} onclick="this.style.filter=''">${esc(l.vi)}</p>`).join('')}
    ${t.poem ? `<div class="note">${esc(t.poem).replace(/ \/ /g, '<br>')}</div>` : ''}${t.credit ? `<div class="muted">(${esc(t.credit)})</div>` : ''}</div>`;
  $('#h').onchange = e => { store.set('hideVi', e.target.checked); readText(id); };
  $('#pa').onchange = e => { store.set('showPA', e.target.checked); readText(id); };
  const lines = [...view.querySelectorAll('.verse')];
  // Trình phát: lặp mỗi câu N lần, nghỉ giữa các lần để người học đọc theo, có thể lặp cả bài hoặc lặp mãi một câu
  let run = 0;
  const savePL = () => store.set('player', PL);
  const stopAll = () => { run++; clearTimeout(playFrom.t); lines.forEach(x => x.classList.remove('playing')); view.querySelectorAll('.loopbtn.on').forEach(b => b.classList.remove('on')); $('#pst').textContent = ''; Speech.stop(); };
  function playFrom(n, rep = 0, only = null) {
    const my = run;
    lines.forEach(x => x.classList.remove('playing'));
    if (n >= t.lines.length) { if (PL.loop && only === null) n = 0; else { $('#pst').textContent = ''; return; } }
    lines[n].classList.add('playing'); lines[n].scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    $('#pst').textContent = only !== null ? `Đang lặp câu ${n + 1}…` : `Câu ${n + 1}/${t.lines.length}${PL.rep > 1 ? ` · lần ${rep + 1}/${PL.rep}` : ''}`;
    const next = () => { if (my !== run) return;
      playFrom.t = setTimeout(() => { if (my !== run) return;
        if (only !== null) playFrom(n, rep + 1, only); else if (rep + 1 < PL.rep) playFrom(n, rep + 1); else playFrom(n + 1); }, 300 + PL.gap * 1000); };
    Speech.say(t.lines[n].pali, { onend: next, onerror: next });
  }
  $('#all').onclick = () => { stopAll(); setTimeout(() => playFrom(0), 150); };
  $('#rate').oninput = e => { $('#rateV').textContent = e.target.value + '×'; Speech.setPref('rate', +e.target.value); };
  $('#rep').onchange = e => { PL.rep = +e.target.value; savePL(); };
  $('#gap').onchange = e => { PL.gap = +e.target.value; savePL(); };
  $('#loop').onchange = e => { PL.loop = e.target.checked; savePL(); };
  view.querySelectorAll('.loopbtn').forEach(b => b.onclick = e => { e.stopPropagation();
    const on = b.classList.contains('on'); stopAll(); if (on) return;
    b.classList.add('on'); const n = +b.dataset.line; setTimeout(() => playFrom(n, 0, n), 150); });
  view.querySelectorAll('.micbtn').forEach(b => b.onclick = () => {
    const p = b.closest('.verse'), nx = p.nextElementSibling;
    if (nx && nx.classList.contains('mic')) return nx.remove();
    const n = +b.dataset.line; p.after(micPanel(t.lines[n].pali, sc => saveBest(t.lines[n].pali, sc)));
  });
  $('#stop').onclick = stopAll;
  addEventListener('hashchange', stopAll, { once: true });
  view.querySelectorAll('.word').forEach(s => s.onclick = () => {
    view.querySelectorAll('.word.sel').forEach(x => x.classList.remove('sel')); s.classList.add('sel');
    const k = norm(s.dataset.w); const hits = FORMS.get(k) || []; Speech.say(s.dataset.w);
    $('#g').innerHTML = `<b class="pali">${esc(s.dataset.w.replace(/[.,!?;:“”"]/g, ''))}</b> ` + (hits.length ? hits.slice(0, 3).map(h => `→ <b class="pali">${esc(h.w.pali)}</b>: ${esc(h.w.vi)} ${abH(h.info)}<span class="muted">(${esc(h.info)})</span>`).join('<br>') : '<span class="muted">chưa có trong từ điển của app</span>');
  });
}

/* ---------- Bài tập ---------- */
function practiceList() {
  setTitle('Bài tập'); setTab('practice');
  const done = store.get('done', {});
  view.innerHTML = `<div class="card"><h3>Luyện theo kỹ năng</h3><div class="row">
      <a class="btn" href="#/practice/vocab-all">Trắc nghiệm từ vựng</a><a class="btn" href="#/practice/decl">Điền biến cách</a><a class="btn" href="#/practice/conj">Chia động từ</a></div>
      <div class="row" style="margin-top:8px"><a class="btn" href="#/match">🖼 Ghép từ với hình</a><a class="btn" href="#/practice/pic-all">🔎 Trắc nghiệm hình</a></div>
      <div class="row" style="margin-top:8px"><a class="btn" href="#/review">📅 Ôn tập hôm nay</a><a class="btn ghost" href="#/exam">📝 Thi thử cuối kỳ</a><a class="btn ghost" href="#/mistakes">📕 Sổ câu sai</a><a class="btn ghost" href="#/parse">🧩 Phân tích câu</a></div>
      <div class="muted" style="margin-top:6px">Theo ${esc(semName(SEM))} (đổi học kỳ ở trang Bài học)</div></div>
    ${Object.entries(D.exercises).map(([k, v]) => `<a class="card" href="#/practice/${k}"><b>${esc(lessonLabel(k))}: ${esc(lessonTitle(k))}</b><div class="muted">${v.length} câu ${done[doneKey(k)] ? `· <span class="ok">lần gần nhất ${done[doneKey(k)]}</span>` : ''}</div></a>`).join('')}`;
}
function makeGenerated(kind) {
  // sinh câu hỏi tự động: vocab-<bài>, decl(-key), conj(-tense)
  const out = [];
  if (kind.startsWith('pic')) return Pics.questions(kind.split('-')[1] || 'all');
  if (kind.startsWith('vocab')) {
    const l = kind.split('-')[1];
    const pool = D.vocab.filter(w => l === 'all' || String(w.lesson) === l);
    for (const w of shuffle(pool).slice(0, 15)) {
      let others = shuffle(D.vocab.filter(x => x.vi !== w.vi && x.pos === w.pos)).slice(0, 3);
      if (others.length < 3) others = others.concat(shuffle(D.vocab.filter(x => x.vi !== w.vi && !others.includes(x))).slice(0, 3 - others.length));
      others = others.map(x => x.vi);
      const opts = shuffle([w.vi, ...others]);
      out.push({ type: 'mcq', q: `“${w.pali}” nghĩa là gì?`, options: opts, answer: opts.indexOf(w.vi), pali: true, say: w.pali, w: w.pali });
    }
  } else if (kind.startsWith('decl')) {
    const key = kind.split('-')[1];
    let nouns = (key ? G.vocab : D.vocab).filter(w => declKey(w) && G.declensions[declKey(w)] && (!key || declKey(w) === key));
    if (!nouns.length) nouns = G.vocab.filter(w => declKey(w));
    for (let i = 0; i < 12; i++) {
      const w = pick(nouns), rows = decline(w), r = pick(rows), pl = Math.random() < .5;
      out.push({ type: 'fill', q: `${w.pali} (${w.vi}) → ${caseAb(rows.indexOf(r), pl ? 'pl' : 'sg')} (${r.case}, ${pl ? 'số nhiều' : 'số ít'})${r.mean ? ` (“${r.mean.split(',')[0]}”)` : ''}`, hint: '', answer: (pl ? r.plF : r.sgF).join(' / ') });
    }
  } else if (kind.startsWith('conj')) {
    const t0 = kind.split('-')[1];
    let verbs = D.vocab.filter(w => w.pos === 'động từ' && verbBase(w));
    if (verbs.length < 5) verbs = G.vocab.filter(w => w.pos === 'động từ' && verbBase(w));
    const subj = G.conjugation.pronouns, ts = tensesFor(SEM);
    for (let i = 0; i < 12; i++) {
      const w = pick(verbs), t = t0 || pick(ts), s = pick(subj), f = conjugate(w, t);
      out.push({ type: 'fill', q: `${s[0]} … (${w.pali} – ${w.vi}) · n${s[2] + 1} | ${s[3] === 'pl' ? 'sn' : 'si'} | ${TCODE[t]} (${TENSES[t]})`, hint: `${s[1]}`, answer: f[s[3]][s[2]] });
    }
  }
  return out;
}
function practice(set, o = {}) {
  const gen = !o.items && !D.exercises[set];
  if (!Pics.ready && (gen ? set.startsWith('pic') : (o.items || []).some(x => x.pic || x.optPics))) { setTitle(o.title || 'Trắc nghiệm hình', true); return Pics.needPics(() => practice(set, o)); }
  const items = o.items || (gen ? makeGenerated(set) : D.exercises[set]);
  if (!items || !items.length) return o.empty ? o.empty() : practiceList();
  setTitle(o.title || (gen ? 'Luyện tập' : lessonLabel(set) + ' – Bài tập'), true); setTab(o.tab || 'practice');
  let i = 0, score = 0, timer = null;
  const hash0 = location.hash, end = o.limit ? Date.now() + o.limit * 1000 : 0;
  const mark = (it, ok) => { if (typeof Study !== 'undefined') Study.answered(it, ok); };
  const fmt = ms => { const t = Math.max(0, Math.round(ms / 1000)); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0'); };
  if (end) timer = setInterval(() => {
    if (location.hash !== hash0) return clearInterval(timer);
    const el = $('#timer'); if (el) el.textContent = '⏱ ' + fmt(end - Date.now());
    if (Date.now() >= end) { clearInterval(timer); i = items.length; next(); }
  }, 1000);
  const next = () => {
    if (i >= items.length) {
      clearInterval(timer);
      if (!gen && !o.items) { const d = store.get('done', {}); d[doneKey(set)] = `${score}/${items.length}`; store.set('done', d); }
      if (typeof Study !== 'undefined') Study.markDay();
      const extra = o.onDone ? o.onDone(score, items.length) || '' : '';
      view.innerHTML = `<div class="card" style="text-align:center"><h2>Hoàn thành!</h2><div class="big">${score}/${items.length}</div><p class="muted">câu đúng</p>${extra}
        <div class="row" style="justify-content:center"><button id="again">Làm lại</button><a class="btn ghost" href="#/practice">Bài tập khác</a></div></div>`;
      $('#again').onclick = () => o.again ? o.again() : practice(set, o); return;
    }
    const it = items[i];
    const head = `<div class="muted">${end ? `<b id="timer">⏱ ${fmt(end - Date.now())}</b> · ` : ''}Câu ${i + 1}/${items.length} · đúng ${score}${it.answerSource && it.answerSource.includes('cần duyệt') ? ' · <span class="tag">đáp án cần duyệt</span>' : ''}</div><div class="progress"><i style="width:${i / items.length * 100}%"></i></div>${o.items ? '' : Teach.forPractice(set)}`;
    if (it.type === 'mcq') {
      view.innerHTML = `<div class="card">${head}<h3 class="${it.pali ? 'pali' : ''}" style="font-size:1.2rem">${it.say ? sp(it.say) : ''}${esc(it.q)}${it.say ? pa(it.say) : ''}</h3>${it.pic ? Pics.img(it.pic, 'qpic', 'hình cần đoán') : ''}<div class="opts ${it.optPics ? 'pics' : ''}">${it.options.map((o, k) => `<button class="opt" data-k="${k}">${it.optPics ? `${Pics.img(it.optPics[k], 'opic', 'hình ' + 'abcd'[k])}<span class="ovi">${'abcd'[k]}</span>` : `${'abcd'[k]}. ${it.paliOpts ? `<span class="pali">${esc(o)}</span>` : esc(o)}`}</button>`).join('')}</div><div id="fb"></div></div>`;
      view.querySelectorAll('.opt').forEach(b => b.onclick = () => {
        const k = +b.dataset.k; view.querySelectorAll('.opt').forEach(x => x.disabled = true);
        view.querySelectorAll('.opt')[it.answer].classList.add('ok');
        if (k === it.answer) score++; else b.classList.add('bad');
        mark(it, k === it.answer);
        if (it.optPics) view.querySelectorAll('.ovi').forEach((x, j) => { x.textContent = it.options[j]; });
        if (it.paliOpts) Speech.say(it.options[it.answer]);
        const wd = it.w && G.vocab.find(x => x.pali === it.w);
        $('#fb').innerHTML = `<p class="${k === it.answer ? 'ok' : 'bad'}">${k === it.answer ? '✓ Chính xác' : '✗ Chưa đúng'}</p>${wd ? `<div class="row wd">${it.pic || it.optPics ? '' : Pics.tag(it.w, 'wpic')}<div><b class="pali">${esc(it.w)}</b> ${sp(it.w)}<div>${esc(wd.vi)}</div></div></div>` : ''}<button id="n">Tiếp →</button>`;
        $('#n').onclick = () => { i++; next(); };
      });
    } else {
      const pv = it.type === 'translate' && it.dir === 'pv';
      const label = it.type === 'fill' ? 'Điền dạng đúng' : pv ? 'Dịch sang tiếng Việt' : 'Dịch sang tiếng Pāli';
      view.innerHTML = `<div class="card">${head}<div class="muted" style="margin-top:8px">${label}</div>
        <h3 class="${pv || it.type === 'fill' ? 'pali' : ''}" style="font-size:1.2rem">${pv ? sp(it.q) : ''}${esc(it.q)}${it.hint && it.hint !== it.answer ? ` <span class="muted">(${esc(it.hint)})</span>` : ''}</h3>
        <input type="text" id="a" autocomplete="off" autocapitalize="off" placeholder="Câu trả lời của bạn">${pv ? '' : '<div id="k"></div>'}
        <div class="row" style="margin-top:8px"><button id="c">Kiểm tra</button><button class="ghost" id="s">Xem đáp án</button></div><div id="fb"></div></div>`;
      const a = $('#a'); if (!pv) $('#k').append(keypad(a)); a.focus();
      const finish = res => {
        $('#c').disabled = $('#s').disabled = true;
        const ans = `<p>Đáp án: ${pv ? '' : sp(it.answer.split(' / ')[0])}<b class="${pv ? '' : 'pali'}">${esc(it.answer)}</b></p>`;
        if (res === 'self') {
          $('#fb').innerHTML = ans + `<p class="muted">So với câu bạn dịch, bạn tự chấm:</p><div class="row"><button id="y">Tôi đúng ✓</button><button class="ghost" id="no">Tôi sai</button></div>`;
          $('#y').onclick = () => { score++; mark(it, true); i++; next(); }; $('#no').onclick = () => { mark(it, false); i++; next(); };
          return;
        }
        if (res !== 'bad') score++;
        mark(it, res !== 'bad');
        $('#fb').innerHTML = `<p class="${res === 'bad' ? 'bad' : 'ok'}">${res === 'ok' ? '✓ Chính xác' : res === 'near' ? '✓ Đúng, nhưng chú ý dấu Pāli (ā, ṃ, ṭ…)' : '✗ Chưa đúng'}</p>${ans}<button id="n">Tiếp →</button>`;
        $('#n').onclick = () => { i++; next(); };
      };
      $('#c').onclick = () => { if (!a.value.trim()) return a.focus(); const r = check(a.value, it.answer); finish(pv ? (r === 'bad' ? 'self' : r) : (it.type === 'translate' && r === 'bad' ? 'self' : r)); };
      a.onkeydown = e => { if (e.key === 'Enter') $('#c').click(); };
      $('#s').onclick = () => finish(it.type === 'translate' ? 'self' : 'bad');
    }
  };
  next();
}

/* ---------- Luyện đọc thành tiếng ---------- */
function speakPractice(src) {
  setTitle('Luyện đọc thành tiếng', true); setTab('read');
  const sources = [['texts', 'Bài kệ & câu tụng'], ['sentences', 'Câu ví dụ – ' + semName(SEM)], ...[...new Set(D.vocab.map(w => String(w.lesson)))].map(l => ['vocab-' + l, 'Từ vựng ' + lessonLabel(l)])];
  src = src || store.get('speakSrc', 'texts');
  if (!sources.some(x => x[0] === src)) src = 'texts';
  const items = src === 'texts' ? G.texts.flatMap(t => t.lines.map(l => ({ pali: l.pali, vi: l.vi, from: t.title }))) :
    src === 'sentences' ? D.sentences.map(x => ({ pali: x.pali, vi: x.vi, from: lessonLabel(String(x.lesson)) })) :
    D.vocab.filter(w => 'vocab-' + w.lesson === src).map(w => ({ pali: w.pali, vi: w.vi, from: lessonLabel(String(w.lesson)) }));
  let i = 0;
  const best = store.get('best', {});
  const done = items.filter(x => best[x.pali] >= 80).length;
  view.innerHTML = `<div class="card"><div class="row"><select id="src">${sources.map(([k, n]) => `<option value="${k}" ${k === src ? 'selected' : ''}>${esc(n)}</option>`).join('')}</select></div>
    <div class="muted" style="margin-top:6px">Đạt từ 80% trở lên: ${done}/${items.length}</div><div class="progress"><i style="width:${items.length ? done / items.length * 100 : 0}%"></i></div></div>
    <div class="card" id="item"></div>
    <div class="row" style="justify-content:space-between"><button class="ghost" id="prev">← Trước</button><button id="next">Tiếp →</button></div>
    <div class="note">Cách dùng: bấm “🎤 Đọc & chấm điểm”, đọc to, rõ; đọc xong máy tự dừng và chấm ngay (cần mạng), so với cách “đọc như tiếng Việt” trong Bài 3. Nút “⏺ Ghi âm” để nghe lại giọng mình; khi không có mạng có thể chấm từ bản ghi (chậm hơn, lần đầu tải khoảng 80 MB). Điểm chỉ để tự luyện.</div>`;
  $('#src').onchange = e => { store.set('speakSrc', e.target.value); speakPractice(e.target.value); };
  const draw = () => {
    const it = items[i]; const b = store.get('best', {})[it.pali];
    $('#item').innerHTML = `<div class="muted">${i + 1}/${items.length} · ${esc(it.from)}${b !== undefined ? ` · điểm cao nhất: <b>${b}%</b>` : ''}</div>
      <p class="pali" style="font-size:1.5rem;margin:.4em 0">${esc(it.pali)}</p><p class="vi">${esc(it.vi)}</p>
      <p class="muted">Cách đọc: <i>${esc(Speech.toViet(it.pali))}</i></p>`;
    $('#item').append(micPanel(it.pali, sc => saveBest(it.pali, sc)));
  };
  $('#prev').onclick = () => { i = (i - 1 + items.length) % items.length; draw(); };
  $('#next').onclick = () => { i = (i + 1) % items.length; draw(); };
  draw();
}

/* ---------- Giọng đọc ---------- */
function settings() {
  setTitle('Giọng đọc', true); setTab('home');
  if (!Speech.available()) { view.innerHTML = '<div class="card">Trình duyệt này không hỗ trợ đọc thành tiếng. Anh/chị thử Chrome hoặc Safari bản mới.</div>'; return; }
  const MODES = [['vi', 'Đọc như tiếng Việt', 'giọng tiếng Việt, theo cách đọc trong Bài 3 (vd. Buddhassa → “bút đát xa”)'],
    ['hi', 'Pāli chuẩn – giọng Hindi', 'rõ âm bật hơi (bh, dh, kh), âm uốn lưỡi (ṭ, ḍ, ṇ), nguyên âm dài'],
    ['id', 'Giọng Indonesia', 'đọc chữ La-tinh, nguyên âm gần với Pāli']];
  const draw = () => {
    const P = Speech.prefs(), cur = Speech.current(), mode = P.mode || (cur ? (/^hi/i.test(cur.lang) ? 'hi' : /^id/i.test(cur.lang) ? 'id' : 'vi') : 'vi');
    const vs = Speech.list(mode);
    const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    const help = { hi: ios ? 'iPhone: Cài đặt → Trợ năng → Nội dung được đọc → Giọng nói → Tiếng Hindi → chọn và tải giọng (vd. Lekha).' : 'Android: Cài đặt → Ngôn ngữ → Chuyển văn bản thành giọng nói → Công cụ của Google → Cài đặt → Cài đặt dữ liệu giọng nói → tải Tiếng Hindi.',
      id: ios ? 'iPhone: Cài đặt → Trợ năng → Nội dung được đọc → Giọng nói → Tiếng Indonesia → tải giọng.' : 'Android: tải dữ liệu giọng nói Tiếng Indonesia trong Công cụ chuyển văn bản thành giọng nói của Google.',
      vi: ios ? 'iPhone: Cài đặt → Trợ năng → Nội dung được đọc → Giọng nói → Tiếng Việt.' : 'Android: tải dữ liệu giọng nói Tiếng Việt trong Công cụ chuyển văn bản thành giọng nói của Google.' };
    view.innerHTML = `<div class="card"><h2>Giọng đọc Pāli</h2>
      <p class="muted">App dùng giọng đọc có sẵn trên máy (nghe được cả khi không có mạng). Pāli không có giọng đọc riêng, nên chọn một trong ba kiểu đọc:</p>
      ${MODES.map(([k, n, d]) => `<label class="opt-row"><input type="radio" name="m" value="${k}" ${k === mode ? 'checked' : ''}> <span><b>${n}</b><br><span class="muted">${d}</span></span></label>`).join('')}
      <p><label><input type="checkbox" id="pa" ${showPA() ? 'checked' : ''}> Hiện phiên âm dưới từ và câu Pāli (vd. Buddhassa [bút đát xa])</label></p>
      <p>Đang dùng: <b>${cur ? esc(cur.name + ' (' + cur.lang + ')') : 'giọng mặc định của máy cho ' + esc(Speech.LANG[mode] || 'vi-VN')}</b></p>
      ${vs.length > 1 ? `<label>Chọn giọng cụ thể <select id="v"><option value="">Tự chọn</option>${vs.map(v => `<option value="${esc(Speech.voiceKey(v))}" ${P.voice === Speech.voiceKey(v) ? 'selected' : ''}>${esc(v.name)} – ${esc(v.lang)}</option>`).join('')}</select></label>` : ''}
      ${!vs.length ? `<div class="note">Chưa thấy giọng ${({ vi: 'tiếng Việt', hi: 'tiếng Hindi', id: 'tiếng Indonesia' })[mode]} trên máy. Máy sẽ thử dùng giọng mặc định của ngôn ngữ này; nếu vẫn đọc giọng khác, hãy tải giọng: ${esc(help[mode])}</div>` : ''}
      <p><label>Tốc độ: <input type="range" id="r" min="0.5" max="1.2" step="0.05" value="${P.rate || 0.8}"> <span id="rv">${P.rate || 0.8}</span></label></p>
      <div class="row"><button data-say="Namo tassa bhagavato arahato sammāsambuddhassa">🔊 Nghe thử</button><button class="ghost" data-say="Manopubbaṅgamā dhammā, manoseṭṭhā manomayā">🔊 Kệ Pháp Cú</button></div></div>
      <div class="note">Không nghe thấy tiếng? Tăng âm lượng; trên iPhone gạt tắt chế độ im lặng. Nên mở app bằng Chrome (Android) hoặc Safari (iPhone), không mở bên trong Zalo/Facebook. Giọng máy chỉ để tham khảo; cách đọc chuẩn xin nghe Ni Sư giảng trong video Bài 3.</div>`;
    view.querySelectorAll('input[name=m]').forEach(r => r.onchange = () => { Speech.setPref('mode', r.value); Speech.setPref('voice', ''); draw(); Speech.say('Namo tassa bhagavato arahato sammāsambuddhassa'); });
    if ($('#v')) $('#v').onchange = e => { Speech.setPref('voice', e.target.value); draw(); };
    $('#r').oninput = e => { $('#rv').textContent = e.target.value; Speech.setPref('rate', +e.target.value); };
    $('#pa').onchange = e => store.set('showPA', e.target.checked);
  };
  draw(); Speech.ready().then(() => location.hash === '#/settings' && draw());
}

/* ---------- Định tuyến ---------- */
function route() {
  const h = location.hash.replace(/^#\/?/, '').split('/');
  window.scrollTo(0, 0);
  switch (h[0]) {
    case '': return home();
    case 'lesson': return lesson(h[1]);
    case 'sem': setSem(h[1]); return h[2] ? location.replace('#/lesson/' + h[2]) : location.replace('#/');
    case 'alphabet': return alphabet();
    case 'vocab': return vocab(h[1]);
    case 'grammar': return h[1] === 'decl' ? declTable(h[2]) : h[1] === 'conj' ? conjTable(h[2]) : grammar();
    case 'learn': return h[1] ? Lecture.page(h[1]) : Lecture.list();
    case 'analyze': return analyze();
    case 'review': return Study.review();
    case 'mistakes': return Study.mistakes();
    case 'exam': return Study.exam(h[1]);
    case 'parse': return Study.parse(h[1]);
    case 'progress': return Study.progress();
    case 'account': return Account.page();
    case 'match': return Pics.match(h[1]);
    case 'print': return Study.print();
    case 'settings': return settings();
    case 'speak': return speakPractice(h[1]);
    case 'read': return h[1] ? readText(h[1]) : readList();
    case 'practice': return h[1] ? practice(decodeURIComponent(h[1])) : practiceList();
    default: return home();
  }
}
const updOnline = () => $('#offline').hidden = navigator.onLine;
addEventListener('online', updOnline); addEventListener('offline', updOnline);
const getJSON = u => fetch(u).then(r => { if (!r.ok) throw new Error(u + ': ' + r.status); return r.json(); });
getJSON('data/semesters.json').then(list => { SEMS = list; return Promise.all(list.map(x => getJSON('data/' + x.id + '.json').then(d => ALL[x.id] = d))); })
  .then(() => Lecture.load().catch(() => {})) // thiếu lời giảng thì phần còn lại của app vẫn chạy
  .then(() => { mergeAll(); setSem(ALL[SEM] ? SEM : SEMS[0].id); buildForms(); addEventListener('hashchange', route); route(); updOnline(); Pics.load().catch(() => {}); Examples.load().catch(() => {}); })
  .catch(e => view.innerHTML = `<div class="card bad">Không tải được dữ liệu: ${esc(e.message)}</div>`);
if ('serviceWorker' in navigator && location.protocol !== 'file:') navigator.serviceWorker.register('sw.js').catch(() => {});
