/* Phát âm Pāli bằng giọng đọc có sẵn trên máy (Web Speech API, chạy được khi không có mạng
   nếu máy đã có giọng đọc).
   - Giọng tiếng Việt (mặc định): viết lại theo cách đọc "như tiếng Việt" trong tài liệu Bài 3.
   - Giọng Indonesia: đọc chữ La-tinh (c = ch, ñ = nh, ṅ = ng).
   - Giọng Hindi (tùy chọn): chuyển sang chữ Devanagari, rõ âm bật hơi và uốn lưỡi,
     nhưng đôi khi nuốt âm 'a' cuối từ (Buddha nghe như 'Buddh'). */
'use strict';
const Speech = (() => {
  const V = { a: ['अ', ''], ā: ['आ', 'ा'], i: ['इ', 'ि'], ī: ['ई', 'ी'], u: ['उ', 'ु'], ū: ['ऊ', 'ू'], e: ['ए', 'े'], o: ['ओ', 'ो'] };
  const C = { kh: 'ख', gh: 'घ', ch: 'छ', jh: 'झ', ṭh: 'ठ', ḍh: 'ढ', th: 'थ', dh: 'ध', ph: 'फ', bh: 'भ',
    k: 'क', g: 'ग', ṅ: 'ङ', c: 'च', j: 'ज', ñ: 'ञ', ṭ: 'ट', ḍ: 'ड', ṇ: 'ण', t: 'त', d: 'द', n: 'न',
    p: 'प', b: 'ब', m: 'म', y: 'य', r: 'र', l: 'ल', v: 'व', s: 'स', h: 'ह', ḷ: 'ळ' };
  const VIR = '्', NIG = 'ं';
  function toDeva(text) {
    const s = text.normalize('NFC').toLowerCase().replace(/ṁ/g, 'ṃ').replace(/ŋ/g, 'ṃ');
    let out = '', i = 0, pend = false; // pend: vừa viết phụ âm, chưa có nguyên âm
    const close = () => { if (pend) { out += VIR; pend = false; } };
    while (i < s.length) {
      const two = s.slice(i, i + 2), one = s[i];
      let cons = C[two] ? two : C[one] ? one : null;
      if (cons) { close(); out += C[cons]; pend = true; i += cons.length; continue; }
      if (V[one]) { out += pend ? V[one][1] : V[one][0]; pend = false; i++; continue; }
      if (one === 'ṃ') { if (pend) { pend = false; } out += NIG; i++; continue; }
      close();
      out += /[\s]/.test(one) ? ' ' : /[.,;:!?–—]/.test(one) ? (/[.!?]/.test(one) ? '। ' : ', ') : '';
      i++;
    }
    close();
    return out.replace(/\s+/g, ' ').trim();
  }
  // Viết lại cho giọng Indonesia/Ý đọc gần đúng
  function plain(t) {
    return t.normalize('NFC').toLowerCase().replace(/ṁ/g, 'ṃ')
      .replace(/uṃ/g, 'um').replace(/ṃ/g, 'ng').replace(/ñ/g, 'ny').replace(/ṅ/g, 'ng')
      .normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[“”"–—]/g, ' ');
  }
  // Viết lại theo cách đọc "như tiếng Việt" trong tài liệu (Bài 3), cho giọng tiếng Việt đọc.
  // Ví dụ: Buddhassa -> "bút đát xa", Dhammaṃ -> "đam mang", Bhikkhu -> "bích khu".
  const VV = { a: 'a', ā: 'a', i: 'i', ī: 'i', u: 'u', ū: 'u', e: 'ê', o: 'ô' };
  const ONS = { k: 'k', kh: 'kh', g: 'g', gh: 'gh', ṅ: 'ng', c: 'ch', ch: 'ch', j: 'gi', jh: 'gi', ñ: 'nh', ṭ: 't', ṭh: 'th', ḍ: 'đ', ḍh: 'đ', ṇ: 'n',
    t: 't', th: 'th', d: 'đ', dh: 'đ', n: 'n', p: 'p', ph: 'ph', b: 'b', bh: 'b', m: 'm', y: 'd', r: 'r', l: 'l', v: 'v', s: 'x', h: 'h', ḷ: 'l' };
  const COD = { k: 'c', kh: 'c', g: 'c', gh: 'c', ṅ: 'ng', c: 't', ch: 't', j: 't', jh: 't', ñ: 'n', ṭ: 't', ṭh: 't', ḍ: 't', ḍh: 't', ṇ: 'n',
    t: 't', th: 't', d: 't', dh: 't', n: 'n', p: 'p', ph: 'p', b: 'p', bh: 'p', m: 'm', y: '', r: '', l: 'n', v: 'u', s: 't', h: '', ḷ: 'n' };
  const ACUTE = { a: 'á', ê: 'ế', ô: 'ố', i: 'í', u: 'ú' };
  function vietWord(w) {
    const t = []; let i = 0;
    while (i < w.length) {
      const two = w.slice(i, i + 2);
      if (ONS[two] && two.length === 2 && two[1] === 'h') { t.push({ c: two }); i += 2; }
      else if (ONS[w[i]]) { t.push({ c: w[i] }); i++; }
      else if (VV[w[i]]) { t.push({ v: w[i] }); i++; }
      else if (w[i] === 'ṃ') { t.push({ n: 1 }); i++; }
      else i++;
    }
    const syl = []; let onset = [], cur = null;
    for (let k = 0; k < t.length; k++) {
      const x = t[k];
      if (x.v) { cur = { on: onset, v: x.v, cod: null }; syl.push(cur); onset = []; }
      else if (x.n) { if (cur) cur.cod = cur.v === 'u' ? 'm' : 'ng'; }
      else { // phụ âm: nếu sau nó còn phụ âm nữa thì nó đóng âm tiết trước
        const nextIsCons = t[k + 1] && t[k + 1].c;
        if (cur && !cur.cod && nextIsCons && onset.length === 0) cur.cod = COD[x.c];
        else onset.push(x.c);
      }
    }
    if (onset.length && cur && !cur.cod) cur.cod = COD[onset[0]];
    return syl.map(sy => {
      let o = sy.on.length ? ONS[sy.on[sy.on.length - 1]] : '';
      const v = VV[sy.v];
      if (/^[iê]/.test(v)) o = { k: 'k', g: 'gh', ng: 'ngh' }[o] ?? o; else if (o === 'k') o = 'c';
      if (o === 'gi' && v === 'i') o = 'g';
      let vv = v, c = sy.cod || '';
      if (/^[ctp]$/.test(c) || c === 'ch') vv = v.replace(/[aêôiu]/, m => ACUTE[m]);
      if (c === 'c' && /[iíếê]/.test(vv)) c = 'ch';
      const pre = sy.on.slice(0, -1).map(x => ONS[x] + 'ơ').join(' ');
      return (pre ? pre + ' ' : '') + o + vv + c;
    }).join(' ');
  }
  const toViet = text => text.normalize('NFC').toLowerCase().replace(/ṁ/g, 'ṃ').split(/([^a-zāīūṃṅñṭḍṇḷ]+)/)
    .map(p => /[a-zāīūṅñṭḍṇḷ]/.test(p) ? vietWord(p) : (/[.!?]/.test(p) ? '. ' : /[,;:]/.test(p) ? ', ' : ' ')).join('').replace(/\s+/g, ' ').trim();

  let voices = [];
  const load = () => { voices = 'speechSynthesis' in window ? speechSynthesis.getVoices() : []; };
  if ('speechSynthesis' in window) { load(); speechSynthesis.addEventListener('voiceschanged', load); }
  const prefs = () => { try { return JSON.parse(localStorage.getItem('pali.speech')) || {}; } catch { return {}; } };
  const by = pre => voices.filter(v => v.lang.toLowerCase().replace('_', '-').startsWith(pre));
  const best = l => l.find(v => /google|natural|online|neural|premium|enhanced/i.test(v.name)) || l[0];
  // Kiểu đọc: vi = đọc như tiếng Việt; hi = Pāli chuẩn bằng giọng Hindi; id = giọng Indonesia đọc chữ La-tinh
  const LANG = { vi: 'vi-VN', hi: 'hi-IN', id: 'id-ID' };
  const voiceKey = v => v.voiceURI || v.name;
  function pickVoice() {
    if (!voices.length) load();
    const p = prefs();
    if (p.voice) { const v = voices.find(x => voiceKey(x) === p.voice || x.name === p.voice); if (v) return v; }
    if (p.mode && LANG[p.mode]) return best(by(p.mode)) || null;
    return best(by('vi')) || best(by('id')) || best(by('hi')) || best(by('it')) || null;
  }
  const modeOf = v => { const m = prefs().mode; if (!v) return m === 'id' ? 'latin' : m || 'vi'; return /^vi/i.test(v.lang) ? 'vi' : /^hi/i.test(v.lang) ? 'hi' : 'latin'; };
  function textFor(text, mode) { return mode === 'vi' ? toViet(text) : mode === 'hi' ? toDeva(text) : plain(text); }
  let keepAlive;
  function say(text, opts = {}) {
    if (!('speechSynthesis' in window)) { opts.onerror && opts.onerror('unsupported'); return false; }
    const ss = window.speechSynthesis;
    const v = pickVoice(), mode = modeOf(v);
    const u = new SpeechSynthesisUtterance(textFor(text, mode));
    // iPhone đôi khi chưa nạp danh sách giọng: vẫn đặt ngôn ngữ để máy tự chọn giọng của ngôn ngữ đó
    if (v) { u.voice = v; u.lang = v.lang; } else u.lang = LANG[prefs().mode] || 'vi-VN';
    u.rate = opts.rate || prefs().rate || 0.85;
    u.onend = () => { clearInterval(keepAlive); opts.onend && opts.onend(); };
    u.onerror = e => { clearInterval(keepAlive); if (e.error !== 'interrupted' && e.error !== 'canceled') opts.onerror && opts.onerror(e.error); };
    const go = () => { ss.resume(); ss.speak(u); clearInterval(keepAlive);
      keepAlive = setInterval(() => { if (!ss.speaking) clearInterval(keepAlive); else if (ss.paused) ss.resume(); }, 5000); };
    // Chrome Android hay "nuốt" câu nói nếu gọi cancel() rồi speak() liền nhau
    if (ss.speaking || ss.pending) { ss.cancel(); setTimeout(go, 120); } else go();
    return true;
  }
  const available = () => 'speechSynthesis' in window;
  const list = mode => { if (!voices.length) load(); return voices.filter(v => mode ? v.lang.toLowerCase().replace('_', '-').startsWith(mode) : /^(vi|id|hi|it|es)/i.test(v.lang)); };
  // iPhone/Safari nạp giọng chậm và không luôn báo "voiceschanged": thử lại vài lần
  const ready = () => new Promise(ok => { let n = 0; const t = () => { load(); if (voices.length || n++ > 20) ok(voices); else setTimeout(t, 150); }; t(); });
  const current = () => pickVoice();
  const hasHindi = () => voices.some(v => v.lang.toLowerCase().startsWith('hi'));
  const stop = () => 'speechSynthesis' in window && speechSynthesis.cancel();
  const setPref = (k, v) => { const p = prefs(); if (v === '' || v == null) delete p[k]; else p[k] = v; localStorage.setItem('pali.speech', JSON.stringify(p)); };
  return { toDeva, toViet, plain, say, available, list, ready, current, hasHindi, stop, prefs, setPref, voiceKey, LANG };
})();
// Bất kỳ phần tử nào có data-say="..." đều đọc được khi chạm
document.addEventListener('click', e => {
  const el = e.target.closest('[data-say]'); if (!el) return;
  if (el.tagName === 'BUTTON') e.stopPropagation();
  Speech.say(el.dataset.say, { onerror: err => {
    const n = document.createElement('div'); n.className = 'toast';
    n.innerHTML = err === 'unsupported' ? 'Trình duyệt này không đọc thành tiếng được. Hãy mở app bằng Chrome (Android) hoặc Safari (iPhone).' :
      'Không phát được âm thanh (' + err + '). Kiểm tra âm lượng, tắt chế độ im lặng, hoặc chọn giọng khác ở mục Giọng đọc.';
    document.body.append(n); setTimeout(() => n.remove(), 6000);
  } });
}, true);
