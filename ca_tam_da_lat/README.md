# Cá Tầm Đà Lạt – bộ vận hành fanpage và chuỗi video

| Tệp / thư mục | Nội dung |
|---|---|
| `KE_HOACH_KENH.md` | Định vị, 4 trụ cột, lịch 06:00–11:00–15:00–19:00, quy tắc nguồn, hình ảnh, KPI, quy trình, rủi ro |
| `data/lich_dang_30_ngay.csv` | 120 khung đăng 21/12/2026 – 19/01/2027 (mở bằng Excel/Google Sheets) |
| `bai_viet/tuan_01.md` | 28 bản nháp tuần đầu, có nguồn và gợi ý ảnh |
| `data/du_kien.csv` | Ngân hàng dữ kiện: mỗi con số kèm nguồn, ngày, trạng thái xác minh |
| `data/nguon_tin.csv` | Danh mục nguồn tin xếp hạng A–D, X |
| `video/kich_ban_series.md`, `data/quotes.csv` | 8 tập video "Từ dòng suối lạnh đến bàn ăn" |
| `scripts/tao_lich_dang.py` | Tạo lại lịch (đổi ngày bắt đầu, tỉ lệ) |
| `scripts/phan_tich_thang.py` | Phân tích số liệu thật sau 1 tháng → đề xuất tháng sau |

## Lệnh thường dùng (chạy ở thư mục `DEV`)

```bash
python ca_tam_da_lat/scripts/tao_lich_dang.py --bat-dau 2027-01-20      # lịch tháng tiếp theo
python ca_tam_da_lat/scripts/phan_tich_thang.py --thang 2027-01          # sau khi nhập số liệu thật

# Dựng video (dùng chung bộ công cụ tri_tue_co_nhan)
export TTCN_ROOT=$PWD/ca_tam_da_lat
python tri_tue_co_nhan/main.py content generate --quote-ids QK0002,QK0003
python tri_tue_co_nhan/main.py voice set --run-id <RUN_ID> --profiles nu_tram_am,nu_tram_am --providers piper,piper
python tri_tue_co_nhan/main.py daily --resume <RUN_ID>
```

## Đăng bài

Hệ thống **không có quyền đăng lên fanpage** và không tự đăng. Người vận hành duyệt bản nháp và lên lịch trong
Meta Business Suite → Planner (lên lịch cả tuần vào Chủ Nhật). Số liệu trong bài phải được đối chiếu với nguồn
trước khi lên lịch.
