/* Lời giảng ngữ pháp: đọc trên màn hình, nghe đọc bằng giọng tiếng Việt, xem ví dụ và trả lời câu hỏi thử.
   Nội dung ở data/guides.json, sinh từ tools/make_guides.py */
'use strict';
const Lecture = (() => {
  let L = null;
  const load = () => L ? Promise.resolve(L) : getJSON('data/guides.json').then(d => L = d);
  const all = () => L ? L.guides : [];
  const read = () => store.get('guides', {});
  const markRead = id => { const r = read(); if (!r[id]) { r[id] = 1; store.set('guides', r); } };

  /* ---------- Câu chữ: *Pāli*, **đậm**, [c1 | si] ---------- */
  const AB = /\[((?:[cn]\d|si|sn)(?: \| (?:si|sn|ht|tl|qk|ml|kn|dk))*)\]/g;
  // công thức "a → b" hoặc "a + b = c": chỉ đọc kết quả
  const spoken = s => s.split(/[→=]/).pop().replace(/√/g, '').trim();
  const mk = s => esc(s)
    .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
    .replace(/\*([^*]+)\*/g, (m, t) => /^[-√]|-$/.test(t) || t.length < 3 ? `<span class="pali end">${t}</span>` : `<span class="pali word" data-say="${t}">${t}</span>`)
    .replace(AB, '<span class="ab">$1</span>');

  /* ---------- Chuyển thành lời đọc cho giọng tiếng Việt ---------- */
  const AW = { si: 'số ít', sn: 'số nhiều', ht: 'hiện tại', tl: 'tương lai', qk: 'quá khứ', ml: 'mệnh lệnh', kn: 'khả năng', dk: 'điều kiện' };
  const LONE = { ā: 'a dài', ī: 'i dài', ū: 'u dài', ṃ: 'mờ' };
  const lone = s => s.replace(/(?<![\p{L}])[āīūṃ](?![\p{L}])/gu, c => ' ' + LONE[c] + ' ');
  const viet = t => lone(t).split(/( a dài | i dài | u dài | mờ )/).map(x => / dài $| mờ /.test(x) ? x : /[a-zāīū]/i.test(x) ? Speech.toViet(x) || x : x).join('');
  const plainVi = s => lone(s.replace(/Pāli/g, 'Pa li').replace(AB, (m, t) => t.split(' | ').map(x => AW[x] || (x[0] === 'c' ? 'cách ' : 'ngôi ') + x[1]).join(' '))
    .replace(/\*\*/g, '').replace(/\*([^*]+)\*/g, (m, t) => t.split(/([→+=])/).map(x => /^[→+=]$/.test(x) ? x : viet(x)).join(' '))
    .replace(/→/g, ' thành ').replace(/\+/g, ' cộng ').replace(/=/g, ' là ').replace(/[√“”]/g, '').replace(/…/g, ' vân vân ')).replace(/([.?!])\s*\.+/g, '$1').replace(/\s+/g, ' ').trim();
  const exVi = e => viet(spoken(e[0])).replace(/[.\s]+$/, '') + '. Nghĩa là: ' + plainVi(e[1].replace(/…$/, '')).replace(/[.\s]+$/, '') + '.' + (e[2] ? ' ' + plainVi(e[2]) + '.' : '');

  /* ---------- Trình nghe giảng ---------- */
  const P = { run: 0, on: false, i: 0, items: [], mute: 0 };
  const ui = () => {
    const b = $('#lplay'); if (!b) return;
    b.textContent = P.on ? '⏸ Dừng' : P.i ? '▶ Máy đọc tiếp' : '▶ Máy đọc bài';
    $('#lagain').hidden = !P.i;
    document.querySelectorAll('.reading').forEach(x => x.classList.remove('reading'));
    if (P.on && P.items[P.i]) { const el = document.getElementById(P.items[P.i].el); if (el) { el.classList.add('reading');
      const r = el.getBoundingClientRect(); if (r.top < 70 || r.bottom > innerHeight - 90) el.scrollIntoView({ block: 'center', behavior: 'smooth' }); } }
  };
  function pause(cancel = true) { P.run++; P.on = false; if (cancel) Speech.stop(); ui(); }
  function play() {
    if (!Speech.available()) return toast('Trình duyệt này không đọc thành tiếng được. Hãy mở app bằng Chrome (Android) hoặc Safari (iPhone).');
    const run = ++P.run, ss = window.speechSynthesis, busy = ss.speaking || ss.pending;
    ss.cancel(); P.on = true; P.mute = 0; ui();
    // Chrome Android hay "nuốt" câu nói nếu gọi cancel() rồi speak() liền nhau
    if (busy) setTimeout(() => next(run), 150); else next(run);
  }
  function next(run) {
    if (run !== P.run) return;
    if (P.i >= P.items.length) { P.on = false; P.i = 0; return ui(); }
    const u = new SpeechSynthesisUtterance(P.items[P.i].text), chosen = Speech.current();
    const v = chosen && /^vi/i.test(chosen.lang) ? chosen : Speech.list('vi')[0];
    if (v) u.voice = v; u.lang = v ? v.lang : 'vi-VN'; u.rate = store.get('lrate', 1);
    const t0 = performance.now();
    u.onend = () => { if (run !== P.run) return;
      // có máy báo "đọc xong" ngay mà không phát tiếng: dừng và báo, thay vì lướt hết bài trong im lặng
      P.mute = performance.now() - t0 < 30 ? P.mute + 1 : 0;
      if (P.mute >= 3) { P.i = Math.max(0, P.i - 2); pause(false); return toast('Máy không phát ra tiếng. Hãy kiểm tra giọng đọc ở mục Giọng đọc, hoặc đóng rồi mở lại trình duyệt.'); }
      P.i++; next(run); };
    u.onerror = e => { if (run !== P.run) return; pause(false); if (e.error !== 'interrupted' && e.error !== 'canceled') toast('Không phát được lời giảng (' + e.error + '). Máy có thể chưa cài giọng đọc tiếng Việt.'); };
    P.cur = u; // giữ tham chiếu, nếu không Chrome có thể không gọi onend
    ui(); ss_speak(u);
  }
  const ss_speak = u => { speechSynthesis.resume(); speechSynthesis.speak(u); };
  function toast(t) { const n = document.createElement('div'); n.className = 'toast'; n.textContent = t; document.body.append(n); setTimeout(() => n.remove(), 6000); }
  // chạm nghe một từ trong lúc đang giảng: tạm dừng lời giảng tại đó
  document.addEventListener('click', e => { if (P.on && e.target.closest('[data-say]')) pause(false); }, true);
  addEventListener('hashchange', () => { if (P.on) pause(); });
  document.addEventListener('visibilitychange', () => { if (document.hidden && P.on) pause(); });
  // câu dài được cắt nhỏ vì một số giọng tự ngắt sau khoảng 15 giây
  const cut = t => (t.match(/[^.!?]+[.!?]*/g) || [t]).map(x => x.trim()).filter(x => /[\p{L}\d]/u.test(x));

  /* ---------- Trang ---------- */
  const row = g => `<a class="lrow" href="#/learn/${g.id}"><span class="lck">${read()[g.id] ? '✓' : '○'}</span><span><b>${esc(g.title)}</b><small class="muted">${esc(g.short).replace(/\*/g, '')}</small></span></a>`;
  function list() {
    setTitle('Lời giảng ngữ pháp', true); setTab('grammar');
    const n = all().filter(g => read()[g.id]).length;
    view.innerHTML = `<div class="card"><h2>🎓 Lời giảng ngữ pháp</h2><p>Mỗi bài đọc vài phút: ý chính, ví dụ, mẹo nhớ, rồi vài câu hỏi thử. Các bài xếp theo thứ tự học.</p><div class="muted">Đã học ${n}/${all().length} bài</div></div>
      ${SEMS.map(x => [x, all().filter(g => g.sem === x.id)]).filter(x => x[1].length).map(([x, gs]) => `<div class="card"><h3>${esc(x.name)}</h3>${gs.map(row).join('')}</div>`).join('')}
      <div class="muted">${esc(L ? L.source : '')}</div>`;
  }
  function page(id) {
    const i = all().findIndex(g => g.id === id), g = all()[i]; if (!g) return list();
    setTitle('Lời giảng', true); setTab('grammar');
    P.run++; P.on = false; P.i = 0; P.items = [];
    let k = 0;
    const say = text => { const el = 'ls' + k++; cut(text.replace(/([.?!])\.+/g, '$1')).forEach(t => P.items.push({ el, text: t })); return el; };
    const head = `<div class="card"><h2>${esc(g.title)}</h2><p class="lshort" id="${say(plainVi(g.title.replace(/\?$/, '')) + '. ' + plainVi(g.short))}">${mk(g.short)}</p>
      ${g.video.map((v, n) => `<button type="button" class="lteach" data-v="${n}">🎙 Nghe Ni Sư giảng${g.video.length > 1 ? ': ' + esc(v.title) + (v.khoa === 'Khóa XI' ? '' : ' (' + esc(v.khoa) + ')') : ''}</button>`).join('')}
      <div class="row"><button type="button" class="ghost" id="lplay">▶ Máy đọc bài</button><button type="button" class="ghost" id="lagain" hidden>⏮ Từ đầu</button>
      <label class="muted">Tốc độ <select id="lrate">${[0.8, 1, 1.2, 1.4].map(r => `<option value="${r}" ${r === store.get('lrate', 1) ? 'selected' : ''}>${String(r).replace('.', ',')}×</option>`).join('')}</select></label></div>
      ${Speech.available() ? '' : '<div class="note">Trình duyệt này không đọc thành tiếng được.</div>'}</div>`;
    const table = t => `<div class="scroll"><table class="ltab"><tr>${t.head.map(h => `<th>${esc(h)}</th>`).join('')}</tr>${t.rows.map(r => `<tr id="${say(r.map(plainVi).join(', ') + '.')}">${r.map(c => `<td>${mk(c)}</td>`).join('')}</tr>`).join('')}</table></div>`;
    const steps = g.steps.map((s, n) => `<section class="card lstep"><h3 id="${say(plainVi(s.h) + '.')}"><span class="num">${n + 1}</span><span>${mk(s.h)}</span></h3>
      ${s.p.map(p => `<p id="${say(plainVi(p))}">${mk(p)}</p>`).join('')}
      ${s.table ? table(s.table) : ''}
      ${(s.post || []).map(p => `<p id="${say(plainVi(p))}">${mk(p)}</p>`).join('')}
      ${(s.ex || []).map(e => `<div class="lex" id="${say(exVi(e))}"><div class="pali">${sp(spoken(e[0]))} <b>${esc(e[0])}</b>${pa(spoken(e[0]))}</div><div>${mk(e[1])}</div>${e[2] ? `<div class="muted">${mk(e[2])}</div>` : ''}</div>`).join('')}
      ${s.tip ? `<div class="ltip" id="${say('Mẹo nhớ. ' + plainVi(s.tip))}"><b>💡 Mẹo nhớ</b> ${mk(s.tip)}</div>` : ''}</section>`).join('');
    const quiz = `<div class="card"><h3>Thử xem đã hiểu chưa</h3>${g.quiz.map((q, n) => `<div class="lq" data-q="${n}"><p><b>${n + 1}.</b> ${mk(q.q)}</p><div class="opts">${q.options.map((o, m) => `<button type="button" class="opt" data-o="${m}">${mk(o).replace(/ data-say="[^"]*"/g, '')}</button>`).join('')}</div><div class="lwhy" role="status"></div></div>`).join('')}</div>`;
    const links = [...g.decl.map(d => [`#/grammar/decl/${d}`, '📐 Bảng: ' + G.declensions[d].title]), ...g.conj.map(c => [`#/grammar/conj/${c}`, '📐 Bảng: ' + G.conjugation[c].title]),
      ...g.decl.map(d => [`#/practice/decl-${d}`, '✍️ Luyện điền biến cách']), ...g.conj.map(c => [`#/practice/conj-${c}`, '✍️ Luyện chia động từ'])];
    const src = g.video.length ? `<div class="card"><h3>🎬 Xem cả buổi giảng trên YouTube</h3>${g.video.map(v => `<p><a href="https://www.youtube.com/watch?v=${v.id}${v.t ? '&t=' + v.t + 's' : ''}" target="_blank" rel="noopener">${esc(v.title)} ↗</a> <span class="tag">${esc(v.khoa)}</span></p>`).join('')}<div class="muted">Mở trên YouTube, cần mạng.</div></div>` : '';
    const nx = all()[i + 1];
    view.innerHTML = head + '<div id="lvid" hidden></div>' + steps + quiz + (links.length ? `<div class="card"><h3>Học tiếp</h3><div class="row">${links.map(([h, t]) => `<a class="btn ghost" href="${h}">${esc(t)}</a>`).join('')}</div></div>` : '') + src
      + (nx ? `<a class="card" href="#/learn/${nx.id}"><span class="muted">Bài giảng tiếp theo</span><br><b>${esc(nx.title)} ›</b></a>` : '') + `<div class="muted">${esc(L.source)}</div>`;
    // giọng thật của Ni Sư: phát video YouTube ngay trong bài, từ đúng phút giảng phần này
    const closeVid = () => { const d = $('#lvid'); d.hidden = true; d.innerHTML = ''; };
    view.querySelectorAll('.lteach').forEach(b => b.onclick = () => {
      if (!navigator.onLine) return toast('Nghe Ni Sư giảng cần có mạng. Khi không có mạng, bạn dùng nút Máy đọc bài.');
      if (P.on) pause();
      const v = g.video[b.dataset.v], d = $('#lvid');
      d.innerHTML = `<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/${v.id}?start=${v.t}&autoplay=1&playsinline=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="Ni Sư giảng: ${esc(v.title)}"></iframe></div><button type="button" class="ghost" id="lvx">✕ Đóng video</button>`;
      d.hidden = false; $('#lvx').onclick = closeVid; d.scrollIntoView({ block: 'nearest' });
    });
    $('#lplay').onclick = () => { if (P.on) return pause(); closeVid(); play(); };
    $('#lagain').onclick = () => { closeVid(); P.i = 0; play(); };
    $('#lrate').onchange = e => { store.set('lrate', +e.target.value); if (P.on) play(); };
    let left = g.quiz.length;
    view.querySelectorAll('.lq').forEach(el => { const q = g.quiz[el.dataset.q];
      el.querySelectorAll('.opt').forEach(b => b.onclick = () => {
        const ok = +b.dataset.o === q.answer;
        el.querySelectorAll('.opt').forEach(x => { x.disabled = true; if (+x.dataset.o === q.answer) x.classList.add('ok'); });
        if (!ok) b.classList.add('bad');
        el.querySelector('.lwhy').innerHTML = `<b class="${ok ? 'ok' : 'bad'}">${ok ? 'Đúng.' : 'Chưa đúng.'}</b> ${mk(q.why)}`;
        if (!--left) markRead(g.id);
      }); });
  }
  const card = g => `<a class="card" href="#/learn/${g.id}"><b>🎓 Lời giảng: ${esc(g.title)}</b><div class="muted">${esc(g.short).replace(/\*/g, '')}</div></a>`;
  const forLesson = (sem, id) => all().filter(g => g.lessons.includes(sem + ':' + id)).map(card).join('');
  const forTable = (kind, key) => all().filter(g => g[kind].includes(key)).map(card).join('');
  const homeCard = () => all().length ? `<a class="card" href="#/learn"><b>🎓 Lời giảng ngữ pháp dễ hiểu</b><div class="muted">${all().length} bài ngắn, có nghe giảng, ví dụ và câu hỏi thử · đã học ${all().filter(g => read()[g.id]).length}</div></a>` : '';
  return { load, list, page, forLesson, forTable, homeCard, all, plainVi, _p: P };
})();
