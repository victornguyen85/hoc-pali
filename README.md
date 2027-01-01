# Học Pāli căn bản

Ứng dụng web học Cổ ngữ Pāli căn bản cho người mới bắt đầu, đặc biệt là học viên Khóa 11, Khoa Phật học Từ xa (HVPGVN tại TP.HCM). Nội dung dựa theo tài liệu và bài giảng của **NS.TS.TN. Hiếu Liên**.

**Dùng ngay:** https://victornguyen85.github.io/hoc-pali/

## Có gì trong app (Học kỳ 1, 2, 3)

- Ôn tập mỗi ngày (lặp lại ngắt quãng, chuỗi ngày học), Sổ câu sai, Thi thử cuối kỳ (30 câu/30 phút), Phân tích câu, Tiến độ học, In bảng từ vựng/biến cách ra PDF (`study.js`).
- Chọn học kỳ ở đầu trang Bài học. HK1, HK2 đủ 16 bài; HK3 đang cập nhật theo tiến độ lớp.
- **Bài học:** 16 bài, mỗi bài có tóm tắt, video bài giảng, từ vựng, bài tập.
- **Từ vựng:** thẻ lật, ghi nhớ từ đã thuộc; mỗi từ có một câu ví dụ kèm nghĩa từng chữ và cách dùng từ trong câu.
- **Ngữ pháp:** bảng biến cách danh từ nam tánh “a”, “i”; chia động từ thì hiện tại, tương lai; tra cứu dạng từ.
- **Luyện đọc:** câu niệm Phật, kệ hồi hướng, kệ Pháp Cú 1–2; chạm từng từ để xem nghĩa.
- **Bài tập:** trắc nghiệm, điền từ, dịch hai chiều, chấm điểm tự động.
- **Luyện đọc thành tiếng:** người học tự đọc, app ghi âm để nghe lại và chấm điểm phát âm (0–100%) bằng mô hình Whisper chạy ngay trong trình duyệt (tải ~80 MB lần đầu, sau đó dùng ngoại tuyến).
- **Nghe phát âm:** dùng giọng đọc có sẵn trên máy (mặc định tiếng Việt; có thể chọn Indonesia hoặc Hindi).

## Cài lên điện thoại, dùng khi không có mạng
- **Android (Chrome):** mở link trên → menu ⋮ → “Thêm vào màn hình chính” / “Cài đặt ứng dụng”.
- **iPhone (Safari):** mở link → nút Chia sẻ → “Thêm vào MH chính”.

Mở app một lần khi có mạng, sau đó dùng được khi không có mạng (trừ video).

## Cấu trúc mã
- `index.html`, `style.css`, `app.js`, `speech.js` – app, không cần build.
- `data/semesters.json` – danh sách học kỳ.
- `data/hk1.json`, `data/hk2.json`, `data/hk3.json` – nội dung từng học kỳ; sinh ra từ `tools/make_hkN.py` (vd. `python3 tools/make_hk3.py data/hk3.json`). Thêm bài HK3 mới: sửa `tools/make_hk3.py`, chạy lại, rồi tăng `VERSION` trong `sw.js`.
- `pics.js`, `data/pics.json` – hình minh họa từ vựng và bài ghép hình; sinh từ `tools/make_pics.py` + `tools/pics_to_webp.js` (từ mới: thêm vào bảng `MAP` rồi chạy lại, xem đầu file). Hình: Microsoft Fluent Emoji (MIT) và hình tự vẽ.
- `examples.js`, `data/examples.json` – câu ví dụ cho từng từ; soạn ở `tools/examples_hkN.txt`, rồi chạy `node tools/make_examples.js` (báo lỗi nếu từ mới chưa có câu, hoặc cách/ngôi không khớp bảng). Câu đề xuất có nhãn “cần duyệt”.
- `sw.js` – lưu app để dùng ngoại tuyến. **Mỗi lần sửa nội dung, tăng `VERSION` trong `sw.js`.**

Nội dung đang ở dạng bản nháp, chờ duyệt. Đáp án bài tập có nhãn “cần duyệt” do người soạn app làm.

## Tài khoản người học (Firebase, không bắt buộc)

Khi `firebase-config.js` để `null`, app chạy như cũ (không có đăng nhập). Để bật:

1. Vào https://console.firebase.google.com → **Create a project** (tắt Google Analytics cũng được).
2. **Build → Authentication → Get started** → tab *Sign-in method*: bật **Google** và **Email/Password**.
   Tab *Settings → Authorized domains* → **Add domain**: `victornguyen85.github.io`.
3. **Build → Firestore Database → Create database** (chọn vùng `asia-southeast1`, chế độ *production*). Tab **Rules**, dán và **Publish**:

   ```
   rules_version = '2';
   service cloud.firestore {
     match /databases/{database}/documents {
       match /users/{uid} {
         allow read, write: if request.auth != null && request.auth.uid == uid;
       }
     }
   }
   ```
4. **Project settings (⚙️) → Your apps → Web (</>)** → đặt tên, **Register app** → chép khối `firebaseConfig`
   và dán vào `firebase-config.js`: `window.FIREBASE_CONFIG = { apiKey: "...", authDomain: "...", projectId: "...", ... };`
5. Đăng nhập Google trên iPhone: vào https://console.cloud.google.com/apis/credentials → **Web client (auto created by Google Service)**
   → **Authorized redirect URIs** → thêm đúng địa chỉ app (có dấu `/` cuối) → **Save**, rồi đặt `ready: true` trong `window.GOOGLE_SIGNIN`.
6. Tăng `VERSION` trong `sw.js` và `?v=` trong `index.html`, rồi đẩy lên GitHub.

Dữ liệu lưu ở `users/{uid}`: toàn bộ khóa `pali.*` trong trình duyệt (giọng đọc, tốc độ, phiên âm, ôn tập, sổ câu sai, điểm thi, điểm đọc, chuỗi ngày học). Khi đăng nhập ở máy mới: tùy chọn lấy theo tài khoản, tiến độ được gộp hai bên.
