"""Tạo lịch đăng bài 30 ngày cho fanpage Cá Tầm Đà Lạt – 4 khung giờ/ngày: 06:00, 11:00, 15:00, 19:00.

Phân bổ theo thứ tự ưu tiên của chủ kênh:
  1 – Thị trường thủy sản (giá, cung cầu, doanh nghiệp, thức ăn, con giống)   ~ 36%
  2 – Nhập khẩu cá tầm Trung Quốc, luật & quy trình                          ~ 14%
  3 – Văn hóa ẩm thực, du lịch Đà Lạt                                          ~ 31%
  4 – Thông tin quan trọng khác: kỹ thuật nuôi, phòng bệnh, giá trị Đà Lạt    ~ 19%

Chạy: python scripts/tao_lich_dang.py [--bat-dau 2026-12-21] [--so-ngay 30]
"""
from __future__ import annotations

import argparse
import csv
from datetime import date, timedelta
from itertools import cycle
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THU = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ Nhật"]

P1_BAN_TIN = cycle([
    "Điểm tin thủy sản sáng: 1 con số xuất khẩu + 1 biến động giá (VASEP, Hải quan)",
    "Giá cá tra/tôm nguyên liệu tuần này và lý do (VASEP, báo ngành)",
    "Nguồn cung – nhu cầu cá nước lạnh trước Tết (khảo sát trại + báo Lâm Đồng)",
    "Thức ăn thủy sản: giá nguyên liệu, xu hướng (báo ngành, VASEP)",
    "Con giống cá tầm: nguồn gốc, giá giống, kiểm dịch (Cục TS&KN, báo ngành)",
    "Doanh nghiệp cá nước lạnh: tin hoạt động mới (chỉ khi có nguồn công khai)",
    "Thị trường thế giới: giá trứng cá tầm/caviar, cung cầu (FAO GLOBEFISH)",
])
P1_TONG_HOP = cycle([
    "Giá cá tầm tại trại tuần này – khảo sát của kênh (ghi rõ số trại, cỡ cá, ngày)",
    "Top mặt hàng thủy sản xuất khẩu chủ lực của Việt Nam và con số mới nhất",
    "Vì sao giá cá tầm chênh lệch giữa các vùng và các kênh bán",
    "Tổng kết thị trường tuần: 3 điều người nuôi cần biết",
])
P2 = cycle([
    "Cục TS&KN rà soát cơ sở nuôi cá tầm: người nuôi cần chuẩn bị gì",
    "Cá tầm nhập khẩu hợp pháp cần giấy tờ gì: CITES, kiểm dịch, hải quan",
    "Bài học Lào Cai: cá tầm Trung Quốc đội lốt hàng Việt và tem truy xuất nguồn gốc",
    "Sổ theo dõi nuôi loài CITES: ghi gì, ai kiểm tra",
    "Cá nhập giá rẻ ảnh hưởng thế nào đến giá trại trong nước – góc nhìn của kênh",
    "Cách người tiêu dùng nhận biết cá tầm có nguồn gốc rõ ràng",
])
P3 = cycle([
    "Chưa ăn cá tầm, chuyến Đà Lạt chưa trọn vị – kịch bản trải nghiệm",
    "Lẩu cá tầm ngày se lạnh: vì sao hợp khí hậu Đà Lạt",
    "Cá tầm chiên sả ớt, gỏi, nướng: thực đơn cho nhóm bạn",
    "Lịch trình 1 ngày Đà Lạt có bữa cá tầm",
    "Từ trại cá đến bàn ăn: khách du lịch tham quan trại cá nước lạnh",
    "Câu chuyện người nuôi cá nước lạnh ở Đà Lạt (phỏng vấn thật)",
    "Mẹo chọn cá tầm tươi khi đi chợ Đà Lạt",
    "Món cá tầm cho bữa cơm gia đình cuối tuần",
])
P4_KY_THUAT = cycle([
    "Vì sao nước lạnh Đà Lạt hợp với cá tầm (nhiệt độ, oxy) – kèm số đo thực tế",
    "Chọn con giống: 5 điều cần kiểm tra",
    "Nước nuôi: các chỉ số cần đo mỗi ngày",
    "Nấm thủy mi: dấu hiệu sớm và cách phòng",
    "Mật độ nuôi và oxy: con số tham khảo từ FAO",
    "Cho ăn theo nhiệt độ nước",
    "Vận chuyển cá giống: giảm xây xát, giảm hao hụt",
    "Hành trình cá tầm đến Việt Nam từ 2005",
])
STATUS = {
    1: cycle(["Bình chọn: Giá cá tầm ở chợ nơi bạn sống hôm nay là bao nhiêu?",
              "Trích 1 con số thị trường đáng chú ý trong tuần + hỏi ý kiến",
              "Bạn nghĩ giá cá tầm dịp Tết năm nay sẽ tăng hay giảm?"]),
    2: cycle(["Bạn có phân biệt được cá tầm nuôi trong nước và cá nhập không? Kể chúng tôi nghe",
              "1 câu về giấy tờ nguồn gốc người mua nên hỏi người bán"]),
    3: cycle(["Câu hỏi tương tác: Bạn thích ăn cá tầm theo món nào?",
              "Câu đố: Cá tầm có lịch sử tiến hóa từ thời khủng long – đúng hay sai?",
              "Ảnh trại cá/nhiệt kế sáng nay + 1 câu ngắn"]),
}
VIDEO = cycle([f"Video series tập {i}" for i in range(1, 9)])

