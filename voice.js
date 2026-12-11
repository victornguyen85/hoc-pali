/* Luyện đọc: ghi âm giọng người học, nhận dạng giọng nói và chấm điểm phát âm (0–100%).
   Cách chấm: câu Pāli được viết lại theo cách "đọc như tiếng Việt" (Speech.toViet).
   Trình nhận dạng giọng nói tiếng Việt của máy nghe người học đọc, rồi app so từng âm tiết
   nghe được với âm tiết mong đợi. Đây là điểm ước lượng để tự luyện, không phải điểm thi. */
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

  // Nhận dạng giọng nói để chấm điểm. Phải gọi ngay trong lúc người dùng chạm nút (iPhone bắt buộc),
  // và KHÔNG chạy cùng lúc với ghi âm (Android/iPhone không cho hai việc cùng dùng micro).
  function start(target, cb) {
    let finished = false, transcripts = [], recog, timer;
    const finish = err => {
      if (finished) return; finished = true; clearTimeout(timer);
      try { recog && recog.abort && recog.stop(); } catch { }
      if (transcripts.length) cb.onDone({ ...score(target, transcripts) });
      else cb.onDone({ score: null, error: err || 'no-speech' });
    };
    if (!canRecognize) { setTimeout(() => finish('unsupported')); return { stop() { } }; }
    recog = new SR();
    recog.lang = 'vi-VN'; recog.interimResults = true; recog.maxAlternatives = 5; recog.continuous = false;
    recog.onstart = () => cb.onState('🎙️ Mời đọc… (đọc xong máy tự dừng)');
    recog.onresult = e => {
      const all = [...e.results].map(x => x[0].transcript).join(' ').trim();
      cb.onState('Đang nghe: “' + all + '”');
      transcripts = [all, ...[...e.results].flatMap(x => [...x].map(a => a.transcript))].filter(Boolean);
    };
    recog.onerror = e => finish(e.error);
    recog.onend = () => finish();
    try { recog.start(); } catch (e) { setTimeout(() => finish(e.name === 'InvalidStateError' ? 'busy' : e.message)); }
    timer = setTimeout(() => { try { recog.stop(); } catch { } }, 20000);
    return { stop: () => { try { recog.stop(); } catch { finish(); } } };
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
    rec.onstop = () => { stream.getTracks().forEach(t => t.stop()); cb.onDone({ audioUrl: URL.createObjectURL(new Blob(chunks, { type: rec.mimeType || mt || 'audio/mp4' })) }); };
    rec.start();
    const t = setTimeout(() => rec.state !== 'inactive' && rec.stop(), 30000);
    return { stop: () => { clearTimeout(t); rec.state !== 'inactive' && rec.stop(); } };
  }
  return { canRecognize, canRecord, start, record, score, expected };
})();

