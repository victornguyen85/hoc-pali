/* Sinh data/examples.json (câu ví dụ cho từng từ vựng). Chạy: node tools/make_examples.js
   Nội dung soạn ở tools/examples_hk1.txt, _hk2.txt, _hk3.txt; mỗi dòng một từ, cách nhau bằng " ; ":
     từ ; dạng trong câu ; cách hoặc ngôi ; câu Pāli ; nghĩa ; cách dùng
   - cách hoặc ngôi: "c2 si", "n3 sn ht"…; thêm "~" ở đầu nếu app chưa có bảng để kiểm; "-" nếu từ không đổi hình.
   - nghĩa: "=" là lấy bản dịch có sẵn trong data/hkN.json.
   - cách dùng: *Pāli*, **đậm**, [c1 | si] như trong lời giảng.
   Script tự tìm câu trong tài liệu bài học để ghi nguồn, và báo lỗi khi: thiếu từ, câu không chứa từ,
   cách/ngôi không khớp bảng biến cách của app, hoặc có từ chưa có nghĩa (thêm vào GLOSS). */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const root = path.join(__dirname, '..'), rd = f => fs.readFileSync(path.join(root, f), 'utf8');

/* Dùng lại phần ngữ pháp của app.js (bảng biến cách, chia động từ) trong môi trường không có trình duyệt */
const stub = new Proxy(function () {}, { get: (t, k) => k === Symbol.toPrimitive ? () => '' : stub, apply: () => stub, set: () => true });
const box = { document: stub, localStorage: { getItem: () => null, setItem() {} }, location: { hash: '', protocol: 'file:' }, navigator: {}, window: stub, addEventListener() {},
  fetch: () => new Promise(() => {}), Speech: { toViet: x => x }, setTimeout, console };
vm.createContext(box);
const api = vm.runInContext(rd('app.js') + `;({ FORMS, norm, ab, load(list, all) { SEMS = list; Object.assign(ALL, all); mergeAll(); buildForms(); return G; } })`, box);
const sems = JSON.parse(rd('data/semesters.json')), all = Object.fromEntries(sems.map(s => [s.id, JSON.parse(rd(`data/${s.id}.json`))]));
const G = api.load(sems, all), { FORMS, norm } = api;

/* Nghĩa ngắn cho từ chưa có trong từ vựng, hoặc cần nói rõ hơn trong câu */
const GLOSS = Object.fromEntries(rd('tools/examples_gloss.txt').split('\n').filter(l => l.includes('=')).map(l => l.split('=').map(x => x.trim())));

/* Mọi câu có trong tài liệu: câu -> { vi, src, sure }. sure = bản dịch/đáp án có trong tài liệu */
const SRC = new Map();
const put = (pali, x) => { const k = norm(pali), o = SRC.get(k); if (!o || (!o.sure && (x.sure || (!o.vi && x.vi)))) SRC.set(k, x); };
for (const s of sems) {
  const d = all[s.id], name = s.id.toUpperCase();
  const claude = new Set(); // HK3: danh sách câu ví dụ lấy cả câu bài tập app tự dịch, những câu ấy không tính là có sẵn bản dịch
  for (const [l, list] of Object.entries(d.exercises || {})) for (const e of list) {
    const sure = !/cần duyệt/.test(e.answerSource || ''), at = `Bài ${l}, ${name}`;
    if (e.type === 'translate' && e.dir === 'pv') { if (!sure) claude.add(norm(e.q)); put(e.q, { vi: e.answer.replace(/^Chủ từ:.*Động từ: \S+\. /, ''), at, kind: 'bt', sure }); }
    if (e.type === 'translate' && e.dir === 'vp') e.answer.split(' / ').forEach(a => { if (!sure) claude.add(norm(a)); put(a, { vi: e.q.replace(/ \([^)]*:[^)]*\)$/, ''), at, kind: 'vp', sure }); });
    if (e.type === 'fill' && e.q.includes('___')) e.answer.split(' / ').forEach(a => put(e.q.replace('___', a), { at, kind: 'fill', sure: false }));
  }
  for (const x of d.sentences || []) if (s.id !== 'hk3' || !claude.has(norm(x.pali))) put(x.pali, { vi: x.vi, at: `Bài ${x.lesson}, ${name}`, kind: 'bai', sure: true });
  for (const t of d.texts || []) for (const x of t.lines) put(x.pali, { vi: x.vi, at: `${t.title}, Bài ${t.lesson}, ${name}`, kind: 'bai', sure: true });
}

