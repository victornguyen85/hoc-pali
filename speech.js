/* Phát âm Pāli bằng giọng đọc có sẵn trên máy (Web Speech API, chạy được khi không có mạng
   nếu máy đã có giọng đọc).
   - Giọng Indonesia (mặc định): đọc chữ La-tinh gần với cách đọc trong tài liệu
     (c = ch, ñ = nh, ṅ = ng, đọc đủ từng âm tiết).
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
  let voices = [];
  const load = () => { voices = 'speechSynthesis' in window ? speechSynthesis.getVoices() : []; };
  if ('speechSynthesis' in window) { load(); speechSynthesis.addEventListener('voiceschanged', load); }
  const prefs = () => { try { return JSON.parse(localStorage.getItem('pali.speech')) || {}; } catch { return {}; } };
  function pickVoice() {
    const p = prefs();
    if (p.voice) { const v = voices.find(x => x.voiceURI === p.voice); if (v) return v; }
    const by = pre => voices.filter(v => v.lang.toLowerCase().replace('_', '-').startsWith(pre));
    const best = l => l.find(v => /google|natural|online|neural/i.test(v.name)) || l[0];
    return best(by('id')) || best(by('hi')) || best(by('it')) || best(by('es')) || null;
  }
  function say(text, opts = {}) {
    if (!('speechSynthesis' in window)) return false;
    speechSynthesis.cancel();
    const v = pickVoice(); const hindi = v && v.lang.toLowerCase().startsWith('hi');
    const u = new SpeechSynthesisUtterance(hindi ? toDeva(text) : plain(text));
    if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'id-ID';
    u.rate = opts.rate || prefs().rate || 0.8;
    if (opts.onend) u.onend = opts.onend;
    speechSynthesis.speak(u);
    return true;
  }
  const available = () => 'speechSynthesis' in window;
  const list = () => voices.filter(v => /^(id|hi|it|es)/i.test(v.lang));
  const current = () => pickVoice();
  const hasHindi = () => voices.some(v => v.lang.toLowerCase().startsWith('hi'));
  const stop = () => 'speechSynthesis' in window && speechSynthesis.cancel();
  return { toDeva, plain, say, available, list, current, hasHindi, stop, prefs };
})();
// Bất kỳ phần tử nào có data-say="..." đều đọc được khi chạm
document.addEventListener('click', e => {
  const el = e.target.closest('[data-say]'); if (!el) return;
  if (el.tagName === 'BUTTON') e.stopPropagation();
  Speech.say(el.dataset.say);
}, true);
