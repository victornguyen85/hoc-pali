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

  const noParallel = () => localStorage.getItem('pali.noParallel') === '1';
  // Bắt đầu một lượt đọc. cb: onState(text), onDone(result)
  function start(target, cb) {
    let rec = null, stream = null, chunks = [], audioUrl = null, finished = false, transcripts = [], recog = null;
    const finish = err => {
      if (finished) return; finished = true;
      try { recog && recog.stop(); } catch { }
      const done = () => { stream && stream.getTracks().forEach(t => t.stop());
        cb.onDone({ ...(transcripts.length ? score(target, transcripts) : { score: null }), audioUrl, error: err }); };
      if (rec && rec.state !== 'inactive') { rec.onstop = () => { audioUrl = URL.createObjectURL(new Blob(chunks, { type: rec.mimeType || 'audio/webm' })); done(); }; rec.stop(); } else done();
    };
    const startRecog = () => {
      if (!canRecognize) return;
      recog = new SR(); recog.lang = 'vi-VN'; recog.interimResults = true; recog.maxAlternatives = 5; recog.continuous = false;
      recog.onresult = e => {
        const r = e.results[e.results.length - 1];
        cb.onState('Đang nghe: “' + r[0].transcript + '”');
        if (r.isFinal) { transcripts = [...e.results].flatMap(x => [...x].map(a => a.transcript)); const all = [...e.results].map(x => x[0].transcript).join(' '); if (all) transcripts.unshift(all); }
      };
      recog.onerror = e => {
        if (e.error === 'audio-capture' && rec && !noParallel()) { // máy không cho vừa ghi âm vừa nhận dạng
          localStorage.setItem('pali.noParallel', '1'); try { rec.stop(); } catch { } rec = null; stream && stream.getTracks().forEach(t => t.stop()); stream = null;
          return setTimeout(startRecog, 300);
        }
        finish(e.error);
      };
      recog.onend = () => finish();
      try { recog.start(); } catch (e) { finish(e.message); }
    };
    const begin = async () => {
      if (canRecord && !(canRecognize && noParallel())) {
        try {
          stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true } });
          rec = new MediaRecorder(stream); rec.ondataavailable = e => e.data.size && chunks.push(e.data); rec.start();
        } catch (e) { return finish(e.name === 'NotAllowedError' ? 'not-allowed' : e.message); }
      }
      cb.onState('🎙️ Mời đọc…');
      if (canRecognize) startRecog(); else setTimeout(() => finish(), 6000);
    };
    begin();
    return { stop: () => { if (recog) { try { recog.stop(); } catch { } } else finish(); } };
  }
  return { canRecognize, canRecord, start, score, expected };
})();

/* Bảng luyện đọc dùng chung: gắn vào một phần tử, đọc câu/ từ `target` */
function micPanel(target, onScore) {
  const box = document.createElement('div'); box.className = 'mic';
  const esc2 = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  if (!Voice.canRecognize && !Voice.canRecord) { box.innerHTML = '<div class="muted">Trình duyệt này không ghi âm được. Hãy dùng Chrome (Android) hoặc Safari (iPhone).</div>'; return box; }
  box.innerHTML = `<div class="row"><button class="rec">🎤 Đọc & chấm điểm</button><button class="ghost model" data-say="${esc2(target)}">🔊 Nghe mẫu</button></div>
    <div class="state muted"></div><div class="result"></div>`;
  const btn = box.querySelector('.rec'), state = box.querySelector('.state'), result = box.querySelector('.result');
  let session = null;
  btn.onclick = () => {
    if (session) { session.stop(); return; }
    Speech.stop(); result.innerHTML = ''; btn.textContent = '■ Đọc xong'; btn.classList.add('on');
    session = Voice.start(target, {
      onState: t => state.textContent = t,
      onDone: r => {
        session = null; btn.textContent = '🎤 Đọc lại'; btn.classList.remove('on'); state.textContent = '';
        const msg = { 'not-allowed': 'Chưa được phép dùng micro. Hãy cho phép micro cho trang này trong cài đặt trình duyệt.', 'no-speech': 'Không nghe thấy tiếng. Hãy đọc to và rõ hơn, gần micro.', network: 'Chấm điểm cần có mạng (máy dùng dịch vụ nhận dạng giọng nói trực tuyến).', 'service-not-allowed': 'Máy chưa bật nhận dạng giọng nói. Trên iPhone: Cài đặt → Cài đặt chung → Bàn phím → bật Đọc chính tả; và bật Siri.', 'language-not-supported': 'Máy chưa hỗ trợ nhận dạng tiếng Việt.' }[r.error];
        let html = '';
        if (r.score !== null && r.score !== undefined) {
          const cls = r.score >= 80 ? 'ok' : r.score >= 50 ? 'mid' : 'bad';
          html += `<div class="score ${cls}">${r.score}%</div><div class="pali verse">${r.words.map((w, i) => `<span class="w ${r.wordScore[i] >= .8 ? 'ok' : r.wordScore[i] >= .5 ? 'mid' : 'bad'}">${esc2(w)}</span>`).join(' ')}</div>
            <div class="muted">Máy nghe được: “${esc2(r.heard)}”</div>
            <div class="muted">${r.score >= 80 ? 'Rất tốt!' : r.score >= 50 ? 'Khá. Nghe mẫu và đọc lại các từ màu cam/đỏ.' : 'Hãy nghe mẫu, đọc chậm và rõ từng âm tiết.'}</div>`;
          onScore && onScore(r.score);
        } else if (msg) html += `<div class="note">${msg}</div>`;
        else if (!Voice.canRecognize) html += '<div class="note">Trình duyệt này chỉ ghi âm được, chưa chấm điểm được. Hãy dùng Chrome (Android) hoặc Safari (iPhone) để chấm điểm.</div>';
        else if (r.error) html += `<div class="note">Không chấm được (${esc2(r.error)}). Thử lại nhé.</div>`;
        if (r.audioUrl) html += `<div class="row" style="margin-top:6px"><span class="muted">Giọng của bạn:</span><audio controls src="${r.audioUrl}"></audio></div>`;
        result.innerHTML = html;
      }
    });
  };
  return box;
}
