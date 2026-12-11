/* Học Pāli căn bản – web app (PWA), không cần build. Dữ liệu: data/hk1.json */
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

let D; // dữ liệu
const FORMS = new Map(); // dạng biến đổi -> phân tích

/* ---------- Ngữ pháp: sinh dạng biến cách & chia động từ ---------- */
function decline(noun) {
  const t = D.declensions[noun.stem === 'a' ? 'nam_a' : 'nam_i'];
  const root = noun.pali.slice(0, -1);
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
  for (const w of D.vocab) {
    add(w.pali, { w, info: w.pos });
    if (w.pos === 'danh từ' && w.stem) for (const r of decline(w)) {
      r.sgF.forEach(f => add(f, { w, info: `${r.case}, số ít` }));
      r.plF.forEach(f => add(f, { w, info: `${r.case}, số nhiều` }));
    }
    if (w.pos === 'động từ') for (const t of ['present', 'future']) {
      const c = conjugate(w, t); if (!c) continue;
      ['sg', 'pl'].forEach(n => c[n].forEach((f, i) => f.split(' / ').forEach(x =>
        add(x, { w, info: `${t === 'present' ? 'hiện tại' : 'tương lai'}, ngôi ${i + 1} ${n === 'sg' ? 'số ít' : 'số nhiều'}` }))));
    }
  }
  function add(f, a) { const k = norm(f); if (!FORMS.has(k)) FORMS.set(k, []); const l = FORMS.get(k); if (!l.some(x => x.w === a.w && x.info === a.info)) l.push(a); }
}

/* ---------- Khung ---------- */
function setTitle(t, back) { $('#title').textContent = t; $('#back').hidden = !back; }
$('#back').onclick = () => history.length > 1 ? history.back() : (location.hash = '#/');
function setTab(tab) { document.querySelectorAll('.tabs a').forEach(a => a.classList.toggle('on', a.dataset.tab === tab)); }
const lessonTitle = id => (D.lessons.find(l => String(l.id) === String(id)) || {}).title || '';
const lessonLabel = id => id === '4b' ? 'Từ loại' : 'Bài ' + id;
function keypad(input) {
  const k = document.createElement('div'); k.className = 'keys';
  PALI_KEYS.forEach(c => { const b = document.createElement('button'); b.type = 'button'; b.textContent = c;
    b.onclick = () => { const s = input.selectionStart ?? input.value.length; input.value = input.value.slice(0, s) + c + input.value.slice(input.selectionEnd ?? s); input.focus(); input.setSelectionRange(s + 1, s + 1); }; k.append(b); });
  return k;
}

