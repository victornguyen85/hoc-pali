/* Hình minh họa từ vựng (data/pics.json) và bài tập hình: ghép nối từ – hình, trắc nghiệm hình.
   Dùng chung các hàm/biến của app.js (D, SEM, store, practice…). */
'use strict';
const Pics = (() => {
  const ROW = 6, ROUNDS = 4; // số cặp mỗi vòng, số vòng tối đa mỗi lượt
  const COLORS = ['#1976d2', '#c2185b', '#388e3c', '#e07b00', '#7b1fa2', '#00838f'];
  let P = null, loading = null;

  // Tải nền để trang đầu mở nhanh; chỗ chờ hình (data-pw) được điền khi tải xong
  function load() {
    return loading ||= getJSON('data/pics.json').then(d => {
      P = d;
      document.querySelectorAll('[data-pw]').forEach(s => { s.outerHTML = tag(s.dataset.pw, s.dataset.pc); });
    }).catch(e => { loading = null; throw e; });
  }
  const img = (id, cls, alt = '') => P && P.img[id] ? `<img class="pic ${cls}" src="${P.img[id]}" alt="${esc(alt)}">` : '';
  function tag(pali, cls = '') {
    if (!P) return `<span data-pw="${esc(pali)}" data-pc="${esc(cls)}"></span>`;
    return P.w[pali] ? img(P.w[pali][0], cls) : '';
  }
  const group = w => P.w[w.pali][1];
  /* Từ dùng để đố hình: hình đủ rõ nghĩa, mỗi từ một lần */
  function words(l = 'all') {
    if (!P) return [];
    const seen = new Set();
    return D.vocab.filter(w => (l === 'all' || String(w.lesson) === String(l)) && P.w[w.pali] && P.w[w.pali][2] && !seen.has(w.pali) && seen.add(w.pali));
  }
  /* Lấy tối đa n từ khác nhóm nghĩa (không để “vānara” và “kapi” chung một câu) */
  function distinct(list, n, used = []) {
    const g = new Set(used.map(group)), out = [];
    for (const w of list) { if (out.length === n) break; if (!g.has(group(w))) { g.add(group(w)); out.push(w); } }
    return out;
  }
  const enough = l => distinct(words(l), 4).length === 4;

  /* ---------- Trắc nghiệm hình ---------- */
  function questions(l, n = 12) {
    const all = words();
    return shuffle(words(l)).slice(0, n).map((w, i) => {
      const opts = shuffle([w, ...distinct(shuffle(all), 3, [w])]), answer = opts.indexOf(w), base = { type: 'mcq', answer, w: w.pali };
      return i % 2 ? { ...base, key: 'chọn hình:' + w.pali, q: `Chọn hình đúng với “${w.pali}”`, pali: true, say: w.pali, options: opts.map(x => x.vi), optPics: opts.map(x => P.w[x.pali][0]) }
        : { ...base, key: 'hình:' + w.pali, q: 'Hình này là từ Pāli nào?', pic: P.w[w.pali][0], options: opts.map(x => x.pali), paliOpts: true };
    });
  }

  /* ---------- Ghép nối từ với hình ---------- */
  function rounds(l) {
    let rest = shuffle(words(l)); const out = [];
    while (rest.length && out.length < ROUNDS) {
      const r = distinct(rest, ROW); rest = rest.filter(w => !r.includes(w));
      if (r.length < 4 && out.length) break; // vòng cuối quá ít từ thì bỏ
      out.push(r);
    }
    return out;
  }
  function needPics(run) {
    if (P) return run();
    const h = location.hash;
    view.innerHTML = '<div class="card muted">Đang tải hình…</div>';
    load().then(() => location.hash === h && run()).catch(() => { if (location.hash === h) view.innerHTML = '<div class="card">Chưa tải được hình. Kiểm tra mạng rồi mở lại trang này.</div>'; });
  }
  function match(l = 'all') {
    setTitle('Ghép từ với hình', true); setTab('practice');
    needPics(() => {
      const rs = rounds(l);
      if (!rs.length) { view.innerHTML = '<div class="card">Bài này chưa có đủ từ có hình để ghép. <a href="#/match">Ghép từ của cả học kỳ</a></div>'; return; }
      const total = rs.reduce((s, r) => s + r.length, 0), missed = new Map();
      let n = 0, solved = 0;
      const play = () => {
        const left = rs[n], right = shuffle(left), miss = new Set();
        let sel = null, ok = 0; // sel: { side, k }
        view.innerHTML = `<div class="card"><div class="muted">Vòng ${n + 1}/${rs.length} · ${esc(l === 'all' ? semName(SEM) : lessonLabel(l))}</div><div class="progress"><i style="width:${solved / total * 100}%"></i></div>
          <p style="margin:8px 0">Chạm một từ, rồi chạm hình đúng nghĩa.</p>
          <div class="match"><svg aria-hidden="true"></svg>
            <div class="mcol">${left.map((w, k) => `<button type="button" class="mi" data-side="w" data-k="${k}"><b class="pali">${esc(w.pali)}</b>${pa(w.pali)}<span class="mvi"></span></button>`).join('')}</div>
            <div class="mcol">${right.map((w, k) => `<button type="button" class="mi" data-side="p" data-k="${k}" aria-label="Hình: ${esc(w.vi)}">${tag(w.pali, 'mpic')}</button>`).join('')}</div></div>
          <div id="fb" aria-live="polite"></div></div>`;
        const btn = (side, k) => view.querySelector(`.mi[data-side="${side}"][data-k="${k}"]`);
        const links = [];
        const draw = () => {
          const box = $('.match'); if (!box) return removeEventListener('resize', draw);
          const b = box.getBoundingClientRect();
          $('svg', box).innerHTML = links.map(([a, c, col]) => { const x = btn('w', a).getBoundingClientRect(), y = btn('p', c).getBoundingClientRect();
            return `<line x1="${x.right - b.left}" y1="${x.top + x.height / 2 - b.top}" x2="${y.left - b.left}" y2="${y.top + y.height / 2 - b.top}" stroke="${col}" stroke-width="4" stroke-linecap="round"/>`; }).join('');
        };
        addEventListener('resize', draw);
        const clear = () => { view.querySelectorAll('.mi.sel').forEach(x => x.classList.remove('sel')); sel = null; };
        view.querySelectorAll('.mi').forEach(b => b.onclick = () => {
          const side = b.dataset.side, k = +b.dataset.k;
          if (side === 'w') Speech.say(left[k].pali);
          if (!sel || sel.side === side) { const same = sel && sel.k === k; clear(); if (!same) { sel = { side, k }; b.classList.add('sel'); } return; }
          const a = side === 'w' ? k : sel.k, c = side === 'p' ? k : sel.k, w = left[a], bw = btn('w', a), bp = btn('p', c);
          clear();
          if (right[c] === w) {
            const col = COLORS[ok % COLORS.length]; ok++; solved++;
            [bw, bp].forEach(x => { x.disabled = true; x.classList.add('done'); x.style.borderColor = col; });
            $('.mvi', bw).textContent = w.vi; links.push([a, c, col]); draw();
            $('.progress i').style.width = solved / total * 100 + '%';
            if (ok === left.length) finish(miss);
          } else {
            if (!miss.has(w)) { miss.add(w); missed.set(w.pali, w); Study.answered(Study.vocabQ(w, SEM, true), false); }
            [bw, bp].forEach(x => { x.classList.remove('shake'); void x.offsetWidth; x.classList.add('shake'); setTimeout(() => x.classList.remove('shake'), 600); });
          }
        });
        const finish = miss => {
          const last = n === rs.length - 1;
          $('#fb').innerHTML = `<p class="ok">✓ ${miss.size ? `Xong vòng này, ${left.length - miss.size}/${left.length} từ đúng ngay lần đầu` : 'Đúng hết ngay lần đầu!'}</p><button id="n">${last ? 'Xem kết quả' : 'Vòng tiếp →'}</button>`;
          $('#n').onclick = () => { removeEventListener('resize', draw); n++; last ? end() : play(); };
          $('#n').scrollIntoView({ block: 'center', behavior: 'smooth' });
        };
      };
      const end = () => {
        Study.markDay();
        view.innerHTML = `<div class="card" style="text-align:center"><h2>Hoàn thành!</h2><div class="big">${total - missed.size}/${total}</div><p class="muted">từ ghép đúng ngay lần đầu</p>
          <div class="row" style="justify-content:center"><button id="again">Ghép lượt mới</button><a class="btn ghost" href="#/practice/pic-${esc(l)}">Trắc nghiệm hình</a><a class="btn ghost" href="#/practice">Bài tập khác</a></div></div>
          ${missed.size ? `<div class="card"><h3>Từ cần xem lại (${missed.size})</h3><table>${[...missed.values()].map(row).join('')}</table><p class="muted">Các từ này đã được lưu vào <a href="#/mistakes">Sổ câu sai</a>.</p></div>` : ''}`;
        $('#again').onclick = () => match(l);
        window.scrollTo(0, 0);
      };
      play();
    });
  }
  const row = w => `<tr><td style="width:52px">${tag(w.pali, 'thumb')}</td><td class="pali">${sp(w.pali)}<b>${esc(w.pali)}</b>${pa(w.pali)}</td><td>${esc(w.vi)}</td></tr>`;
  return { load, img, tag, questions, match, needPics, enough, get ready() { return !!P; } };
})();
