/* Cấu hình Firebase cho chức năng tài khoản (không bắt buộc).
   Để trống (null) thì app chạy như cũ: không có đăng nhập, tiến độ chỉ lưu trên máy đang dùng.
   Dán cấu hình web app từ Firebase Console → Project settings → Your apps → SDK setup and configuration → Config.
   Các giá trị này là công khai (không phải mật khẩu); dữ liệu được bảo vệ bằng Firestore Rules trong README. */
window.FIREBASE_CONFIG = null;