const errs = [], out = {}, stat = {}, unknown = new Map();
const code = info => api.ab(info).replace(/ \| /g, ' ');
const words = s => s.split(/\s+/).map(w => w.replace(/[.,!?;:–]/g, '')).filter(Boolean);
for (const s of sems) for (const line of rd(`tools/examples_${s.id}.txt`).split('\n')) {
  if (!line.trim() || line[0] === '#') continue;
  const p = line.split(' ; '), [w, form, tag, pali, vi0, why] = p.map(x => x.trim()), bad = m => errs.push(`${w}: ${m}`);
  if (p.length !== 6) { bad(`có ${p.length} phần, cần 6`); continue; }
  if (out[w]) bad('trùng');
  const entry = G.vocab.find(v => v.pali === w); if (!entry) bad('không có trong từ vựng');
  const toks = words(pali); if (!toks.includes(form)) bad(`câu không có “${form}”`);
  const src = SRC.get(norm(pali));
  if (vi0 === '=' && !(src && src.vi)) { bad('không tìm thấy câu trong tài liệu: ' + pali); continue; }
  if (vi0 !== '=' && src && src.vi) bad('câu có sẵn trong tài liệu, dùng "=": ' + src.vi);
  if (/^[cn]\d/.test(tag)) {
    const all = FORMS.get(norm(form)) || [], own = all.filter(h => h.w.pali === w && api.ab(h.info)); // không có bảng riêng thì so với từ gốc (Bhagavato -> bhagavantu)
    const hits = (own.length ? own : all).map(h => code(h.info));
    if (!hits.includes(tag)) bad(`${form} là [${hits.join('; ')}], không phải ${tag}`);
  } else if (tag !== '-' && !/^~([cn]\d)( (si|sn))( (ht|tl|qk|ml|kn|dk))?$/.test(tag)) bad('ký hiệu sai: ' + tag);
  const gl = words(pali).map(t => {
    const k = norm(t), g = GLOSS[k] || (((FORMS.get(k) || [])[0] || { w: {} }).w.vi || '').replace(/ \(.*?\)/g, '').split(/[;,]/)[0].trim();
    if (!g) unknown.set(k, pali);
    return [t, g];
  });
  const kind = src ? (src.sure ? 'bai' : src.kind) : 'dx';
  stat[kind] = (stat[kind] || 0) + 1;
  out[w] = { s: pali.replace(/,$/, ''), vi: (vi0 === '=' ? src.vi : vi0).replace(/,$/, ''), f: form, ...(tag === '-' ? {} : { t: tag.replace('~', '').replace(/ /g, ' | ') }), g: gl, y: why, k: kind, ...(src ? { at: src.at } : {}) };
}
for (const v of G.vocab) if (!out[v.pali]) errs.push('thiếu câu ví dụ: ' + v.pali);
for (const [k, s] of unknown) errs.push(`chưa có nghĩa: ${k} (${s})`);
if (errs.length) { console.error(errs.join('\n')); console.error(errs.length + ' lỗi'); process.exit(1); }
fs.writeFileSync(path.join(root, 'data/examples.json'), JSON.stringify(out));
console.log(Object.keys(out).length, 'từ;', JSON.stringify(stat));
if (process.argv[2] === '-v') for (const [w, x] of Object.entries(out)) console.log(w, '::', x.g.map(g => g.join('=')).join(' · '), '::', x.vi, '::', x.k);
