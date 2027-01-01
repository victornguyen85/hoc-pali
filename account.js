/* Tài khoản người học (không bắt buộc): đăng ký / đăng nhập bằng Google hoặc email,
   đồng bộ tùy chọn giọng đọc, tốc độ và tiến độ học giữa các máy qua Firebase (Auth + Firestore).
   Không đăng nhập: app vẫn chạy bình thường, dữ liệu chỉ nằm trên máy đang dùng. */
'use strict';
const Account = (() => {
  const SDK = window.FIREBASE_SDK || 'https://www.gstatic.com/firebasejs/13.5.1/';
  const cfg = window.FIREBASE_CONFIG;
  const enabled = !!(cfg && cfg.apiKey && cfg.projectId);
  // Khóa tùy chọn: bản trên máy chủ thắng khi đăng nhập ở máy mới. Các khóa còn lại là tiến độ: gộp lại.
  const PREF_KEYS = ['speech', 'player', 'showPA', 'sem', 'hideVi', 'autoSay', 'vocabReverse', 'vocabFilter', 'speakSrc', 'printOpt', 'lrate'];
  let fb = null, user = null, lastSent = '', status = '', timer = null;
  const listeners = new Set();
  let note = null; // thông báo trên trang đăng nhập: { t, ok }

  /* Đăng nhập Google bằng cách chuyển cả trang sang Google rồi quay về app (OpenID Connect, id_token).
     Cần cho iPhone: app mở từ màn hình chính không mở được cửa sổ đăng nhập của Firebase và cũng không báo lỗi;
     signInWithRedirect của Firebase thì hỏng vì authDomain khác tên miền của app. */
  const GS = window.GOOGLE_SIGNIN || {};
  const canRedirect = !!(GS.ready && GS.clientId && GS.redirectUri && (location.origin + location.pathname).replace(/index\.html$/, '') === GS.redirectUri);
  const iOS = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
  const OKEY = 'palioauth'; // không dùng tiền tố "pali." để khỏi bị đồng bộ lên máy chủ
  // Google trả kết quả trong phần # của địa chỉ: lấy ra rồi xóa ngay khỏi thanh địa chỉ
  const back = (() => {
    if (!/^#(.*&)?(id_token|error)=/.test(location.hash)) return null;
    const q = new URLSearchParams(location.hash.slice(1));
    history.replaceState(null, '', location.pathname + location.search + '#/account');
    return q;
  })();
  const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
  const rnd = () => hex(crypto.getRandomValues(new Uint8Array(24)));
  const sha = async t => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t)));
  const fail = t => Object.assign(new Error(t), { vi: true });
  async function googleRedirect() {
    const state = rnd(), raw = rnd();
    localStorage.setItem(OKEY, JSON.stringify({ state, raw, at: Date.now() }));
    location.assign('https://accounts.google.com/o/oauth2/v2/auth?' + new URLSearchParams({
      client_id: GS.clientId, redirect_uri: GS.redirectUri, response_type: 'id_token', scope: 'openid email profile',
      state, nonce: await sha(raw), prompt: 'select_account', hl: 'vi' }));
  }
  async function finishRedirect(q) {
    const saved = parse(localStorage.getItem(OKEY)); localStorage.removeItem(OKEY);
    if (q.get('error')) throw fail(q.get('error') === 'access_denied' ? 'Bạn đã hủy đăng nhập Google.' : 'Google báo lỗi: ' + q.get('error'));
    if (!saved || saved.state !== q.get('state') || Date.now() - saved.at > 36e5) throw fail('Phiên đăng nhập không khớp hoặc đã quá hạn. Hãy bấm đăng nhập lại.');
    const idToken = q.get('id_token');
    const claims = parse(atob((idToken.split('.')[1] || '').replace(/-/g, '+').replace(/_/g, '/')));
    if (!claims || claims.nonce !== await sha(saved.raw)) throw fail('Phiên đăng nhập không hợp lệ. Hãy bấm đăng nhập lại.');
    await load();
    return fb.auth.signInWithCredential(fb.A, new fb.auth.OAuthProvider('google.com').credential({ idToken, rawNonce: saved.raw }));
  }
  const parse = s => { try { return JSON.parse(s); } catch { return null; } };
  const emit = () => listeners.forEach(f => { try { f(); } catch { } });

  function snapshot() {
    const o = {};
    for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k.startsWith('pali.')) o[k.slice(5)] = localStorage.getItem(k); }
    return o;
  }
  const isObj = x => x && typeof x === 'object' && !Array.isArray(x);
  function mergeKey(k, a, b) { // a: trên máy, b: trên máy chủ (đã parse)
    if (a == null) return b; if (b == null) return a;
    if (PREF_KEYS.includes(k)) return b;
    if (k === 'days') return [...new Set([...a, ...b])].sort().slice(-400);
    if (k === 'best' || k === 'srs') { const o = { ...a }; for (const [x, v] of Object.entries(b)) o[x] = Math.max(o[x] ?? -1, v); return o; }
    if (k === 'rv') { const o = { ...a }; for (const [x, v] of Object.entries(b)) if (!o[x] || (v.seen || 0) > (o[x].seen || 0)) o[x] = v; return o; }
    if (k === 'exam') { const o = { ...a }; for (const [x, v] of Object.entries(b)) o[x] = !o[x] || v.best > o[x].best ? { ...v, best: Math.max(v.best, o[x] ? o[x].best : 0) } : o[x]; return o; }
    if (k === 'reviewDay') return isObj(a) && isObj(b) ? { ...a, ...b } : b;
    if (isObj(a) && isObj(b)) return { ...b, ...a }; // done, wrong…: hợp hai bên
    return a;
  }
  let loading = null;
  const load = () => loading || (loading = load0().catch(e => { loading = null; throw e; })); // gọi nhiều nơi vẫn chỉ tải một lần
  async function load0() {
    const [app, auth, fs] = await Promise.all(['firebase-app.js', 'firebase-auth.js', 'firebase-firestore.js'].map(f => import(SDK + f)));
    const a = app.initializeApp(cfg);
    fb = { app, auth, fs, A: auth.getAuth(a), DB: fs.getFirestore(a) };
    fb.A.languageCode = 'vi';
    return fb;
  }
  const ref = () => fb.fs.doc(fb.DB, 'users', user.uid);
  async function pull() {
    const snap = await fb.fs.getDoc(ref());
    const remote = snap.exists() ? (snap.data().data || {}) : {};
    const local = snapshot(), keys = new Set([...Object.keys(local), ...Object.keys(remote)]);
    for (const k of keys) {
      const m = mergeKey(k, parse(local[k]), parse(remote[k]));
      if (m != null) localStorage.setItem('pali.' + k, JSON.stringify(m));
    }
  }
  async function push(force) {
    if (!user) return;
    const data = snapshot(), s = JSON.stringify(data);
    if (!force && s === lastSent) return;
    await fb.fs.setDoc(ref(), { data, name: user.displayName || '', email: user.email || '', updatedAt: fb.fs.serverTimestamp() });
    lastSent = s; status = 'Đã đồng bộ lúc ' + new Date().toLocaleTimeString('vi-VN'); emit();
  }
  const safePush = () => push().catch(e => { status = 'Chưa đồng bộ được (' + (e.code || e.message) + '), sẽ thử lại.'; emit(); });
  async function onLogin(u) {
    user = u; status = 'Đang đồng bộ…'; emit();
    try { await pull(); await push(true); window.dispatchEvent(new Event('pali:synced')); }
    catch (e) { status = 'Chưa đồng bộ được: ' + (e.code || e.message); emit(); }
    clearInterval(timer); timer = setInterval(safePush, 15000);
  }
  async function init() {
    if (!enabled) return;
    if (back) {
      note = { t: 'Đang hoàn tất đăng nhập Google…', ok: true };
      finishRedirect(back).then(() => { note = null; }, e => { note = { t: msg(e) }; }).then(emit);
    }
    try {
      await load();
      fb.auth.onAuthStateChanged(fb.A, u => { if (u) onLogin(u); else { user = null; clearInterval(timer); status = ''; emit(); } });
      document.addEventListener('visibilitychange', () => document.visibilityState === 'hidden' && safePush());
    } catch (e) { status = 'Không tải được chức năng tài khoản (cần mạng).'; emit(); }
  }
  const VI = {
    'auth/invalid-email': 'Email không hợp lệ.', 'auth/missing-password': 'Hãy nhập mật khẩu.', 'auth/weak-password': 'Mật khẩu cần ít nhất 6 ký tự.',
    'auth/email-already-in-use': 'Email này đã đăng ký. Hãy bấm “Đăng nhập”.', 'auth/invalid-credential': 'Email hoặc mật khẩu chưa đúng. Mật khẩu ở đây là của app, không phải mật khẩu Gmail. Nếu trước đây bạn đăng nhập bằng Google, hãy bấm nút Google.',
    'auth/wrong-password': 'Mật khẩu chưa đúng.', 'auth/user-not-found': 'Chưa có tài khoản với email này. Hãy bấm “Đăng ký”.',
    'auth/too-many-requests': 'Thử sai nhiều lần, hãy đợi ít phút.', 'auth/network-request-failed': 'Không có mạng.',
    'auth/popup-blocked': 'Trình duyệt đã chặn cửa sổ đăng nhập. Hãy bấm lại lần nữa, hoặc dùng email bên dưới.',
    'auth/popup-closed-by-user': 'Đã đóng cửa sổ đăng nhập.', 'auth/unauthorized-domain': 'Tên miền này chưa được cho phép trong Firebase.',
  };
  const msg = e => VI[e.code] || (e.vi ? e.message : /import|module|fetch/i.test(e.message || '') ? 'Không tải được chức năng đăng nhập. Hãy kiểm tra mạng rồi thử lại.' : 'Không đăng nhập được (' + (e.code || e.message || e) + ').');
  async function google() {
    if (typeof Voice !== 'undefined' && Voice.inApp) throw fail('Google không cho đăng nhập khi app mở bên trong Zalo/Facebook. Hãy bấm ⋯ rồi chọn mở bằng Safari hoặc Chrome.');
    if (iOS && canRedirect) return googleRedirect();
    if (iOS && navigator.standalone) throw fail('App mở từ màn hình chính iPhone chưa đăng nhập bằng Google được. Hãy dùng email bên dưới: lần đầu thì đặt một mật khẩu mới rồi bấm “Đăng ký”.');
    if (!fb) await load(); // đã tải sẵn thì gọi ngay trong lúc chạm, để trình duyệt không chặn cửa sổ
    try { await fb.auth.signInWithPopup(fb.A, new fb.auth.GoogleAuthProvider()); }
    catch (e) { if (canRedirect && (e.code === 'auth/popup-blocked' || e.code === 'auth/operation-not-supported-in-this-environment')) return googleRedirect(); throw e; }
  }
  async function email(mode, em, pw, name) {
    await load();
    if (mode === 'up') { const c = await fb.auth.createUserWithEmailAndPassword(fb.A, em, pw); if (name) await fb.auth.updateProfile(c.user, { displayName: name }); return c; }
    return fb.auth.signInWithEmailAndPassword(fb.A, em, pw);
  }
  async function reset(em) { await load(); return fb.auth.sendPasswordResetEmail(fb.A, em); }
  async function logout(clearLocal) {
    await safePush(); await fb.auth.signOut(fb.A);
    if (clearLocal) Object.keys(snapshot()).forEach(k => localStorage.removeItem('pali.' + k));
    lastSent = '';
  }
  async function remove() { // xóa dữ liệu trên máy chủ
    await fb.fs.deleteDoc(ref()); lastSent = '';
  }

  /* ---------- trang Tài khoản ---------- */
  function page() {
    setTitle('Tài khoản', true); setTab('home');
    if (!enabled) {
      view.innerHTML = `<div class="card"><h2>Tài khoản</h2><p>Chức năng đăng nhập chưa được bật cho app này.</p><p class="muted">Tiến độ và tùy chọn của bạn vẫn được lưu trên máy đang dùng.</p></div>`;
      return;
    }
    const draw = () => {
      if (location.hash !== '#/account') return listeners.delete(draw);
      if (user) {
        view.innerHTML = `<div class="card"><h2>👤 ${esc(user.displayName || user.email || 'Người học')}</h2>${user.email ? `<p class="muted">${esc(user.email)}</p>` : ''}
          <p>Tùy chọn giọng đọc, tốc độ, phiên âm và toàn bộ tiến độ học (ôn tập, sổ câu sai, điểm thi, điểm đọc, chuỗi ngày học) được lưu vào tài khoản và đồng bộ giữa các máy.</p>
          <p class="muted" id="st">${esc(status)}</p>
          <div class="row"><button id="sync">🔄 Đồng bộ ngay</button><a class="btn ghost" href="#/progress">📊 Xem tiến độ</a></div></div>
          <div class="card"><h3>Đăng xuất</h3><label><input type="checkbox" id="clr" checked> Xóa dữ liệu học trên máy này khi đăng xuất (nên chọn nếu dùng máy chung)</label>
          <div class="row" style="margin-top:8px"><button class="ghost" id="out">Đăng xuất</button></div></div>
          <div class="card"><h3>Xóa dữ liệu trên máy chủ</h3><p class="muted">Xóa bản lưu tiến độ của tài khoản này trên máy chủ. Dữ liệu trên máy đang dùng vẫn giữ.</p><button class="ghost" id="del">Xóa dữ liệu trên máy chủ</button></div>`;
        $('#sync').onclick = () => { status = 'Đang đồng bộ…'; emit(); onLogin(user); };
        $('#out').onclick = async () => { await logout($('#clr').checked); location.hash = '#/'; };
        $('#del').onclick = async () => { const b = $('#del'); if (!b.dataset.sure) { b.dataset.sure = 1; b.textContent = 'Bấm lần nữa để xóa vĩnh viễn'; return; }
          clearInterval(timer); await remove(); status = 'Đã xóa dữ liệu trên máy chủ. Đồng bộ tự động tạm dừng đến lần đăng nhập sau.'; emit(); };
        return;
      }
      view.innerHTML = `<div class="card"><h2>Đăng nhập / Đăng ký</h2>
        <p class="muted">Không bắt buộc. Đăng nhập để lưu tùy chọn giọng đọc, tốc độ và tiến độ học vào tài khoản, dùng tiếp trên điện thoại, máy tính bảng hay máy tính khác.</p>
        <button id="g" class="gbtn">Đăng nhập bằng Google</button>
        <div id="err" role="status"></div>
        <div class="or">hoặc dùng email</div>
        <input type="text" id="nm" placeholder="Tên hiển thị (khi đăng ký)" autocomplete="name">
        <input type="email" id="em" placeholder="Email" autocomplete="email" autocapitalize="off">
        <input type="password" id="pw" placeholder="Mật khẩu (ít nhất 6 ký tự)" autocomplete="current-password">
        <div class="row" style="margin-top:8px"><button id="in">Đăng nhập</button><button class="ghost" id="up">Đăng ký</button><button class="ghost" id="fg">Quên mật khẩu</button></div>
        </div>
        <p class="muted">Không đăng nhập vẫn học bình thường; tiến độ chỉ lưu trên máy này.</p>`;
      const err = (t, ok) => { note = t ? { t, ok } : null; const b = $('#err'); if (!b) return; b.innerHTML = t ? `<p class="${ok ? 'ok' : 'bad'}">${esc(t)}</p>` : ''; if (t && !ok) b.scrollIntoView({ block: 'nearest' }); };
      if (note) err(note.t, note.ok);
      const run = (f, wait) => async () => { err(wait || '', true); try { await f(); if (note && note.t === wait) err(''); } catch (e) { err(msg(e)); } };
      $('#g').onclick = run(google, 'Đang mở trang đăng nhập Google…');
      $('#in').onclick = run(() => email('in', $('#em').value.trim(), $('#pw').value));
      $('#up').onclick = run(() => email('up', $('#em').value.trim(), $('#pw').value, $('#nm').value.trim()));
      $('#fg').onclick = run(async () => { const e = $('#em').value.trim(); if (!e) return err('Nhập email trước.'); await reset(e); err('Đã gửi email đặt lại mật khẩu đến ' + e + '.', true); });
    };
    listeners.add(draw); draw();
  }
  const badge = () => { const b = document.getElementById('acct'); if (!b) return; b.hidden = !enabled; b.textContent = user ? '👤' : '🔑'; b.title = user ? 'Tài khoản: ' + (user.displayName || user.email || '') : 'Đăng nhập'; };
  listeners.add(badge);
  return { enabled, init, page, user: () => user, badge };
})();
Account.badge(); Account.init();
// Sau khi đồng bộ (vd. đăng nhập ở máy mới), vẽ lại trang để hiện tiến độ/tùy chọn mới
window.addEventListener('pali:synced', () => { if (typeof D === 'undefined' || !D) return; if (typeof SEM !== 'undefined' && store.get('sem') && store.get('sem') !== SEM && typeof setSem === 'function') setSem(store.get('sem')); if (typeof route === 'function' && location.hash !== '#/account') route(); });