/* ---------- Trang chủ & bài học ---------- */
function home() {
  setTitle('Học Pāli – Học kỳ 1'); setTab('home');
  const done = store.get('done', {});
  view.innerHTML = `
    <div class="card"><h2>Cổ ngữ Pāli căn bản</h2>
      <div class="muted">Theo tài liệu của ${esc(D.meta.author)} · Khoa Phật học Từ xa, HVPGVN tại TP.HCM</div>
      <div class="note">Bản thử nghiệm: nội dung đang chờ duyệt. Đáp án có nhãn “cần duyệt” do người soạn app tự làm.</div>
    </div>
    <div class="row" style="margin-bottom:12px"><a class="btn" href="#/alphabet">🔤 Mẫu tự & phát âm</a><a class="btn ghost" href="#/vocab">🃏 Ôn từ vựng</a><a class="btn ghost" href="#/speak">🎤 Luyện đọc & chấm điểm</a><a class="btn ghost" href="#/settings">🔊 Giọng đọc</a></div>
    ${D.lessons.map(l => `<a class="card" href="#/lesson/${l.id}"><div class="row"><span class="num">${esc(l.id === '4b' ? '4' : l.id)}</span><div style="flex:1"><b>${esc(l.title)}</b>
      ${done[l.id] ? '<div class="muted ok">✓ Đã làm bài tập</div>' : ''}</div></div></a>`).join('')}`;
}
function lesson(id) {
  const l = D.lessons.find(x => String(x.id) === id); if (!l) return home();
  setTitle(lessonLabel(l.id), true); setTab('home');
  const vids = D.videos.filter(v => v.lessons.map(String).includes(String(l.id)));
  const words = D.vocab.filter(w => String(w.lesson) === String(l.id));
  const texts = D.texts.filter(t => String(t.lesson) === String(l.id));
  const sents = D.sentences.filter(s => String(s.lesson) === String(l.id));
  const ex = D.exercises[l.id];
  const decl = { 5: 'nam_a', 6: 'nam_a', 11: 'nam_i', 12: 'nam_i' }[l.id];
  const tense = { 9: 'present', 14: 'future' }[l.id];
  view.innerHTML = `<div class="card"><h2>${esc(l.title)}</h2>${(l.summary || []).map(s => `<p>${esc(s)}</p>`).join('')}</div>
    ${vids.map(v => `<div class="card"><h3>🎬 Video bài giảng: ${esc(v.title)}</h3>
      <div class="video" data-yt="${v.youtube}"><button class="ghost" style="position:absolute;inset:0;margin:auto;width:max-content;height:max-content;background:#fff">▶ Xem video (cần mạng)</button></div>
      <a class="muted" href="https://www.youtube.com/watch?v=${v.youtube}" target="_blank" rel="noopener">Mở trên YouTube ↗</a></div>`).join('')}
    ${l.kind === 'alphabet' ? `<a class="card" href="#/alphabet"><b>🔤 Bảng mẫu tự và cách phát âm</b><div class="muted">41 mẫu tự: 8 nguyên âm, 33 phụ âm</div></a>` : ''}
    ${decl ? `<a class="card" href="#/grammar/decl/${decl}"><b>📐 Bảng biến cách: ${esc(D.declensions[decl].title)}</b></a>` : ''}
    ${tense ? `<a class="card" href="#/grammar/conj/${tense}"><b>📐 ${esc(D.conjugation[tense].title)}</b></a>` : ''}
    ${texts.map(t => `<a class="card" href="#/read/${t.id}"><b>📜 ${esc(t.title)}</b><div class="pali muted">${esc(t.lines[0].pali)}</div></a>`).join('')}
    ${sents.length ? `<div class="card"><h3>Câu ví dụ</h3>${sents.map(s => `<p class="pali verse">${sp(s.pali)} ${esc(s.pali)}</p><p class="vi">${esc(s.vi)}</p>`).join('')}</div>` : ''}
    ${words.length ? `<div class="card"><h3>Từ vựng (${words.length})</h3><div class="row" style="margin-bottom:8px"><a class="btn" href="#/vocab/${l.id}">🃏 Học bằng thẻ</a><a class="btn ghost" href="#/practice/vocab-${l.id}">Trắc nghiệm</a></div>
      <table>${words.map(w => `<tr><td class="pali">${sp(w.pali)}<b>${esc(w.pali)}</b></td><td>${esc(w.vi)}</td></tr>`).join('')}</table></div>` : ''}
    ${ex ? `<a class="card" href="#/practice/${l.id}"><b>✍️ Làm bài tập (${ex.length} câu)</b></a>` : ''}`;
  view.querySelectorAll('.video').forEach(v => v.querySelector('button').onclick = () =>
    v.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${v.dataset.yt}" allow="encrypted-media; picture-in-picture" allowfullscreen title="Video bài giảng"></iframe>`);
}

/* ---------- Mẫu tự ---------- */
function alphabet() {
  setTitle('Mẫu tự & phát âm', true); setTab('grammar');
  const A = D.alphabet;
  const cell = (l, ex, mean, how) => `<button class="letter" data-i="${esc(`${l}|${how}|${ex}|${mean}`)}"><b>${esc(l)}</b></button>`;
  view.innerHTML = `<div class="card"><h2>41 mẫu tự Pāli</h2><div class="muted">8 nguyên âm (sara) và 33 phụ âm (byañjana). Chạm vào một chữ để xem cách đọc.</div>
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
  setTitle('Từ vựng', !!filter); setTab('vocab');
  const lessonsWithVocab = [...new Set(D.vocab.map(w => String(w.lesson)))];
  const sel = filter || store.get('vocabFilter', 'all');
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
    <div class="row" style="justify-content:center"><button class="ghost" id="no">Chưa nhớ</button><button id="yes">Đã nhớ ✓</button></div>
    <div id="micbox"></div><p class="muted" style="text-align:center">Chạm vào thẻ để lật · <button class="ghost" id="say">🔊 Nghe</button> <button class="ghost" id="mic">🎤 Tự đọc</button> <label><input type="checkbox" id="auto" ${store.get('autoSay', false) ? 'checked' : ''}> tự đọc</label></p>`;
  $('#say').onclick = () => deck.length && Speech.say(deck[i % deck.length].pali);
  $('#mic').onclick = () => { const m = $('#micbox'); if (m.firstChild) return m.innerHTML = ''; const w = deck[i % deck.length]; m.append(micPanel(w.pali, sc => saveBest(w.pali, sc))); };
  $('#auto').onchange = e => store.set('autoSay', e.target.checked);
  $('#f').onchange = e => { store.set('vocabFilter', e.target.value); filter ? location.hash = '#/vocab' : vocab(); };
  $('#rev').onchange = e => { store.set('vocabReverse', e.target.checked); vocab(filter); };
  const card = $('#card');
  const show = () => {
    card.classList.remove('flip'); if ($('#micbox')) $('#micbox').innerHTML = '';
    if (!deck.length) return;
    const w = deck[i % deck.length];
    if (store.get('autoSay', false) && !reverse) Speech.say(w.pali);
    const front = `<div class="big pali">${esc(w.pali)}</div><div class="muted">${esc(w.pos)}</div>`;
    const back = `<div class="big" style="font-size:1.4rem">${esc(w.vi)}</div><div class="muted pali">${esc(w.pali)} · ${esc(w.pos)} · ${esc(lessonLabel(String(w.lesson)))}</div>`;
    setTimeout(() => { $('.front', card).innerHTML = reverse ? back.replace(/<div class="muted pali">.*<\/div>/, `<div class="muted">${esc(w.pos)}</div>`) : front; $('.back', card).innerHTML = reverse ? front + `<div class="muted">${esc(w.vi)}</div>` : back; }, 150);
  };
  card.onclick = () => card.classList.toggle('flip');
  const grade = ok => { const w = deck[i % deck.length]; srs[w.pali] = ok ? Math.min((srs[w.pali] || 0) + 1, 5) : 0; store.set('srs', srs); i++; show(); };
  $('#yes').onclick = () => grade(true); $('#no').onclick = () => grade(false);
  show();
}

/* ---------- Ngữ pháp ---------- */
function grammar() {
  setTitle('Ngữ pháp'); setTab('grammar');
  view.innerHTML = `
    <a class="card" href="#/alphabet"><b>🔤 Mẫu tự & cách phát âm</b><div class="muted">Bài 3</div></a>
    ${Object.entries(D.declensions).map(([k, d]) => `<a class="card" href="#/grammar/decl/${k}"><b>📐 Biến cách: ${esc(d.title)}</b><div class="muted">8 cách × 2 số · mẫu: ${esc(d.model)} (${esc(d.modelVi)})</div></a>`).join('')}
    ${['present', 'future'].map(t => `<a class="card" href="#/grammar/conj/${t}"><b>📐 Chia động từ: ${esc(D.conjugation[t].title)}</b></a>`).join('')}
    <div class="card"><h3>Luyện tập</h3><div class="row"><a class="btn" href="#/practice/decl">Điền biến cách</a><a class="btn" href="#/practice/conj">Chia động từ</a><a class="btn ghost" href="#/analyze">🔎 Tra & phân tích từ</a></div></div>`;
}
function declTable(key) {
  const d = D.declensions[key]; if (!d) return grammar();
  setTitle('Bảng biến cách', true); setTab('grammar');
  const nouns = D.vocab.filter(w => w.stem === (key === 'nam_a' ? 'a' : 'i'));
  const model = nouns.find(w => w.pali === d.model) || { pali: d.model, vi: d.modelVi, stem: key === 'nam_a' ? 'a' : 'i' };
  view.innerHTML = `<div class="card"><h2>${esc(d.title)}</h2>
    <div class="scroll"><table><tr><th>Cách</th><th class="hide-sm">Cách dùng</th><th>Số ít</th><th>Số nhiều</th></tr>
    ${d.rows.map((r, i) => `<tr><td><b>${i + 1}. ${esc(r.case)}</b><div class="muted">${esc(r.pali)} · ${r.en}</div>${r.mean ? `<div class="muted show-sm">“${esc(r.mean)}”</div>` : ''}</td><td class="hide-sm">${esc(r.use)}${r.mean ? `<div class="muted">“${esc(r.mean)}”</div>` : ''}</td><td class="pali">-${r.sg.map(esc).join(', -')}</td><td class="pali">-${r.pl.map(esc).join(', -')}</td></tr>`).join('')}</table></div></div>
    <div class="card"><div class="muted">Chạm vào một dạng để nghe.</div><div class="row"><b>Biến cách từ:</b><select id="n">${nouns.map(w => `<option value="${esc(w.pali)}" ${w.pali === model.pali ? 'selected' : ''}>${esc(w.pali)} – ${esc(w.vi)}</option>`).join('')}</select></div><div id="t" class="scroll" style="margin-top:8px"></div></div>
    <a class="btn" href="#/practice/decl-${key}">Luyện điền biến cách</a>`;
  const draw = name => {
    const w = nouns.find(x => x.pali === name) || model;
    $('#t').innerHTML = `<table><tr><th>Cách</th><th>Số ít</th><th>Số nhiều</th></tr>${decline(w).map((r, i) => `<tr><td>${i + 1}. ${esc(r.case)}</td><td class="pali">${r.sgF.map(f => `<span class="word" data-say="${esc(f)}">${esc(f)}</span>`).join(', ')}</td><td class="pali">${r.plF.map(f => `<span class="word" data-say="${esc(f)}">${esc(f)}</span>`).join(', ')}</td></tr>`).join('')}</table>`;
  };
  $('#n').onchange = e => draw(e.target.value); draw(model.pali);
}
const say1 = f => /^-/.test(f) ? esc(f) : f.split(' / ').map(x => `<span class="word" data-say="${esc(x)}">${esc(x)}</span>`).join(' / ');
function conjTable(t) {
  const c = D.conjugation[t]; if (!c) return grammar();
  setTitle('Chia động từ', true); setTab('grammar');
  const P = D.conjugation.persons;
  const tbl = f => `<table><tr><th>Ngôi</th><th>Số ít</th><th>Số nhiều</th></tr>${P.map((p, i) => `<tr><td>${p.label}<div class="muted">${esc(p.vi)}</div></td><td class="pali">${say1(f.sg[i])}</td><td class="pali">${say1(f.pl[i])}</td></tr>`).join('')}</table>`;
  const verbs = D.vocab.filter(w => w.pos === 'động từ' && verbBase(w));
  view.innerHTML = `<div class="card"><h2>${esc(c.title)}</h2><h3>Vĩ ngữ</h3>${tbl({ sg: c.endings.sg.map(e => '-' + e), pl: c.endings.pl.map(e => '-' + e) })}
    <div class="note">Động từ = (tiếp đầu ngữ) + ngữ căn + động từ tướng + vĩ ngữ. Ví dụ: āharati = ā + √har + a + ti.</div></div>
    ${c.examples.map(e => `<div class="card"><h3 class="pali">${esc(e.base.toUpperCase())} <span class="muted">(${esc(e.vi)})</span></h3>${tbl(e.forms)}</div>`).join('')}
    ${c.list ? `<div class="card"><h3>Các động từ chia tương tự</h3><table>${c.list.map(x => `<tr><td class="pali">${sp(x[0])}${esc(x[0])}</td><td>${esc(x[1])}</td></tr>`).join('')}</table></div>` : ''}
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
    $('#r').innerHTML = hits.length ? hits.map(h => `<p>${sp(q.value)}<b class="pali">${esc(h.w.pali)}</b> – ${esc(h.w.vi)}<br><span class="muted">${esc(h.info)} · ${esc(lessonLabel(String(h.w.lesson)))}</span></p>`).join('') : '<p class="muted">Chưa có trong dữ liệu HK1.</p>'; };
  q.oninput = run; $('#k').onclick = () => setTimeout(run);
}

/* ---------- Luyện đọc ---------- */
const saveBest = (text, sc) => { const b = store.get('best', {}); if (!(b[text] >= sc)) { b[text] = sc; store.set('best', b); } };
function readList() {
  setTitle('Luyện đọc'); setTab('read');
  view.innerHTML = D.texts.map(t => `<a class="card" href="#/read/${t.id}"><b>${esc(t.title)}</b><div class="pali muted">${esc(t.lines[0].pali)}</div></a>`).join('') +
    `<a class="card" href="#/speak"><b>🎤 Luyện đọc thành tiếng & chấm điểm</b><div class="muted">Tự đọc từ, câu, bài kệ; app ghi âm và chấm điểm phát âm</div></a>` +
    `<a class="card" href="#/read/sentences"><b>Câu ví dụ trong các bài (${D.sentences.length})</b><div class="muted">Đọc câu, chạm vào từng từ để phân tích</div></a>`;
}
function wordsHtml(line) {
  return line.split(/(\s+)/).map(tok => /\S/.test(tok) ? `<span class="word" data-w="${esc(tok)}">${esc(tok)}</span>` : tok).join('');
}
function readText(id) {
  const isS = id === 'sentences';
  const t = isS ? { title: 'Câu ví dụ', lines: D.sentences } : D.texts.find(x => x.id === id);
  if (!t) return readList();
  setTitle(t.title, true); setTab('read');
  const hide = store.get('hideVi', false);
  view.innerHTML = `<div class="card"><div class="row"><label class="muted"><input type="checkbox" id="h" ${hide ? 'checked' : ''}> Ẩn nghĩa tiếng Việt (tự dịch trước)</label></div>
    <div class="gloss note" id="g">Chạm vào một từ Pāli để nghe, xem nghĩa và phân tích.</div>
    <div class="row"><button id="all">▶ Nghe cả bài</button><button class="ghost" id="stop">■ Dừng</button></div></div>
    <div class="card">${t.lines.map((l, n) => `<p class="pali verse" data-n="${n}">${sp(l.pali)}<button type="button" class="speak micbtn" data-line="${n}" aria-label="Tự đọc và chấm điểm">🎤</button> ${wordsHtml(l.pali)}</p><p class="vi" ${hide ? 'style="filter:blur(5px)"' : ''} onclick="this.style.filter=''">${esc(l.vi)}</p>`).join('')}
    ${t.poem ? `<div class="note">${esc(t.poem).replace(/ \/ /g, '<br>')}</div>` : ''}${t.credit ? `<div class="muted">(${esc(t.credit)})</div>` : ''}</div>`;
  $('#h').onchange = e => { store.set('hideVi', e.target.checked); readText(id); };
  const lines = [...view.querySelectorAll('.verse')];
  const playFrom = n => { lines.forEach(x => x.classList.remove('playing')); if (n >= t.lines.length) return; lines[n].classList.add('playing');
    Speech.say(t.lines[n].pali, { onend: () => setTimeout(() => lines[n].classList.contains('playing') && playFrom(n + 1), 400) }); };
  $('#all').onclick = () => playFrom(0);
  view.querySelectorAll('.micbtn').forEach(b => b.onclick = () => {
    const p = b.closest('.verse'), nx = p.nextElementSibling;
    if (nx && nx.classList.contains('mic')) return nx.remove();
    const n = +b.dataset.line; p.after(micPanel(t.lines[n].pali, sc => saveBest(t.lines[n].pali, sc)));
  });
  $('#stop').onclick = () => { lines.forEach(x => x.classList.remove('playing')); Speech.stop(); };
  view.querySelectorAll('.word').forEach(s => s.onclick = () => {
    view.querySelectorAll('.word.sel').forEach(x => x.classList.remove('sel')); s.classList.add('sel');
    const k = norm(s.dataset.w); const hits = FORMS.get(k) || []; Speech.say(s.dataset.w);
    $('#g').innerHTML = `<b class="pali">${esc(s.dataset.w.replace(/[.,!?;:“”"]/g, ''))}</b> ` + (hits.length ? hits.slice(0, 3).map(h => `→ <b class="pali">${esc(h.w.pali)}</b>: ${esc(h.w.vi)} <span class="muted">(${esc(h.info)})</span>`).join('<br>') : '<span class="muted">chưa có trong từ điển của app</span>');
  });
}

/* ---------- Bài tập ---------- */
function practiceList() {
  setTitle('Bài tập'); setTab('practice');
  const done = store.get('done', {});
  view.innerHTML = `<div class="card"><h3>Luyện theo kỹ năng</h3><div class="row">
      <a class="btn" href="#/practice/vocab-all">Trắc nghiệm từ vựng</a><a class="btn" href="#/practice/decl">Điền biến cách</a><a class="btn" href="#/practice/conj">Chia động từ</a></div></div>
    ${Object.entries(D.exercises).map(([k, v]) => `<a class="card" href="#/practice/${k}"><b>${esc(lessonLabel(k))}: ${esc(lessonTitle(k))}</b><div class="muted">${v.length} câu ${done[k] ? `· <span class="ok">lần gần nhất ${done[k]}</span>` : ''}</div></a>`).join('')}`;
}
function makeGenerated(kind) {
  // sinh câu hỏi tự động: vocab-<bài>, decl(-key), conj(-tense)
  const out = [];
  if (kind.startsWith('vocab')) {
    const l = kind.split('-')[1];
    const pool = D.vocab.filter(w => l === 'all' || String(w.lesson) === l);
    for (const w of shuffle(pool).slice(0, 15)) {
      let others = shuffle(D.vocab.filter(x => x.vi !== w.vi && x.pos === w.pos)).slice(0, 3);
      if (others.length < 3) others = others.concat(shuffle(D.vocab.filter(x => x.vi !== w.vi && !others.includes(x))).slice(0, 3 - others.length));
      others = others.map(x => x.vi);
      const opts = shuffle([w.vi, ...others]);
      out.push({ type: 'mcq', q: `“${w.pali}” nghĩa là gì?`, options: opts, answer: opts.indexOf(w.vi), pali: true, say: w.pali });
    }
  } else if (kind.startsWith('decl')) {
    const key = kind.split('-')[1];
    const nouns = D.vocab.filter(w => w.stem && (!key || w.stem === (key === 'nam_a' ? 'a' : 'i')));
    for (let i = 0; i < 12; i++) {
      const w = pick(nouns), rows = decline(w), r = pick(rows), pl = Math.random() < .5;
      out.push({ type: 'fill', q: `${w.pali} (${w.vi}) → ${r.case}, ${pl ? 'số nhiều' : 'số ít'}${r.mean ? ` (“${r.mean.split(',')[0]}”)` : ''}`, hint: '', answer: (pl ? r.plF : r.sgF).join(' / ') });
    }
  } else if (kind.startsWith('conj')) {
    const t0 = kind.split('-')[1];
    const verbs = D.vocab.filter(w => w.pos === 'động từ' && verbBase(w));
    const subj = D.conjugation.pronouns;
    for (let i = 0; i < 12; i++) {
      const w = pick(verbs), t = t0 || pick(['present', 'future']), s = pick(subj), f = conjugate(w, t);
      out.push({ type: 'fill', q: `${s[0]} … (${w.pali} – ${w.vi}) · ${t === 'present' ? 'hiện tại' : 'tương lai'}`, hint: `${s[1]}`, answer: f[s[3]][s[2]] });
    }
  }
  return out;
}
function practice(set) {
  const gen = !D.exercises[set];
  const items = gen ? makeGenerated(set) : D.exercises[set];
  if (!items || !items.length) return practiceList();
  setTitle(gen ? 'Luyện tập' : lessonLabel(set) + ' – Bài tập', true); setTab('practice');
  let i = 0, score = 0;
  const next = () => {
    if (i >= items.length) {
      if (!gen) { const d = store.get('done', {}); d[set] = `${score}/${items.length}`; store.set('done', d); }
      view.innerHTML = `<div class="card" style="text-align:center"><h2>Hoàn thành!</h2><div class="big">${score}/${items.length}</div><p class="muted">câu đúng</p>
        <div class="row" style="justify-content:center"><button id="again">Làm lại</button><a class="btn ghost" href="#/practice">Bài tập khác</a></div></div>`;
      $('#again').onclick = () => practice(set); return;
    }
    const it = items[i];
    const head = `<div class="muted">Câu ${i + 1}/${items.length} · đúng ${score}${it.answerSource && it.answerSource.includes('cần duyệt') ? ' · <span class="tag">đáp án cần duyệt</span>' : ''}</div><div class="progress"><i style="width:${i / items.length * 100}%"></i></div>`;
    if (it.type === 'mcq') {
      view.innerHTML = `<div class="card">${head}<h3 class="${it.pali ? 'pali' : ''}" style="font-size:1.2rem">${it.say ? sp(it.say) : ''}${esc(it.q)}</h3><div class="opts">${it.options.map((o, k) => `<button class="opt" data-k="${k}">${'abcd'[k]}. ${esc(o)}</button>`).join('')}</div><div id="fb"></div></div>`;
      view.querySelectorAll('.opt').forEach(b => b.onclick = () => {
        const k = +b.dataset.k; view.querySelectorAll('.opt').forEach(x => x.disabled = true);
        view.querySelectorAll('.opt')[it.answer].classList.add('ok');
        if (k === it.answer) score++; else b.classList.add('bad');
        $('#fb').innerHTML = `<p class="${k === it.answer ? 'ok' : 'bad'}">${k === it.answer ? '✓ Chính xác' : '✗ Chưa đúng'}</p><button id="n">Tiếp →</button>`;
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
          $('#y').onclick = () => { score++; i++; next(); }; $('#no').onclick = () => { i++; next(); };
          return;
        }
        if (res !== 'bad') score++;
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
  const sources = [['texts', 'Bài kệ & câu tụng'], ['sentences', 'Câu ví dụ'], ...[...new Set(D.vocab.map(w => String(w.lesson)))].map(l => ['vocab-' + l, 'Từ vựng ' + lessonLabel(l)])];
  src = src || store.get('speakSrc', 'texts');
  const items = src === 'texts' ? D.texts.flatMap(t => t.lines.map(l => ({ pali: l.pali, vi: l.vi, from: t.title }))) :
    src === 'sentences' ? D.sentences.map(x => ({ pali: x.pali, vi: x.vi, from: lessonLabel(String(x.lesson)) })) :
    D.vocab.filter(w => 'vocab-' + w.lesson === src).map(w => ({ pali: w.pali, vi: w.vi, from: lessonLabel(String(w.lesson)) }));
  let i = 0;
  const best = store.get('best', {});
  const done = items.filter(x => best[x.pali] >= 80).length;
  view.innerHTML = `<div class="card"><div class="row"><select id="src">${sources.map(([k, n]) => `<option value="${k}" ${k === src ? 'selected' : ''}>${esc(n)}</option>`).join('')}</select></div>
    <div class="muted" style="margin-top:6px">Đạt từ 80% trở lên: ${done}/${items.length}</div><div class="progress"><i style="width:${items.length ? done / items.length * 100 : 0}%"></i></div></div>
    <div class="card" id="item"></div>
    <div class="row" style="justify-content:space-between"><button class="ghost" id="prev">← Trước</button><button id="next">Tiếp →</button></div>
    <div class="note">Cách dùng: bấm “🎤 Bắt đầu đọc”, đọc to, bấm “Đọc xong”. App ghi âm cho bạn nghe lại, rồi máy nghe bản ghi và so với cách đọc chuẩn “đọc như tiếng Việt” trong Bài 3 để chấm điểm. Lần đầu chấm, app tải bộ chấm điểm khoảng 80 MB (nên dùng Wi-Fi); sau đó chấm được cả khi không có mạng. Điểm chỉ để tự luyện.</div>`;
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
  const draw = () => {
    const P = Speech.prefs(), cur = Speech.current(), vs = Speech.list();
    view.innerHTML = `<div class="card"><h2>Giọng đọc Pāli</h2>
      <p class="muted">App dùng giọng đọc có sẵn trên máy, nên nghe được cả khi không có mạng. Pāli không có giọng đọc riêng. Mặc định app dùng <b>giọng tiếng Việt</b>, đọc theo cách “đọc như tiếng Việt” trong Bài 3 (vd. Buddhassa → “bút đát xa”). Anh/chị cũng có thể chọn giọng Indonesia (đọc chữ La-tinh) hoặc Hindi (rõ âm bật hơi, uốn lưỡi).</p>
      <p>Đang dùng: <b>${cur ? esc(cur.name + ' (' + cur.lang + ')') : 'giọng mặc định của máy'}</b></p>
      ${vs.length ? `<label>Chọn giọng <select id="v"><option value="">Tự chọn</option>${vs.map(v => `<option value="${esc(v.voiceURI)}" ${P.voice === v.voiceURI ? 'selected' : ''}>${esc(v.name)} – ${esc(v.lang)}</option>`).join('')}</select></label>` :
        '<div class="note">Chưa thấy giọng tiếng Việt trên máy. Android: Cài đặt → Hệ thống → Ngôn ngữ → Chuyển văn bản thành giọng nói → chọn “Dịch vụ chuyển văn bản thành giọng nói của Google” và tải giọng Tiếng Việt. iPhone: Cài đặt → Trợ năng → Nội dung được đọc → Giọng nói → Tiếng Việt.</div>'}
      <p><label>Tốc độ: <input type="range" id="r" min="0.5" max="1.2" step="0.05" value="${P.rate || 0.8}"> <span id="rv">${P.rate || 0.8}</span></label></p>
      <div class="row"><button data-say="Namo tassa bhagavato arahato sammāsambuddhassa">🔊 Nghe thử</button><button class="ghost" data-say="Manopubbaṅgamā dhammā, manoseṭṭhā manomayā">🔊 Kệ Pháp Cú</button></div></div>
      <div class="note">Không nghe thấy tiếng? Tăng âm lượng; trên iPhone gạt tắt chế độ im lặng (nút bên hông máy). Nên mở app bằng Chrome (Android) hoặc Safari (iPhone), không mở trong ứng dụng khác. Giọng máy chỉ để tham khảo. Cách đọc chuẩn xin nghe Ni Sư giảng trong video Bài 3 (Mẫu tự Pāli và cách phát âm).</div>`;
    const save = (k, v) => { const P = Speech.prefs(); P[k] = v; localStorage.setItem('pali.speech', JSON.stringify(P)); };
    if ($('#v')) $('#v').onchange = e => { save('voice', e.target.value); draw(); };
    $('#r').oninput = e => { $('#rv').textContent = e.target.value; save('rate', +e.target.value); };
  };
  draw(); if ('speechSynthesis' in window) speechSynthesis.addEventListener('voiceschanged', () => location.hash === '#/settings' && setTimeout(draw), { once: true });
}

/* ---------- Định tuyến ---------- */
function route() {
  const h = location.hash.replace(/^#\/?/, '').split('/');
  window.scrollTo(0, 0);
  switch (h[0]) {
    case '': return home();
    case 'lesson': return lesson(h[1]);
    case 'alphabet': return alphabet();
    case 'vocab': return vocab(h[1]);
    case 'grammar': return h[1] === 'decl' ? declTable(h[2]) : h[1] === 'conj' ? conjTable(h[2]) : grammar();
    case 'analyze': return analyze();
    case 'settings': return settings();
    case 'speak': return speakPractice(h[1]);
    case 'read': return h[1] ? readText(h[1]) : readList();
    case 'practice': return h[1] ? practice(decodeURIComponent(h[1])) : practiceList();
    default: return home();
  }
}
const updOnline = () => $('#offline').hidden = navigator.onLine;
addEventListener('online', updOnline); addEventListener('offline', updOnline);
fetch('data/hk1.json').then(r => r.json()).then(d => { D = d; buildForms(); addEventListener('hashchange', route); route(); updOnline(); })
  .catch(e => view.innerHTML = `<div class="card bad">Không tải được dữ liệu: ${esc(e.message)}</div>`);
if ('serviceWorker' in navigator && location.protocol !== 'file:') navigator.serviceWorker.register('sw.js').catch(() => {});
