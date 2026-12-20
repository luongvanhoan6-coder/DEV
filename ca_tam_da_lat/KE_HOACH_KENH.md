# Kế hoạch kênh CÁ TẦM ĐÀ LẠT – tháng 1 (21/12/2026 – 19/01/2027)

## 1. Định vị

**Tên:** Cá Tầm Đà Lạt · **Khẩu hiệu:** *Từ dòng suối lạnh đến bàn ăn*

**Giới thiệu trang (bio, dán vào fanpage):**
> Cá Tầm Đà Lạt – kênh thông tin về nghề nuôi cá tầm nước lạnh: thị trường, kỹ thuật, nguồn gốc và văn hóa ẩm thực của vùng đất cao nguyên. Tin tức trích nguồn chính thống, góc nhìn từ người trong nghề. 🐟❄️

**Ba nhóm người đọc:**

| Nhóm | Họ cần gì | Trụ cột phục vụ |
|---|---|---|
| Người nuôi, nhà đầu tư cá nước lạnh | Giá, cung cầu, quy định, kỹ thuật, phòng bệnh | 1, 2, 4 |
| Nhà hàng, thương lái, người mua sỉ | Giá tại trại, nguồn gốc, nguồn cung trước Tết | 1, 2 |
| Du khách, người tiêu dùng | Ăn gì, ăn ở đâu, chọn cá tươi, câu chuyện Đà Lạt | 3 |

**Giá trị khác biệt:** (1) mọi con số đều có nguồn và ngày; (2) "Góc nhìn của kênh" được tách riêng khỏi tin; (3) số liệu tự đo, tự khảo sát tại Đà Lạt (nhiệt độ nước, giá tại trại). Đây là thứ các trang khác không có.

## 2. Bốn trụ cột và lịch đăng

| Khung giờ | Nội dung chính | Định dạng |
|---|---|---|
| **06:00** | Ưu tiên 1 – Bản tin thị trường | Status 1–3 câu; thứ Hai và thứ Năm là bài ngắn |
| **11:00** | Ưu tiên 2 – Nhập khẩu & pháp lý (T2, T4, T6) · Ưu tiên 4 – Kỹ thuật (T3, T5, T7, CN) | Bài 80–150 chữ |
| **15:00** | Video series (T4, T7) · Status tương tác (các ngày còn lại) | Video 9:16 / câu hỏi, bình chọn |
| **19:00** | Ưu tiên 3 – Ẩm thực, du lịch (giờ vàng) · thứ Năm: Góc nhìn thị trường | Bài ngắn + ảnh |

Tỉ lệ tháng 1 (120 bài, `data/lich_dang_30_ngay.csv`):

| Ưu tiên | Trụ cột | Số bài | Tỉ lệ |
|---|---|---|---|
| 1 | Thị trường | 41 | 34% |
| 2 | Nhập khẩu & pháp lý | 17 | 14% |
| 3 | Ẩm thực – du lịch | 37 | 31% |
| 4 | Kỹ thuật & giá trị Đà Lạt | 25 | 21% |

*Vì sao ưu tiên 2 ít bài hơn ưu tiên 3:* tin chính thống về nhập khẩu cá tầm không ra hằng ngày. Đăng dày hơn sẽ phải lặp lại hoặc dùng nguồn kém tin cậy. Ẩm thực – du lịch có nhiều chất liệu thật (ảnh, trải nghiệm) và kéo người theo dõi mới cho kênh. Khi có tin pháp lý mới, bài đó **được chen vào khung 06:00 hoặc 11:00**, thay bài ít quan trọng hơn.

Ngày đặc biệt trong tháng: 24/12 (Noel), 31/12–01/01 (Tết Dương lịch), giữa tháng 1 (thị trường trước Tết Nguyên đán 2027).

## 3. Quy tắc nguồn tin (bắt buộc)

1. **Mỗi bài có dòng "Nguồn:"**, ghi tên nguồn và ngày công bố. Danh mục và hạng nguồn nằm trong `data/nguon_tin.csv`:
   - **A** – cơ quan nhà nước, văn bản pháp luật, FAO/CITES
   - **B** – VASEP, báo của Bộ, báo Lâm Đồng, Viện NTTS I
   - **C** – báo chí quốc gia
   - **D** – trang bán hàng, cẩm nang du lịch: **không dùng làm số liệu**
   - **X** – khảo sát của kênh: ghi rõ cách làm
2. Mọi con số phải nằm trong `data/du_kien.csv` và đã chuyển sang trạng thái `DA_XAC_MINH` sau khi người vận hành mở nguồn đối chiếu.
3. **Tin và góc nhìn tách bạch.** Phần phân tích luôn mở đầu bằng "💬 Góc nhìn của kênh".
4. **Doanh nghiệp:**
   - Chỉ viết khi có nguồn công khai.
   - Tin bất lợi về một doanh nghiệp phải có ≥ 2 nguồn hạng A–C và cho doanh nghiệp quyền phản hồi.
   - Không so sánh kiểu "công ty A tốt hơn B".
5. **Kỹ thuật, bệnh cá:**
   - Không nêu liều thuốc, hóa chất. Hướng người nuôi tới cán bộ thú y thủy sản.
   - Không quảng cáo "chữa bệnh", "tăng trọng thần kỳ".
6. **Giá cá tầm:**
   - Hiện không có bảng giá chính thức, nên kênh tự khảo sát **mỗi thứ Hai** (gọi ≥ 5 trại).
   - Công bố kèm số trại, cỡ cá, giá tại trại hay giá lẻ, ngày khảo sát.