SPECIAL = {
    date(2026, 12, 24): "Đêm Noel – gợi ý lẩu cá tầm cho du khách Đà Lạt",
    date(2026, 12, 31): "Tất niên dương lịch – mâm cơm có cá tầm",
    date(2027, 1, 1): "Năm mới 2027 – lời chúc + tổng kết thị trường 2026",
}
FIELDS = ["ngay", "thu", "gio", "tru_cot", "uu_tien", "dinh_dang", "chu_de", "nguon_can_co", "hinh_anh", "trang_thai"]
PILLAR = {1: "Thị trường", 2: "Nhập khẩu & pháp lý", 3: "Ẩm thực – du lịch", 4: "Kỹ thuật & giá trị Đà Lạt"}
SOURCE_HINT = {1: "A/B (VASEP, Hải quan, Bộ NN&MT) hoặc X (khảo sát của kênh)", 2: "A (văn bản pháp luật, Cục TS&KN)",
               3: "Trải nghiệm thật / C; không dùng số liệu từ trang D", 4: "A/B (FAO, Viện NTTS I) + số đo tại trại"}
IMAGE_HINT = {1: "Thẻ số liệu tự thiết kế (Canva) hoặc đường link bài báo (Facebook tự lấy ảnh xem trước)",
              2: "Ảnh chụp trang đầu văn bản pháp luật (không có thông tin cá nhân) hoặc link bài báo",
              3: "Ảnh tự chụp / ảnh trên Google Drive của chủ kênh",
              4: "Ảnh trại cá, nhiệt kế, bể nuôi (Drive) hoặc video series"}


def plan_day(d: date) -> list[dict]:
    wd = d.weekday()
    rows = []

    def add(gio, p, fmt, topic):
        rows.append({"ngay": d.isoformat(), "thu": THU[wd], "gio": gio, "tru_cot": PILLAR[p], "uu_tien": p,
                     "dinh_dang": fmt, "chu_de": topic, "nguon_can_co": SOURCE_HINT[p],
                     "hinh_anh": IMAGE_HINT[p], "trang_thai": "CAN_VIET"})

    # 06:00 – luôn là thị trường (ưu tiên 1)
    if wd in (0, 3):
        add("06:00", 1, "Bài ngắn (80–150 chữ)", next(P1_TONG_HOP))
    else:
        add("06:00", 1, "Status bản tin (1–3 câu)", next(P1_BAN_TIN))
    # 11:00 – pháp lý (T2, T4, T6) / kỹ thuật (T3, T5, T7, CN)
    if wd in (0, 2, 4):
        add("11:00", 2, "Bài ngắn (80–150 chữ) + góc nhìn", next(P2))
    else:
        add("11:00", 4, "Bài kiến thức (80–150 chữ)", next(P4_KY_THUAT))
    # 15:00 – video series (T4, T7) / status tương tác
    if wd in (2, 5):
        add("15:00", 4, "Video ngắn 9:16 (Reels/Shorts)", next(VIDEO))
    else:
        p15 = {0: 1, 3: 1, 4: 2}.get(wd, 3)
        add("15:00", p15, "Status tương tác", next(STATUS[p15]))
    # 19:00 – giờ vàng: ẩm thực – du lịch; thứ Năm là góc nhìn thị trường
    if d in SPECIAL:
        add("19:00", 3, "Bài ngắn + ảnh", SPECIAL[d])
    elif wd == 3:
        add("19:00", 1, "Góc nhìn của kênh (phân tích 100–180 chữ)", "Phân tích: " + next(P1_TONG_HOP))
    else:
        add("19:00", 3, "Bài ngắn + ảnh", next(P3))
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bat-dau", default="2026-12-21")
    ap.add_argument("--so-ngay", type=int, default=30)
    ap.add_argument("--ra", default=str(ROOT / "data" / "lich_dang_30_ngay.csv"))
    args = ap.parse_args()
    start = date.fromisoformat(args.bat_dau)
    rows = [r for i in range(args.so_ngay) for r in plan_day(start + timedelta(days=i))]
    # tuần đầu đã có bản nháp trong bai_viet/tuan_01.md
    for r in rows:
        if date.fromisoformat(r["ngay"]) < start + timedelta(days=7):
            r["trang_thai"] = "CO_BAN_NHAP (bai_viet/tuan_01.md)"
    with open(args.ra, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    from collections import Counter
    c = Counter(r["uu_tien"] for r in rows)
    print(f"Đã tạo {len(rows)} khung đăng ({args.so_ngay} ngày) -> {args.ra}")
    for p in sorted(c):
        print(f"  Ưu tiên {p} – {PILLAR[p]}: {c[p]} bài ({c[p] / len(rows):.0%})")


if __name__ == "__main__":
    main()
