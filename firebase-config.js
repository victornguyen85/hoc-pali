/* Cấu hình Firebase cho chức năng tài khoản (không bắt buộc).
   Để trống (null) thì app chạy như cũ: không có đăng nhập, tiến độ chỉ lưu trên máy đang dùng.
   Dán cấu hình web app từ Firebase Console → Project settings → Your apps → SDK setup and configuration → Config.
   Các giá trị này là công khai (không phải mật khẩu); dữ liệu được bảo vệ bằng Firestore Rules trong README. */
window.FIREBASE_CONFIG = {
  apiKey: "AIzaSyAjIxq1vcX968kCEfrL3GL3fpXVG9M8aOQ",
  authDomain: "hoc-pali-phtx-k11.firebaseapp.com",
  projectId: "hoc-pali-phtx-k11",
  storageBucket: "hoc-pali-phtx-k11.firebasestorage.app",
  messagingSenderId: "1015924226343",
  appId: "1:1015924226343:web:312ae21e98e372fbdb9102"
};
/* Đăng nhập Google trên iPhone (app mở từ màn hình chính): chuyển trang sang Google rồi quay lại redirectUri.
   clientId là giá trị công khai. Chỉ đặt ready: true sau khi redirectUri đã có trong
   Google Cloud Console → Credentials → Web client → Authorized redirect URIs (xem README). */
window.GOOGLE_SIGNIN = {
  clientId: "1015924226343-ol71bilu826pm9maoo71fk0392vgdeh4.apps.googleusercontent.com",
  redirectUri: "https://victornguyen85.github.io/hoc-pali/",
  ready: false
};
