/* Học hiệu quả: ôn tập mỗi ngày (lặp lại ngắt quãng), sổ câu sai, thi thử, phân tích câu, tiến độ, in bảng.
   Dùng chung các hàm/biến của app.js (D, G, SEM, store, practice, decline, conjugate…). */
'use strict';
const Study = (() => {
  const GAPS = [0, 1, 2, 4, 7, 15, 30]; // số ngày chờ theo mức nhớ (hộp Leitner)
  const DAILY = 15;
  const today = () => Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5);
  const dayStr = n => new Date(n * 864e5).toISOString().slice(0, 10);
  const qKey = it => (it.key || norm(it.q)) + '|' + String(it.answer);

  /* ---------- chuỗi ngày học ---------- */
  function markDay() { const d = store.get('days', []), t = dayStr(today()); if (!d.includes(t)) { d.push(t); store.set('days', d.slice(-400)); } }
  function streak() {
    const d = new Set(store.get('days', [])); let n = today(); if (!d.has(dayStr(n))) n--;
    let s = 0; while (d.has(dayStr(n))) { s++; n--; } return s;
  }

  /* ---------- thẻ ôn tập ---------- */
  const persons = ['ngôi 1', 'ngôi 2', 'ngôi 3'];
  function vocabQ(w, sem, noId) { // noId: chỉ ghi sổ câu sai, không đổi lịch ôn
    const pool = G.vocab.filter(x => x.vi !== w.vi);
    let others = shuffle(pool.filter(x => x.pos === w.pos)).slice(0, 3);
    if (others.length < 3) others = others.concat(shuffle(pool.filter(x => !others.includes(x))).slice(0, 3 - others.length));
    const opts = shuffle([w.vi, ...others.map(x => x.vi)]);
    return { ...(noId ? {} : { id: `v:${sem}:${w.pali}` }), sem, type: 'mcq', q: `“${w.pali}” nghĩa là gì?`, options: opts, answer: opts.indexOf(w.vi), pali: true, say: w.pali, w: w.pali };
  }
  function declQ(w, sem, ri, n) {
    const rows = decline(w); ri = ri ?? Math.floor(Math.random() * rows.length); n = n || (Math.random() < .5 ? 'sg' : 'pl');
    const r = rows[ri];
    return { id: `d:${sem}:${w.pali}:${ri}:${n}`, sem, type: 'fill', q: `${w.pali} (${w.vi}) → ${caseAb(ri, n)} (${r.case}, ${n === 'pl' ? 'số nhiều' : 'số ít'})${r.mean ? ` (“${r.mean.split(',')[0]}”)` : ''}`, hint: '', answer: (n === 'pl' ? r.plF : r.sgF).join(' / ') };
  }
  function conjQ(w, sem, t, pi) {
    const subj = G.conjugation.pronouns; t = t || pick(tensesFor(sem)); pi = pi ?? Math.floor(Math.random() * subj.length);
    const s = subj[pi], f = conjugate(w, t);
    return { id: `c:${sem}:${w.pali}:${t}:${pi}`, sem, type: 'fill', q: `${s[0]} … (${w.pali} – ${w.vi}) · n${s[2] + 1} | ${s[3] === 'pl' ? 'sn' : 'si'} | ${TCODE[t]} (${TENSES[t]})`, hint: s[1], answer: f[s[3]][s[2]] };
  }
  function fromId(id) {
    const [k, sem, pali, a, b] = id.split(':');
    const d = ALL[sem]; if (!d) return null;
    const w = d.vocab.find(x => x.pali === pali) || G.vocab.find(x => x.pali === pali); if (!w) return null;
    try {
      if (k === 'v') return vocabQ(w, sem);
      if (k === 'd' && declKey(w)) return declQ(w, sem, +a, b);
      if (k === 'c' && verbBase(w) && G.conjugation[a]) return conjQ(w, sem, a, +b);
    } catch (e) { /* thẻ cũ không còn hợp lệ */ }
    return null;
  }
  const rvAll = () => store.get('rv', {});
  const dueIds = sem => { const rv = rvAll(), t = today(); return Object.keys(rv).filter(id => rv[id].sem === sem && rv[id].due <= t).sort((a, b) => rv[a].due - rv[b].due); };
  function newCards(sem, n) {
    const d = ALL[sem], rv = rvAll(), out = [];
    const words = shuffle(d.vocab.filter(w => w.pos !== 'kinh' && !rv[`v:${sem}:${w.pali}`]));
    const nouns = d.vocab.filter(w => declKey(w) && G.declensions[declKey(w)]);
    const verbs = d.vocab.filter(w => w.pos === 'động từ' && verbBase(w));
    for (let i = 0; out.length < n && i < n * 3; i++) {
      const r = Math.random();
      if (r < .55 && words.length) out.push(vocabQ(words.pop(), sem));
      else if (r < .8 && nouns.length) out.push(declQ(pick(nouns), sem));
      else if (verbs.length && tensesFor(sem).length) out.push(conjQ(pick(verbs), sem));
      else if (words.length) out.push(vocabQ(words.pop(), sem));
    }
    return out.filter(it => !rv[it.id]);
  }
  function answered(it, ok) {
    if (it.id) {
      const rv = rvAll(), c = rv[it.id] || { box: 0, sem: it.sem };
      c.box = ok ? Math.min(c.box + 1, GAPS.length - 1) : 1;
      c.due = today() + (ok ? GAPS[c.box] : 1); c.seen = (c.seen || 0) + 1; c.sem = it.sem;
      rv[it.id] = c; store.set('rv', rv);
    }
    const wr = store.get('wrong', {}), k = qKey(it);
    if (!ok) { const { id, ...item } = it; wr[k] = { item, sem: it.sem || SEM, n: ((wr[k] && wr[k].n) || 0) + 1, t: Date.now() }; store.set('wrong', wr); }
    else if (wr[k] && location.hash.startsWith('#/mistakes')) { delete wr[k]; store.set('wrong', wr); }
  }
  function homeCard() {
    const due = dueIds(SEM).length, s = streak(), done = (store.get('reviewDay', {})[SEM] === dayStr(today()));
    return `<a class="card daily" href="#/review"><div class="row"><span style="font-size:2rem">${done ? '✅' : '📅'}</span><div style="flex:1"><b>Ôn tập hôm nay</b>
      <div class="muted">${done ? 'Đã ôn xong hôm nay. Ôn thêm nếu muốn.' : due ? `${due} câu đến hạn ôn + câu mới (${DAILY} câu, ~5 phút)` : `${DAILY} câu mới (~5 phút)`}</div></div>
      <div class="streak" title="Số ngày học liên tiếp">🔥 ${s}<small>ngày</small></div></div></a>`;
  }
  function review() {
    const ids = dueIds(SEM).slice(0, DAILY);
    let items = ids.map(fromId).filter(Boolean);
    items = items.concat(newCards(SEM, DAILY - items.length));
    practice('review', { items: shuffle(items), title: 'Ôn tập hôm nay – ' + semName(SEM), again: () => review(),
      onDone: (sc, n) => { { const r = store.get('reviewDay', {}); store.set('reviewDay', { ...(typeof r === 'object' ? r : {}), [SEM]: dayStr(today()) }); } const due = dueIds(SEM).length;
        return `<p>🔥 Chuỗi học: <b>${streak()} ngày</b> liên tiếp</p><p class="muted">Câu đúng sẽ hẹn ôn lại sau vài ngày, câu sai sẽ gặp lại ngày mai. ${due ? `Còn ${due} câu đến hạn.` : ''}</p>`; } });
  }

  /* ---------- sổ câu sai ---------- */
  function mistakes() {
    setTitle('Sổ câu sai', true); setTab('practice');
    const wr = store.get('wrong', {});
    const list = Object.entries(wr).filter(([, v]) => v.sem === SEM).sort((a, b) => b[1].n - a[1].n || b[1].t - a[1].t);
    if (!list.length) { view.innerHTML = `<div class="card"><h2>📕 Sổ câu sai – ${esc(semName(SEM))}</h2><p>Chưa có câu sai nào. Câu nào làm sai trong bài tập, ôn tập hay thi thử sẽ được lưu ở đây để luyện lại.</p><a class="btn" href="#/review">📅 Ôn tập hôm nay</a></div>`; return; }
    view.innerHTML = `<div class="card"><h2>📕 Sổ câu sai – ${esc(semName(SEM))}</h2><p class="muted">${list.length} câu. Làm đúng lại một lần là câu đó được gạch khỏi sổ.</p>
      <div class="row"><button id="go">Luyện lại ${Math.min(list.length, 20)} câu</button><button class="ghost" id="clr">Xóa sổ</button></div></div>
      <div class="card"><table>${list.slice(0, 60).map(([, v]) => `<tr><td>${esc(v.item.q)}<div class="muted">Đáp án: <b class="pali">${esc(v.item.type === 'mcq' ? v.item.options[v.item.answer] : v.item.answer)}</b></div></td><td class="muted" style="white-space:nowrap">sai ${v.n} lần</td></tr>`).join('')}</table></div>`;
    $('#go').onclick = () => practice('mistakes', { items: list.slice(0, 20).map(([, v]) => ({ ...v.item, sem: v.sem })), title: 'Luyện lại câu sai', again: () => mistakes(),
      onDone: () => { const n = Object.values(store.get('wrong', {})).filter(v => v.sem === SEM).length; return `<p class="muted">Còn ${n} câu trong sổ.</p>`; } });
    $('#clr').onclick = () => { if (!confirmInline('#clr')) return; const w = store.get('wrong', {}); for (const [k, v] of Object.entries(w)) if (v.sem === SEM) delete w[k]; store.set('wrong', w); mistakes(); };
  }
  // xác nhận bằng cách bấm 2 lần (không dùng hộp thoại của trình duyệt)
  function confirmInline(sel) { const b = $(sel); if (b.dataset.sure) return true; b.dataset.sure = 1; b.textContent = 'Bấm lần nữa để xóa'; return false; }

  /* ---------- thi thử ---------- */
  const EXAM_N = 30, EXAM_MIN = 30;
  function exam(go) {
    setTitle('Thi thử – ' + semName(SEM), true); setTab('practice');
    const best = store.get('exam', {})[SEM];
    if (go !== 'start') {
      view.innerHTML = `<div class="card"><h2>📝 Thi thử cuối kỳ – ${esc(semName(SEM))}</h2>
        <p>${EXAM_N} câu ngẫu nhiên trong toàn học kỳ: từ vựng, biến cách, chia động từ và câu hỏi trong các bài tập. Thời gian ${EXAM_MIN} phút, hết giờ app tự nộp bài.</p>
        ${best ? `<p>Điểm cao nhất: <b>${best.best}/10</b> · lần gần nhất: ${best.last}/10 (${esc(best.date)})</p>` : ''}
        <a class="btn" href="#/exam/start">Bắt đầu thi</a></div>`;
      return;
    }
    const d = D, sem = SEM, items = [];
    const words = shuffle(d.vocab.filter(w => w.pos !== 'kinh')).slice(0, 8).map(w => vocabQ(w, sem));
    const nouns = d.vocab.filter(w => declKey(w) && G.declensions[declKey(w)]);
    const verbs = d.vocab.filter(w => w.pos === 'động từ' && verbBase(w));
    const ex = shuffle(Object.values(d.exercises).flat().filter(e => e.type !== 'translate'));
    items.push(...words);
    for (let i = 0; i < 6 && nouns.length; i++) items.push(declQ(pick(nouns), sem));
    for (let i = 0; i < 6 && verbs.length && tensesFor(sem).length; i++) items.push(conjQ(pick(verbs), sem));
    items.push(...ex.slice(0, EXAM_N - items.length).map(e => ({ ...e, sem })));
    const qs = shuffle(items).slice(0, EXAM_N).map(({ id, ...x }) => x); // thi thử không đổi lịch ôn
    practice('exam', { items: qs, title: 'Thi thử – ' + semName(sem), limit: EXAM_MIN * 60, again: () => { location.hash = '#/exam'; },
      onDone: (sc, n) => {
        const pt = Math.round(sc / n * 100) / 10, all = store.get('exam', {}), o = all[sem] || { best: 0 };
        all[sem] = { best: Math.max(o.best, pt), last: pt, date: new Date().toLocaleDateString('vi-VN') }; store.set('exam', all);
        return `<p>Điểm: <b style="font-size:1.6rem">${pt}/10</b> ${pt >= 8 ? '· Giỏi 🎉' : pt >= 6.5 ? '· Khá' : pt >= 5 ? '· Đạt' : '· Cần ôn thêm'}</p><p class="muted">Câu sai đã được lưu vào <a href="#/mistakes">Sổ câu sai</a>.</p>`;
      } });
  }

  /* ---------- phân tích câu ---------- */
  const NOUN_RE = /^(.+ cách), (số ít|số nhiều)$/, VERB_RE = /^(hiện tại|tương lai|quá khứ|mệnh lệnh|khả năng|điều kiện), ngôi \d (số ít|số nhiều)$/;
  function parseSources() {
    const s = D.sentences.map(x => ({ ...x, from: lessonLabel(String(x.lesson)) }));
    return SEM === 'hk1' ? s.concat(G.texts.flatMap(t => t.lines.map(l => ({ ...l, from: t.title })))) : s;
  }
  function parse(n) {
    setTitle('Phân tích câu', true); setTab('read');
    const src = parseSources().filter(x => x.pali.split(/\s+/).some(t => analysable(t).length));
    if (!src.length) { view.innerHTML = '<div class="card">Học kỳ này chưa có câu để phân tích.</div>'; return; }
    let i = n !== undefined && n !== '' ? (+n % src.length) : Math.floor(Math.random() * src.length);
    const cases = G.declensions.nam_a.rows.map(r => r.case);
    const NOUN_OPTS = cases.flatMap(c => [`${c}, số ít`, `${c}, số nhiều`]);
    const verbOpts = () => tensesFor(SEM).flatMap(t => [1, 2, 3].flatMap(p => [`${TENSES[t]}, ngôi ${p} số ít`, `${TENSES[t]}, ngôi ${p} số nhiều`]));
    const it = src[i];
    const toks = it.pali.split(/\s+/);
    view.innerHTML = `<div class="card"><div class="muted">Câu ${i + 1}/${src.length} · ${esc(it.from)}</div>
      <p class="pali" style="font-size:1.35rem;margin:.4em 0">${sp(it.pali)} ${esc(it.pali)}${pa(it.pali)}</p><p class="vi" id="vi" style="filter:blur(5px)">${esc(it.vi)}</p>
      <p class="muted">Với mỗi từ bên dưới, chọn cách – số (danh từ, vd. c1 | si) hoặc ngôi – số – thì (động từ, vd. n3 | sn | ht), rồi bấm Kiểm tra. Chạm vào nghĩa tiếng Việt để xem.</p></div>
      <div class="card" id="ws">${toks.map((t, k) => { const h = analysable(t); if (!h.length) return '';
        const isV = h.some(x => VERB_RE.test(x.info)), isN = h.some(x => NOUN_RE.test(x.info));
        const opts = [...(isN ? NOUN_OPTS : []), ...(isV ? verbOpts() : [])];
        return `<div class="prs" data-k="${k}"><div><b class="pali word" data-say="${esc(clean(t))}">${esc(clean(t))}</b> <span class="muted">${isN ? 'danh từ' : 'động từ'}</span></div>
          <select><option value="">– chọn –</option>${opts.map(o => `<option value="${esc(o)}">${esc(ab(o))} – ${esc(o)}</option>`).join('')}</select><div class="fb"></div></div>`; }).join('')}</div>
      <div class="row" style="justify-content:space-between"><button class="ghost" id="prev">← Câu trước</button><button id="chk">Kiểm tra</button><button class="ghost" id="nx">Câu khác →</button></div>`;
    $('#vi').onclick = e => e.target.style.filter = '';
    $('#prev').onclick = () => { location.hash = '#/parse/' + ((i - 1 + src.length) % src.length); };
    $('#nx').onclick = () => { location.hash = '#/parse/' + ((i + 1) % src.length); };
    $('#chk').onclick = () => {
      let ok = 0, tot = 0;
      view.querySelectorAll('.prs').forEach(p => {
        const t = toks[+p.dataset.k], h = analysable(t), v = $('select', p).value; tot++;
        const good = h.some(x => x.info === v); if (good) ok++;
        const right = [...new Set(h.map(x => x.info))];
        $('.fb', p).innerHTML = `<span class="${good ? 'ok' : 'bad'}">${good ? '✓' : '✗'}</span> <b class="pali">${esc(h[0].w.pali)}</b> – ${esc(h[0].w.vi)}<br>${right.map(x => `${abH(x)}<span class="muted">${esc(x)}</span>`).join('<br>')}`;
      });
      $('#vi').style.filter = ''; markDay();
      $('#chk').outerHTML = `<b class="${ok === tot ? 'ok' : ''}" style="align-self:center">${ok}/${tot} đúng</b>`;
    };
  }
  const clean = t => t.replace(/[.,!?;:“”"'‘’()–-]/g, '');
  function analysable(t) { const h = FORMS.get(norm(clean(t))) || []; return h.filter(x => NOUN_RE.test(x.info) || VERB_RE.test(x.info)); }

  /* ---------- tiến độ ---------- */
  function progress() {
    setTitle('Tiến độ học', true); setTab('home');
    const srs = store.get('srs', {}), rv = rvAll(), done = store.get('done', {}), best = store.get('best', {}), ex = store.get('exam', {});
    const knows = (w, sem) => (srs[w.pali] || 0) >= 2 || ((rv[`v:${sem}:${w.pali}`] || {}).box || 0) >= 3;
    const bar = (a, b) => `<div class="progress"><i style="width:${b ? Math.round(a / b * 100) : 0}%"></i></div>`;
    const semBlock = x => {
      const d = ALL[x.id], words = d.vocab.filter(w => w.pos !== 'kinh'), k = words.filter(w => knows(w, x.id)).length;
      const exL = Object.keys(d.exercises), exDone = exL.filter(l => done[x.id === 'hk1' ? l : x.id + ':' + l]).length;
      const g = Object.entries(rv).filter(([id, c]) => c.sem === x.id && id[0] !== 'v'), gOk = g.filter(([, c]) => c.box >= 3).length;
      return `<div class="card"><h3>${esc(x.name)} ${x.id === SEM ? '<span class="tag">đang học</span>' : ''}</h3>
        <div class="kv"><span>Từ vựng đã thuộc</span><b>${k}/${words.length} (${words.length ? Math.round(k / words.length * 100) : 0}%)</b></div>${bar(k, words.length)}
        <div class="kv"><span>Bài tập đã làm</span><b>${exDone}/${exL.length}</b></div>${bar(exDone, exL.length)}
        <div class="kv"><span>Câu ngữ pháp đã vững</span><b>${gOk}/${g.length}</b></div>
        <div class="kv"><span>Thi thử</span><b>${ex[x.id] ? `cao nhất ${ex[x.id].best}/10` : 'chưa thi'}</b></div>
        <details><summary>Theo từng bài</summary><table>${d.lessons.map(l => { const ws = words.filter(w => String(w.lesson) === String(l.id)), kk = ws.filter(w => knows(w, x.id)).length, dn = done[x.id === 'hk1' ? String(l.id) : x.id + ':' + l.id];
          return `<tr><td>${esc(lessonLabel(String(l.id)))}<div class="muted">${esc(l.title)}</div></td><td style="min-width:7em">${ws.length ? `${kk}/${ws.length} từ${bar(kk, ws.length)}` : ''}${dn ? `<div class="ok">bài tập ${esc(dn)}</div>` : ''}</td></tr>`; }).join('')}</table></details></div>`;
    };
    const days = store.get('days', []), spoken = Object.values(best);
    view.innerHTML = `<div class="card"><div class="row" style="justify-content:space-around;text-align:center">
        <div><div class="big">🔥 ${streak()}</div><div class="muted">ngày liên tiếp</div></div>
        <div><div class="big">${days.length}</div><div class="muted">ngày đã học</div></div>
        <div><div class="big">${spoken.length ? Math.round(spoken.reduce((a, b) => a + b, 0) / spoken.length) : 0}%</div><div class="muted">điểm đọc TB</div></div></div>
        ${calendar(days)}</div>
      ${SEMS.map(semBlock).join('')}
      <p class="muted">Tiến độ lưu trên máy này (trong trình duyệt). Đổi máy hoặc xóa dữ liệu duyệt web sẽ mất tiến độ.</p>`;
  }
  function calendar(days) {
    const set = new Set(days), t = today();
    return `<div class="cal" aria-label="28 ngày gần nhất">${Array.from({ length: 28 }, (_, k) => { const s = dayStr(t - 27 + k); return `<i class="${set.has(s) ? 'on' : ''}" title="${s}"></i>`; }).join('')}</div><div class="muted" style="text-align:center;font-size:.8rem">28 ngày gần nhất</div>`;
  }

  /* ---------- in bảng ---------- */
  function print() {
    setTitle('In bảng – ' + semName(SEM), true); setTab('grammar');
    const P = store.get('printOpt', { vocab: true, decl: true, conj: true });
    const d = D, decls = Object.entries(G.declensions).filter(([, x]) => x.semester === SEM);
    const tenses = Object.keys(TENSES).filter(t => G.conjugation[t] && G.conjugation[t].semester === SEM);
    const byL = [...new Set(d.vocab.map(w => String(w.lesson)))];
    const P3 = G.conjugation.persons;
    view.innerHTML = `<div class="card noprint"><h2>🖨 In bảng ra giấy / PDF</h2>
      <p class="muted">Chọn phần cần in rồi bấm nút In. Trên điện thoại, chọn máy in “Lưu dạng PDF” để lưu file.</p>
      <div class="row">${[['vocab', 'Từ vựng'], ['decl', 'Bảng biến cách'], ['conj', 'Chia động từ']].map(([k, n]) => `<label><input type="checkbox" data-o="${k}" ${P[k] ? 'checked' : ''}> ${n}</label>`).join('')}</div>
      <div class="row" style="margin-top:8px"><button id="pr">🖨 In / Lưu PDF</button></div></div>
      <div class="printable"><h1 class="ponly">Cổ ngữ Pāli – ${esc(semName(SEM))}</h1>
      ${P.vocab ? `<section><h2>Từ vựng</h2>${byL.map(l => `<h3>${esc(lessonLabel(l))}: ${esc(lessonTitle(l))}</h3><table class="ptable">${d.vocab.filter(w => String(w.lesson) === l).map(w => `<tr><td class="pali"><b>${esc(w.pali)}</b><div class="pa">[${esc(Speech.toViet(w.pali))}]</div></td><td>${esc(w.vi)}</td><td class="muted">${esc(w.pos)} ${wordTag(w)}</td></tr>`).join('')}</table>`).join('')}</section>` : ''}
      ${P.decl ? `<section><h2>Bảng biến cách</h2>${decls.map(([k, x]) => { const m = d.vocab.find(w => w.pali === x.model) || { pali: x.model, vi: x.modelVi, pos: 'danh từ', decl: k };
        return `<div class="keep"><h3>${esc(x.title)} – mẫu: ${esc(x.model)} (${esc(x.modelVi)})</h3><table class="ptable"><tr><th>Cách</th><th>Vĩ ngữ si</th><th>Vĩ ngữ sn</th><th>${esc(x.model)} – si</th><th>${esc(x.model)} – sn</th></tr>
        ${decline(m).map((r, i) => `<tr><td>c${i + 1}. ${esc(r.case)}${r.mean ? `<div class="muted">${esc(r.mean)}</div>` : ''}</td><td class="pali">-${r.sg.map(esc).join(', -')}</td><td class="pali">-${r.pl.map(esc).join(', -')}</td><td class="pali">${r.sgF.map(esc).join(', ')}</td><td class="pali">${r.plF.map(esc).join(', ')}</td></tr>`).join('')}</table>${x.note ? `<p class="muted">${esc(x.note)}</p>` : ''}</div>`; }).join('') || '<p class="muted">Học kỳ này không có bảng biến cách mới.</p>'}</section>` : ''}
      ${P.conj ? `<section><h2>Chia động từ</h2>${tenses.map(t => { const c = G.conjugation[t];
        return `<div class="keep"><h3>${esc(c.title)} (${TCODE[t]})</h3><table class="ptable"><tr><th>Ngôi</th><th>si</th><th>sn</th></tr>${P3.map((p, i) => `<tr><td>n${i + 1} (${esc(p.vi)})</td><td class="pali">-${esc(c.endings.sg[i])}</td><td class="pali">-${esc(c.endings.pl[i])}</td></tr>`).join('')}</table>
        ${c.examples.map(e => `<p class="pali"><b>${esc(e.base)}</b> (${esc(e.vi)}): ${esc(e.forms.sg.join(', '))} | ${esc(e.forms.pl.join(', '))}</p>`).join('')}</div>`; }).join('') || '<p class="muted">Học kỳ này không có thì động từ mới.</p>'}</section>` : ''}
      <p class="muted">Ký hiệu: c1–c8 = cách 1–8; n1–n3 = ngôi; si = số ít; sn = số nhiều; ht/tl/qk/ml/kn/dk = hiện tại/tương lai/quá khứ/mệnh lệnh/khả năng/điều kiện.</p><p class="muted ponly">Theo tài liệu của NS. Hiếu Liên · victornguyen85.github.io/hoc-pali</p></div>`;
    view.querySelectorAll('[data-o]').forEach(c => c.onchange = () => { P[c.dataset.o] = c.checked; store.set('printOpt', P); print(); });
    $('#pr').onclick = () => window.print();
  }

  return { answered, vocabQ, markDay, streak, homeCard, review, mistakes, exam, parse, progress, print };
})();
