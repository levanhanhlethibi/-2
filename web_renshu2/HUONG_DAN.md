# 読解・聴解の練習② — Web luyện tập (Buổi 2)

## 1. Nội dung

| Phần | Nội dung | Số câu | Cách chấm |
|---|---|---|---|
| 第1部 問題1 | 3 bài đọc × 5 câu trắc nghiệm | 15 | Máy chấm |
| 第1部 問題2 | 3 bài đọc, câu hỏi viết | 16 | HS tự đối chiếu, GV chấm lại |
| 第2部 問題1 | 5 câu nghe – trả lời viết | 5 | HS tự đối chiếu, GV chấm lại |
| 第2部 問題2 | 2 bài nghe × 3 nhận định ○/× | 6 | Máy chấm |

**Tổng 42 câu** — 21 câu máy chấm, 21 câu viết.

## 2. Cách hoạt động

**Trong lúc làm bài**

- Mỗi file nghe chỉ bấm được **1 lần**, **không tạm dừng, không tua**. Bấm là chạy hết, xong thì nút khoá lại.
- 第2部 hoàn toàn không có chữ để đọc: hội thoại, câu hỏi và các nhận định ○/× đều nằm trong file nghe.
- Không có đáp án, giải thích hay script nào hiện trên trang.

**Sau khi bấm "Nộp bài & chấm điểm"**

- Trắc nghiệm và ○/× được tô xanh/đỏ, hiện 正解 và giải thích tiếng Việt.
- Mỗi câu viết hiện **đáp án mẫu** ngay dưới bài viết của học sinh, kèm 3 nút **Đúng (1đ) / Gần đúng (0,5đ) / Chưa đúng (0đ)** để học sinh tự đối chiếu; điểm tổng cập nhật ngay.
- Mỗi bài nghe hiện **script đầy đủ** (kèm 質問, tín hiệu quyết định, bẫy cần loại) và **một trình phát tự do có thể tua, tạm dừng** đặt ngay cạnh script — vừa nghe vừa dò chữ để xác nhận.
- Nút **Tải bài làm + kết quả (.txt)** xuất ra: điểm từng phần, chi tiết từng câu khách quan, và **nguyên văn bài viết của học sinh cạnh đáp án mẫu** để giáo viên chấm lại.

## 3. Dùng ngay / đưa lên mạng

Mở `index.html` bằng Chrome (giữ nguyên thư mục `audio` bên cạnh). Muốn có link cho học sinh:

- **Netlify Drop** — vào https://app.netlify.com/drop, kéo cả thư mục `web_renshu2` vào, nhận link ngay.
- **GitHub Pages** — upload `index.html` + thư mục `audio` vào một repo public, bật Settings → Pages → branch `main` / root.

Nếu bạn đã đưa buổi 1 lên rồi thì tạo thư mục con `buoi2/` trong cùng repo, link sẽ là `.../buoi2/`.

## 4. Bốn chỗ trong đề tôi đã sửa trên web (bản PDF/Word chưa sửa)

| Vị trí | Bản PDF hiện tại | Web đang dùng |
|---|---|---|
| 問題2（1）đoạn 2 | 公図書館館の主な役割 | 公共図書館の主な役割 |
| 問題2（2）dòng tác giả | 会社員　53歲 (chữ phồn thể) | 会社員　53歳 |
| 問題2（3）đoạn 1 | 時間を持て余り気味で | 時間を持て余し気味で |
| 問題1（3）問い２ | …早口になる傾向があるの理由として | …早口になる傾向がある」の理由として (thêm 「」 cho đúng ngữ pháp) |

## 4b. Nguồn dữ liệu của web

- Bài đọc, câu hỏi, phương án: `Ams/読解・聴解の練習2.docx`
- Đáp án mẫu, giải thích, script nghe: `Ams/Buổi 2/Dap_an_Giai_thich_Dich_Doc_hieu_Renshu2.docx`

Web **luôn lấy đáp án từ file đáp án**, không lấy phần 「答え：」 mà bạn đã điền sẵn trong bản .docx của đề — nên bản đề dùng để dạy và bản web không đá nhau. Muốn sửa đáp án cho web thì sửa trong file đáp án rồi bảo tôi chạy lại `_nguon/extract2.py`.

## 5. Câu 問題1（1）問２「そこ」

Web giữ nguyên đề gốc (4 phương án cũ, đáp án 2). Phần giải thích sau khi nộp có ghi rõ: xét chặt chẽ về ngữ pháp thì 「そこ」 trỏ 「生命のプログラム」 — phương án này không có trong đề, nên đáp án 2 là theo ý ra đề. Nếu bạn muốn siết lại, sửa phương án 2 thành 「生命のプログラム」 trong `index.html` (tìm `生物が成長する過程`) là xong, đáp án vẫn là số 2.

Ngoài ra bài 防犯カメラ vẫn còn hai điểm nhỏ chưa sửa (đã nêu trong `Ra_soat_de_Renshu2.docx`): số 「約3分の1の3,823件」 thực tế là ~38,9% (gần 2/5 hơn), và dòng chú thích 「防犯カメラ管理ステッカー（提供：市川市）」 vẫn còn dù không có ảnh — trên web tôi giữ nguyên dòng này theo đề.
