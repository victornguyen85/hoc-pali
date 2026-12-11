/* Luyện đọc: ghi âm giọng người học, nhận dạng giọng nói và chấm điểm phát âm (0–100%).
   Cách chấm: ghi âm giọng người học, rồi mô hình nhận dạng giọng nói Whisper (chạy ngay trong
   trình duyệt, tải một lần ~80 MB, sau đó dùng được khi không có mạng) nghe bản ghi bằng tiếng Việt.
   App so từng âm tiết nghe được với cách "đọc như tiếng Việt" của câu Pāli (Speech.toViet).
   Đây là điểm ước lượng để tự luyện, không phải điểm thi. */
'use strict';
const Voice = (() => {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const canRecognize = !!SR;
  const canRecord = !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
  const base = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'd').toLowerCase();
  const sylls = s => base(s).replace(/[^a-z\s]/g, ' ').split(/\s+/).filter(Boolean);

  // Âm tiết mong đợi, kèm vị trí từ Pāli để tô màu
  function expected(text) {
    const words = text.split(/\s+/).filter(w => /[a-zA-Zāīūṃṅñṭḍṇḷ]/.test(w));
    const out = [];
    words.forEach((w, wi) => sylls(Speech.toViet(w)).forEach(s => out.push({ s, wi })));
    return { words, syl: out };
  }
  // Độ giống nhau giữa hai âm tiết (0..1), theo khoảng cách chỉnh sửa ký tự
  function lev(a, b) {
    const m = a.length, n = b.length, d = Array.from({ length: m + 1 }, (_, i) => [i, ...Array(n).fill(0)]);
    for (let j = 1; j <= n; j++) d[0][j] = j;
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++)
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return d[m][n];
  }
  // Âm gần nhau mà máy nhận dạng hay lẫn (x/s, d/gi/r, ch/tr, n/ng cuối…)
  const canon = s => s.replace(/^tr/, 'ch').replace(/^s/, 'x').replace(/^(gi|r)/, 'd').replace(/^gh/, 'g').replace(/^ngh/, 'ng').replace(/^k/, 'c').replace(/^q/, 'c').replace(/^ph/, 'f').replace(/y/g, 'i');
  const sim = (a, b) => { a = canon(a); b = canon(b); if (a === b) return 1; const L = Math.max(a.length, b.length); return Math.max(0, 1 - lev(a, b) / L); };
  // Căn chỉnh hai dãy âm tiết (giống so khớp DNA), trả về điểm và âm tiết nào đọc đúng
  function align(exp, got) {
    const m = exp.length, n = got.length, GAP = 0;
    const S = Array.from({ length: m + 1 }, () => Array(n + 1).fill(0)), B = Array.from({ length: m + 1 }, () => Array(n + 1).fill(0));
    for (let i = 1; i <= m; i++) { B[i][0] = 1; }
    for (let j = 1; j <= n; j++) { B[0][j] = 2; S[0][j] = -0.25 * j; }
    for (let j = 1; j <= n; j++) S[0][j] = -0.25 * j;
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) {
      const diag = S[i - 1][j - 1] + sim(exp[i - 1], got[j - 1]), up = S[i - 1][j] + GAP, left = S[i][j - 1] - 0.25;
      if (diag >= up && diag >= left) { S[i][j] = diag; B[i][j] = 0; } else if (up >= left) { S[i][j] = up; B[i][j] = 1; } else { S[i][j] = left; B[i][j] = 2; }
    }
    const per = Array(m).fill(0); let i = m, j = n;
    while (i > 0 || j > 0) {
      const b = B[i][j];
      if (i > 0 && j > 0 && b === 0) { per[i - 1] = sim(exp[i - 1], got[j - 1]); i--; j--; }
      else if (i > 0 && (b === 1 || j === 0)) i--; else j--;
    }
    const extra = Math.max(0, n - m);
    const total = per.reduce((a, b) => a + b, 0);
    return { per, score: Math.max(0, Math.min(100, Math.round(100 * (total - 0.25 * extra) / Math.max(1, m)))) };
  }
  function score(target, transcripts) {
    const ex = expected(target), e = ex.syl.map(x => x.s);
    let bestR = null;
    for (const t of transcripts) { const r = align(e, sylls(t)); r.heard = t; if (!bestR || r.score > bestR.score) bestR = r; }
    if (!bestR) bestR = { per: e.map(() => 0), score: 0, heard: '' };
    // điểm từng từ Pāli = trung bình các âm tiết của nó
    const wordScore = ex.words.map((_, wi) => { const ps = ex.syl.map((x, k) => x.wi === wi ? bestR.per[k] : null).filter(x => x !== null); return ps.length ? ps.reduce((a, b) => a + b, 0) / ps.length : 0; });
    return { score: bestR.score, heard: bestR.heard, words: ex.words, wordScore };
  }

  // Mô hình Whisper chạy trong trình duyệt (transformers.js)
  const TJS = 'https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1';
  const MODEL = 'onnx-community/whisper-base';
  let asrP = null;
  function loadASR(onProgress) {
    if (!asrP) asrP = (async () => {
      const T = await import(TJS);
      const files = {};
      return T.pipeline('automatic-speech-recognition', MODEL, { dtype: 'q8', device: 'wasm',
        progress_callback: e => { if (e.status === 'progress' && e.total) { files[e.file] = [e.loaded, e.total];
          const v = Object.values(files), l = v.reduce((a, x) => a + x[0], 0), t = v.reduce((a, x) => a + x[1], 0);
          onProgress && onProgress(Math.round(l / 1048576), Math.round(t / 1048576)); } } });
    })().catch(e => { asrP = null; throw e; });
    return asrP;
  }
  async function toPCM16k(blob) {
    const AC = window.AudioContext || window.webkitAudioContext, ac = new AC();
    const ab = await blob.arrayBuffer();
    const buf = await new Promise((ok, bad) => { const p = ac.decodeAudioData(ab, ok, bad); if (p && p.then) p.then(ok, bad); });
    ac.close && ac.close();
    const len = Math.ceil(buf.duration * 16000);
    const off = new (window.OfflineAudioContext || window.webkitOfflineAudioContext)(1, len, 16000);
    const src = off.createBufferSource(); src.buffer = buf; src.connect(off.destination); src.start();
    const out = await off.startRendering();
    return out.getChannelData(0);
  }
  // Chấm điểm từ bản ghi âm
  async function scoreAudio(target, blob, onState) {
    onState('Đang chuẩn bị bộ chấm điểm…');
    const asr = await loadASR((l, t) => onState(`Lần đầu dùng: đang tải bộ chấm điểm ${l}/${t} MB (chỉ tải một lần)…`));
    onState('Đang nghe bản ghi và chấm điểm…');
    const pcm = await toPCM16k(blob);
    let peak = 0; for (let i = 0; i < pcm.length; i++) peak = Math.max(peak, Math.abs(pcm[i]));
    if (pcm.length < 16000 * 0.3 || peak < 0.02) return { score: null, error: 'no-speech' };
    const r = await asr(pcm, { language: 'vietnamese', task: 'transcribe' });
    const heard = (r.text || '').replace(/[*\[\]()♪]/g, ' ').trim();
    if (!heard) return { score: null, error: 'no-speech' };
    return score(target, [heard]);
  }
  // Ghi âm riêng để người học nghe lại giọng mình
  async function record(cb) {
    let stream;
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); }
    catch (e) { cb.onDone({ error: e.name === 'NotAllowedError' ? 'not-allowed' : (e.name || e.message) }); return { stop() { } }; }
    const types = ['audio/webm', 'audio/mp4', 'audio/aac', 'audio/ogg'];
    const mt = window.MediaRecorder.isTypeSupported ? types.find(t => MediaRecorder.isTypeSupported(t)) : undefined;
    const rec = new MediaRecorder(stream, mt ? { mimeType: mt } : undefined), chunks = [];
    rec.ondataavailable = e => e.data && e.data.size && chunks.push(e.data);
    rec.onstop = () => { stream.getTracks().forEach(t => t.stop()); const blob = new Blob(chunks, { type: rec.mimeType || mt || 'audio/mp4' }); cb.onDone({ blob, audioUrl: URL.createObjectURL(blob) }); };
    rec.start();
    const t = setTimeout(() => rec.state !== 'inactive' && rec.stop(), 30000);
    return { stop: () => { clearTimeout(t); rec.state !== 'inactive' && rec.stop(); } };
  }
  return { canRecognize, canRecord, record, scoreAudio, loadASR, score, expected };
})();

