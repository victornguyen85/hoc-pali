/* Câu ví dụ cho từng từ vựng: câu Pāli, nghĩa, từng chữ, cách dùng từ trong câu.
   Nội dung ở data/examples.json, sinh từ tools/make_examples.js. Dùng chung hàm của app.js, lecture.js. */
'use strict';
const Examples = (() => {
  let X = null, loading = null;
  const load = () => loading ||= getJSON('data/examples.json').then(d => X = d).catch(e => { loading = null; throw e; });
  const SRC = {
    bai: a => `📖 Câu có trong tài liệu · ${a}`,
    bt: a => `📖 Câu bài tập · ${a}. Bản dịch do app soạn, cần duyệt.`,
    fill: a => `📖 Câu điền từ · ${a}. Bản dịch do app soạn, cần duyệt.`,
    vp: a => `📖 Bài tập dịch Việt → Pāli · ${a}. Câu Pāli do app soạn, cần duyệt.`,
    dx: () => '✏️ Câu đề xuất do app soạn, cần duyệt.'
  };
  const PERSON = { ht: 'hiện tại', tl: 'tương lai', qk: 'quá khứ', ml: 'mệnh lệnh cách', kn: 'khả năng cách', dk: 'điều kiện cách' };
  function tagName(t) { // "c2 | si" -> "Đối cách, số ít"
    const [a, n, v] = t.split(' | '), num = n === 'sn' ? 'số nhiều' : 'số ít';
    return a[0] === 'c' ? `${CASES[a[1] - 1]}, ${num}` : `ngôi ${a[1]} ${num}, ${PERSON[v]}`;
  }
  // Câu với từ đang học in đậm; chạm vào từng từ để nghe
  const sentence = x => x.s.split(/(\s+)/).map(t => {
    const w = t.replace(/[.,!?;:–]/g, '');
    return w ? `<span class="word${w === x.f ? ' exw' : ''}" data-say="${esc(w)}">${esc(t)}</span>` : t;
  }).join('');
  const line = x => `<div class="pali exs">${sp(x.s)}${sentence(x)}${pa(x.s)}</div><div class="exvi">${esc(x.vi)}</div>`;
  const detail = (w, x) => `<div class="exg">${x.g.map(([p, v]) => `<span${p === x.f ? ' class="on"' : ''}><b class="pali">${esc(p)}</b> ${esc(v)}</span>`).join('')}</div>
    <div class="exy">${x.t ? `<div><b class="pali">${esc(x.f)}</b> <span class="ab">${esc(x.t)}</span> <span class="muted">${esc(tagName(x.t))}${norm(x.f) !== norm(w.pali) ? `, từ gốc <span class="pali">${esc(w.pali)}</span>` : ''}</span></div>` : ''}<p>${Lecture.mk(x.y)}</p></div>
    <div class="exsrc">${esc(SRC[x.k](x.at || ''))}</div>`;
  /* Câu ngắn ngay dưới từ trên thẻ; part: 'pali' | 'vi' | 'both' */
  function brief(w, part) {
    const x = X && X[w.pali]; if (!x) return '';
    return `<div class="exb">${part !== 'vi' ? `<div class="pali">${sp(x.s)}${sentence(x).replace(/ data-say="[^"]*"/g, '')}</div>` : ''}${part !== 'pali' ? `<div class="exbv">${esc(x.vi)}</div>` : ''}</div>`;
  }
  /* Khung dưới thẻ từ vựng */
  function panel(w) { const x = X && X[w.pali]; return x ? `<h3>Câu ví dụ</h3>${line(x)}${detail(w, x)}` : ''; }
  /* Dòng dưới mỗi từ trong bảng từ vựng của bài */
  function row(w) { const x = X && X[w.pali]; return x ? `${line(x)}<details><summary>Cách dùng từ này</summary>${detail(w, x)}</details>` : ''; }
  return { load, ready: () => !!X, brief, panel, row };
})();