7. **Số liệu tỉnh Lâm Đồng:** từ 2025 tỉnh gồm cả vùng biển. Không dùng tổng sản lượng thủy sản của tỉnh để nói về cá nước lạnh (dữ kiện F22).
8. **Thông điệp "nước 18–23°C":** chỉ đăng kèm ảnh nhiệt kế hoặc máy đo tại trại, có ngày giờ. Biến việc đo thành nội dung định kỳ ("Nhiệt độ nước sáng nay").

## 4. Doanh nghiệp anh nêu – tình trạng thông tin

| Doanh nghiệp | Tìm thấy nguồn công khai? | Việc cần làm |
|---|---|---|
| Thủy sản Trường Toản | Có (Báo Lâm Đồng, 07/2025: chủ trì chuỗi liên kết cá nước lạnh), nhưng có nguồn ghi "Trường Toàn" | Xác nhận tên pháp lý (dangkykinhdoanh.gov.vn) |
| Ngọc Mai Trang | Có (VAN: bể công nghệ cao, >200 tấn/năm), bài không ghi ngày | Hỏi trực tiếp doanh nghiệp để cập nhật số liệu |
| Đa Phú | **Không tìm thấy** liên quan cá tầm | Anh gửi tên đầy đủ, mã số thuế hoặc fanpage |
| Song Nhi | Chỉ thấy một nhà hàng cá tầm ở **Sa Pa** | Xác nhận có đúng đơn vị anh muốn nhắc tới |
| Thức Mai | **Không tìm thấy** | Anh gửi tên đầy đủ hoặc đường link |

Kênh **không viết về các doanh nghiệp chưa xác minh** cho đến khi có thông tin.

## 5. Hình ảnh và bản quyền

- **Ưu tiên 1:** ảnh và video tự chụp tại trại, chợ, quán ăn. Anh tải lên Google Drive; kênh dùng kèm ghi chú địa điểm.
- **Ảnh của báo:** không tải về đăng lại (vi phạm bản quyền). Thay vào đó **dán đường link bài báo**, Facebook tự hiện ảnh xem trước kèm tên báo. Đây là cách chia sẻ hợp lệ và vẫn ghi được góc nhìn của kênh.
- **Ảnh có giấy phép mở:** Wikimedia Commons (ghi tác giả và giấy phép), Pexels, Pixabay.
- **Thẻ số liệu:** tự thiết kế bằng Canva (nền xanh rêu, chữ trắng, logo kênh góc dưới).
- **Video series:** cảnh quay thật thay cho nền placeholder hiện tại. Giọng đọc tổng hợp phải ghi nguồn giọng và khai báo "nội dung AI".

## 6. Chuỗi video "Từ dòng suối lạnh đến bàn ăn" (8 tập, 15:00 thứ Tư và thứ Bảy)

Xem `video/kich_ban_series.md`. Dựng bằng bộ công cụ trong `../tri_tue_co_nhan`:

```bash
export TTCN_ROOT=$PWD/ca_tam_da_lat        # chạy ở thư mục DEV
python tri_tue_co_nhan/main.py content generate --quote-ids QK0001,QK0002
python tri_tue_co_nhan/main.py daily --resume <RUN_ID>
```

## 7. Chỉ số theo dõi tháng 1 (lấy mốc, chưa đặt cam kết)

| Chỉ số | Theo dõi | Ghi chú |
|---|---|---|
| Lượt tiếp cận trung bình/bài | Theo trụ cột, khung giờ | Mốc ban đầu cho tháng 2 |
| Tỉ lệ tương tác (tương tác/tiếp cận) | Theo định dạng | Status vs bài vs video |
| Người theo dõi mới | Tuần | |
| Bình luận có nội dung (hỏi giá, hỏi kỹ thuật) | Tuần | Dấu hiệu khách hàng thật |
| Tin nhắn hỏi mua cá | Tuần | Mục tiêu kinh doanh cuối cùng |

## 8. Quy trình vận hành

| Khi nào | Việc |
|---|---|
| Hằng ngày 05:30 | Lướt nguồn A–B; nếu có tin mới quan trọng thì thay bài 06:00 hoặc 11:00 |
| Thứ Hai | Khảo sát giá ≥ 5 trại → bài giá tuần |
| Chủ Nhật | Soạn và lên lịch bài tuần sau trong Meta Business Suite (Planner) |
| Cuối tháng | Xuất số liệu bài viết → `data/hieu_qua_bai_dang.csv` → `python scripts/phan_tich_thang.py --thang 2027-01` → chỉnh tỉ lệ và khung giờ trong `scripts/tao_lich_dang.py` → tạo lịch tháng 2 |

## 9. Rủi ro và cách xử lý

| Rủi ro | Cách xử lý |
|---|---|
| Đăng số liệu cũ/sai | Bắt buộc dòng Nguồn + ngày; người duyệt đối chiếu trước khi lên lịch |
| Viết sai về doanh nghiệp | Quy tắc mục 3.4; sai thì đính chính công khai trong 24 giờ |
| Vi phạm bản quyền ảnh | Mục 5; lưu nguồn ảnh |
| Nói quá về sức khỏe/kỹ thuật | Không dùng từ "chữa", "thần dược"; không nêu liều thuốc |
| Lặp nội dung, người đọc chán | Phân tích tháng; xoay vòng định dạng (thẻ số liệu, video, bình chọn) |
