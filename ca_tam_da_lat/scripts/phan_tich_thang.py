"""Phân tích hiệu quả 1 tháng đăng bài và đề xuất kế hoạch tháng sau.

Đầu vào: data/hieu_qua_bai_dang.csv – SỐ LIỆU THẬT xuất từ Meta Business Suite (Thông tin chi tiết > Nội dung > Xuất),
chép vào các cột: ngay (YYYY-MM-DD), gio (HH:MM), luot_tiep_can, luot_tuong_tac, binh_luan, chia_se, click_link.
Script ghép với data/lich_dang_30_ngay.csv để biết trụ cột/định dạng của từng bài.

Chạy: python scripts/phan_tich_thang.py [--thang 2027-01]
Không có số liệu thật thì script dừng – không tự tạo số liệu.
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["ngay", "gio", "luot_tiep_can", "luot_tuong_tac", "binh_luan", "chia_se", "click_link"]


def num(v) -> float:
    try:
        return float(str(v).replace(",", "").replace(".", "") or 0)
    except ValueError:
        return 0.0


def load(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def summarize(rows: list[dict], key: str) -> list[tuple[str, int, float, float]]:
    groups = defaultdict(list)
    for r in rows:
        groups[r.get(key) or "chưa rõ"].append(r)
    out = []
    for k, rs in groups.items():
        reach = sum(num(r["luot_tiep_can"]) for r in rs)
        eng = sum(num(r["luot_tuong_tac"]) for r in rs)
        out.append((k, len(rs), reach / len(rs), (eng / reach * 100) if reach else 0.0))
    return sorted(out, key=lambda x: -x[3])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--thang", default="")
    ap.add_argument("--hieu-qua", default=str(ROOT / "data" / "hieu_qua_bai_dang.csv"))
    ap.add_argument("--lich", default=str(ROOT / "data" / "lich_dang_30_ngay.csv"))
    args = ap.parse_args()
    perf = [r for r in load(Path(args.hieu_qua)) if r.get("ngay", "").startswith(args.thang)
            and num(r.get("luot_tiep_can")) > 0]
    if not perf:
        sys.exit("Chưa có số liệu hiệu quả thật trong data/hieu_qua_bai_dang.csv – xuất từ Meta Business Suite rồi chạy lại.")
    plan = {(r["ngay"], r["gio"]): r for r in load(Path(args.lich))}
    rows = []
    for r in perf:
        p = plan.get((r["ngay"], r["gio"][:5]), {})
        rows.append({**r, "tru_cot": p.get("tru_cot", "ngoài lịch"), "dinh_dang": p.get("dinh_dang", "chưa rõ"),
                     "chu_de": p.get("chu_de", "")})
    lines = [f"# Phân tích hiệu quả {args.thang or 'toàn bộ'} – Cá Tầm Đà Lạt", "",
             f"Số bài có số liệu: {len(rows)} / {len(plan)} bài trong lịch", "",
             "Tỉ lệ tương tác = lượt tương tác / lượt tiếp cận.", ""]
    best = {}
    for key, label in (("tru_cot", "Trụ cột nội dung"), ("gio", "Khung giờ"), ("dinh_dang", "Định dạng")):
        res = summarize(rows, key)
        best[key] = res
        lines += [f"## Theo {label.lower()}", "", "| Nhóm | Số bài | Tiếp cận TB | Tỉ lệ tương tác |", "|---|---|---|---|"]
        lines += [f"| {k} | {n} | {r:,.0f} | {e:.2f}% |" for k, n, r, e in res]
        lines.append("")
    top = sorted(rows, key=lambda r: -num(r["luot_tuong_tac"]))[:5]
    lines += ["## 5 bài nổi bật", ""] + [f"- {r['ngay']} {r['gio']} · {r['tru_cot']} · {r['chu_de'][:70]} – "
                                          f"{num(r['luot_tuong_tac']):,.0f} tương tác" for r in top]
    lines += ["", "## Đề xuất cho tháng sau (tự động – người vận hành quyết định)", ""]
    if best["gio"]:
        lines.append(f"- Khung giờ tương tác tốt nhất: **{best['gio'][0][0]}**; kém nhất: **{best['gio'][-1][0]}**. "
                     "Cân nhắc dời bài quan trọng (thị trường, pháp lý) vào khung tốt nhất.")
    if best["tru_cot"]:
        lines.append(f"- Trụ cột tương tác cao nhất: **{best['tru_cot'][0][0]}** – tăng 10–15% số bài nếu vẫn đủ nguồn tin chính thống.")
        lines.append(f"- Trụ cột thấp nhất: **{best['tru_cot'][-1][0]}** – đổi cách kể (video, thẻ số liệu, câu hỏi) trước khi giảm số bài.")
    if best["dinh_dang"]:
        lines.append(f"- Định dạng hiệu quả nhất: **{best['dinh_dang'][0][0]}**.")
    lines.append("- Giữ nguyên nguyên tắc: không đăng số liệu không có nguồn, kể cả khi bài đó dễ lan truyền.")
    out = ROOT / "bao_cao" / f"phan_tich_{args.thang or 'tong'}.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Đã ghi {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