/* Bảng luyện đọc dùng chung: chấm điểm, ghi âm nghe lại, nghe mẫu */
function micPanel(target, onScore) {
  const box = document.createElement('div'); box.className = 'mic';
  const esc2 = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const standalone = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  box.innerHTML = `<div class="row">
      ${Voice.canRecognize ? '<button class="rec">🎤 Đọc & chấm điểm</button>' : ''}
      ${Voice.canRecord ? '<button class="ghost tape">🎙️ Ghi âm nghe lại</button>' : ''}
      <button class="ghost model" data-say="${esc2(target)}">🔊 Nghe mẫu</button></div>
    ${Voice.canRecognize ? '' : `<div class="note">${ios && standalone ? 'Trên iPhone, phần chấm điểm chỉ chạy khi mở bằng Safari (không chạy trong app đã cài ra màn hình chính). Hãy mở link trong Safari.' : 'Trình duyệt này chưa hỗ trợ chấm điểm phát âm. Hãy dùng Chrome (Android) hoặc Safari (iPhone).'}</div>`}
    <div class="state muted"></div><div class="result"></div><div class="tapeout"></div>`;
  const state = box.querySelector('.state'), result = box.querySelector('.result');
  const btn = box.querySelector('.rec'), tape = box.querySelector('.tape');
  let session = null, rsess = null;
  const MSG = {
    'not-allowed': 'Chưa được phép dùng micro hoặc nhận dạng giọng nói. Android: chạm biểu tượng ổ khóa cạnh địa chỉ trang → Quyền → Micro → Cho phép. iPhone: Cài đặt → Safari → Micro → Cho phép; và Cài đặt → Quyền riêng tư → Nhận dạng giọng nói → bật cho Safari.',
    'service-not-allowed': 'Máy chưa bật nhận dạng giọng nói. iPhone: Cài đặt → Cài đặt chung → Bàn phím → bật “Đọc chính tả”, và bật Siri. Android: cài/ cập nhật ứng dụng Google.',
    'no-speech': 'Máy chưa nghe được tiếng. Bấm nút rồi đọc ngay, to và rõ, gần micro.',
    'audio-capture': 'Không mở được micro. Hãy đóng các ứng dụng khác đang dùng micro rồi thử lại.',
    network: 'Phần chấm điểm cần có mạng (máy dùng dịch vụ nhận dạng giọng nói trực tuyến).',
    'language-not-supported': 'Máy chưa hỗ trợ nhận dạng tiếng Việt. Android: mở ứng dụng Google → Cài đặt → Giọng nói → Ngôn ngữ → thêm Tiếng Việt.',
    busy: 'Micro đang bận, đợi 1 giây rồi bấm lại.', aborted: 'Đã dừng.'
  };
  if (btn) btn.onclick = () => {
    if (session) { session.stop(); return; }
    if (rsess) { rsess.stop(); rsess = null; }
    Speech.stop(); result.innerHTML = ''; btn.textContent = '■ Dừng'; btn.classList.add('on'); state.textContent = 'Đang mở micro…';
    session = Voice.start(target, {   // gọi ngay trong lúc chạm nút
      onState: t => state.textContent = t,
      onDone: r => {
        session = null; btn.textContent = '🎤 Đọc lại'; btn.classList.remove('on'); state.textContent = '';
        if (r.score !== null && r.score !== undefined) {
          const cls = r.score >= 80 ? 'ok' : r.score >= 50 ? 'mid' : 'bad';
          result.innerHTML = `<div class="score ${cls}">${r.score}%</div><div class="pali verse">${r.words.map((w, i) => `<span class="w ${r.wordScore[i] >= .8 ? 'ok' : r.wordScore[i] >= .5 ? 'mid' : 'bad'}">${esc2(w)}</span>`).join(' ')}</div>
            <div class="muted">Máy nghe được: “${esc2(r.heard)}”</div>
            <div class="muted">${r.score >= 80 ? 'Rất tốt!' : r.score >= 50 ? 'Khá. Nghe mẫu rồi đọc lại các từ màu cam, đỏ.' : 'Hãy nghe mẫu, đọc chậm và rõ từng âm tiết.'}</div>`;
          onScore && onScore(r.score);
        } else result.innerHTML = `<div class="note">${MSG[r.error] || 'Không chấm được (' + esc2(r.error) + '). Thử lại nhé.'}</div>`;
      }
    });
  };
  if (tape) tape.onclick = async () => {
    if (rsess) { rsess.stop(); rsess = null; return; }
    if (session) { session.stop(); }
    Speech.stop(); tape.textContent = '■ Dừng ghi'; tape.classList.add('on'); state.textContent = '🎙️ Đang ghi âm… đọc xong bấm “Dừng ghi”.';
    rsess = await Voice.record({ onDone: r => {
      rsess = null; tape.textContent = '🎙️ Ghi âm nghe lại'; tape.classList.remove('on'); state.textContent = '';
      box.querySelector('.tapeout').innerHTML = r.audioUrl ? `<div class="row" style="margin-top:6px"><span class="muted">Giọng của bạn:</span><audio controls playsinline src="${r.audioUrl}"></audio></div>` : `<div class="note">${MSG[r.error] || 'Không ghi âm được (' + esc2(r.error) + ').'}</div>`;
    } });
  };
  return box;
}