/* Bảng luyện đọc dùng chung: tự đọc (ghi âm) → nghe lại → chấm điểm; nghe mẫu */
function micPanel(target, onScore) {
  const box = document.createElement('div'); box.className = 'mic';
  const esc2 = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  if (!Voice.canRecord) { box.innerHTML = `<div class="note">Trình duyệt này không ghi âm được. Hãy dùng Chrome (Android) hoặc Safari (iPhone).</div><button class="ghost" data-say="${esc2(target)}">🔊 Nghe mẫu</button>`; return box; }
  box.innerHTML = `<div class="row"><button class="rec">🎤 Bắt đầu đọc</button><button class="ghost model" data-say="${esc2(target)}">🔊 Nghe mẫu</button></div>
    <div class="state muted"></div><div class="tapeout"></div><div class="result"></div>`;
  const state = box.querySelector('.state'), result = box.querySelector('.result'), btn = box.querySelector('.rec');
  const MSG = {
    'not-allowed': 'Chưa được phép dùng micro. Android: chạm biểu tượng bên trái địa chỉ trang → Quyền → Micro → Cho phép. iPhone: Cài đặt → Safari → Micro → Cho phép.',
    'no-speech': 'Bản ghi gần như không có tiếng. Hãy đọc to, rõ, gần micro rồi thử lại.',
  };
  let rs = null, busy = false;
  btn.onclick = async () => {
    if (busy) return;
    if (rs) { rs.stop(); rs = null; return; }
    Speech.stop(); result.innerHTML = ''; box.querySelector('.tapeout').innerHTML = '';
    btn.textContent = '■ Đọc xong'; btn.classList.add('on'); state.textContent = '🎙️ Đang ghi âm… đọc xong bấm “Đọc xong”.';
    rs = await Voice.record({ onDone: async r => {
      rs = null; btn.classList.remove('on');
      if (!r.audioUrl) { btn.textContent = '🎤 Đọc lại'; state.textContent = ''; result.innerHTML = `<div class="note">${MSG[r.error] || 'Không ghi âm được (' + esc2(r.error) + ').'}</div>`; return; }
      box.querySelector('.tapeout').innerHTML = `<div class="row" style="margin-top:6px"><span class="muted">Giọng của bạn:</span><audio controls playsinline src="${r.audioUrl}"></audio></div>`;
      busy = true; btn.disabled = true; btn.textContent = '⏳ Đang chấm…';
      try {
        const sc = await Voice.scoreAudio(target, r.blob, t => state.textContent = t);
        if (sc.score === null) result.innerHTML = `<div class="note">${MSG[sc.error] || esc2(sc.error)}</div>`;
        else {
          const cls = sc.score >= 80 ? 'ok' : sc.score >= 50 ? 'mid' : 'bad';
          result.innerHTML = `<div class="score ${cls}">${sc.score}%</div><div class="pali verse">${sc.words.map((w, i) => `<span class="w ${sc.wordScore[i] >= .8 ? 'ok' : sc.wordScore[i] >= .5 ? 'mid' : 'bad'}">${esc2(w)}</span>`).join(' ')}</div>
            <div class="muted">Máy nghe được: “${esc2(sc.heard)}”</div>
            <div class="muted">${sc.score >= 80 ? 'Rất tốt!' : sc.score >= 50 ? 'Khá. Nghe mẫu rồi đọc lại các từ màu cam, đỏ.' : 'Hãy nghe mẫu, đọc chậm và rõ từng âm tiết.'}</div>`;
          onScore && onScore(sc.score);
        }
      } catch (e) {
        result.innerHTML = `<div class="note">Chưa chấm được: ${esc2(e.message || e)}. Lần đầu dùng cần có mạng để tải bộ chấm điểm.</div>`;
      }
      busy = false; btn.disabled = false; btn.textContent = '🎤 Đọc lại'; state.textContent = '';
    } });
  };
  return box;
}
