#!/usr/bin/env python3
"""Kiểm lời đọc của một kịch bản Xôi và bản lời thu của nó.

  kiem_loi.py dem TEP            đếm tiếng, tìm cụm dài quá ngưỡng giữa hai dấu ngắt
  kiem_loi.py so KICH_BAN LOI_THU   so chữ và thứ tự giữa kịch bản và bản lời thu

TEP là kịch bản (.md) hoặc bản lời thu (.txt hay .tsv, mỗi dòng: mã<TAB>vai<TAB>lời).
Mã thoát 0 là đạt, 1 là có lỗi. Chỉ dùng thư viện chuẩn.

Quy ước đếm, bản 1:
- Một tiếng là một cụm chữ cách nhau bằng khoảng trắng, sau khi bỏ dấu câu.
- Bảng PHAT_AM ghi những chữ viết liền mà đọc thành nhiều tiếng.
- Chữ có chữ số bị báo lỗi: lời đọc viết số bằng chữ.
- Dấu ngắt: . , ? ! ; … và hết lượt lời. Dấu hai chấm không tính là dấu ngắt.
"""
import re
import sys
import unicodedata

QUY_UOC = "ban 1"
PHAT_AM = {"tivi": 2}
NGUONG = 12
DAU_NGAT = ".,?!;…"
KY_HIEU_CONG_CU = re.compile(r"<#\d+(?:\.\d+)?#>")
NHAN_VAI = re.compile(r"^([A-ZÀ-ỸĐ][^:.,!?\[\]]{0,24}):\s+(.*)$")


def chuan(s):
    return unicodedata.normalize("NFC", s)


def luot_tu_kich_ban(duong_dan):
    """Trả về danh sách (dòng nguồn, vai, lời). Vai None là lời kể."""
    luot, trong_loi, da_co_tieu_de = [], False, False
    dong = [chuan(d.rstrip("\n")) for d in open(duong_dan, encoding="utf-8")]
    da_co_tieu_de = any(d.strip().lower().startswith("## kịch bản") for d in dong)
    for so, d in enumerate(dong, 1):
        t = d.strip()
        if not trong_loi:
            if da_co_tieu_de:
                trong_loi = t.lower().startswith("## kịch bản")
                continue
            if t.startswith("[HÌNH") or t.startswith("[SFX"):
                trong_loi = True
            else:
                continue
        if t == "---" or t.startswith("## "):
            break
        if not t or t.startswith("["):
            continue
        m = NHAN_VAI.match(t)
        if m:
            luot.append((so, m.group(1).strip(), m.group(2)))
        else:
            luot.append((so, None, t))
    return luot


def luot_tu_loi_thu(duong_dan):
    """Trả về danh sách (mã, vai, lời). Dòng lời nằm trọn trong ngoặc đơn bị bỏ và báo."""
    luot, bo = [], []
    for d in open(duong_dan, encoding="utf-8"):
        d = chuan(d.rstrip("\n"))
        if d.startswith("## "):
            break
        if not d.strip() or d.startswith("#"):
            continue
        o = d.split("\t")
        if len(o) < 3:
            bo.append(d)
            continue
        loi = KY_HIEU_CONG_CU.sub(" ", o[2]).strip()
        if loi.startswith("(") and loi.endswith(")"):
            bo.append(d)
            continue
        luot.append((o[0], o[1], loi))
    return luot, bo


def doc(duong_dan):
    if duong_dan.endswith(".md"):
        return luot_tu_kich_ban(duong_dan), []
    return luot_tu_loi_thu(duong_dan)


def tu(loi):
    """Danh sách chữ đã bỏ dấu câu, giữ dấu thanh và chữ hoa thường."""
    sach = re.sub(r"[^\w\s-]", " ", loi, flags=re.UNICODE)
    return [c for c in sach.split() if c != "-"]


def so_tieng(cac_tu):
    return sum(PHAT_AM.get(c.lower(), 1) for c in cac_tu)


def cum(loi):
    return [c.strip() for c in re.split("[" + re.escape(DAU_NGAT) + "]+", loi) if c.strip()]


def lenh_dem(duong_dan):
    luot, bo = doc(duong_dan)
    tong, loi_tim_thay = 0, 0
    for ma, vai, loi in luot:
        cac_tu = tu(loi)
        tong += so_tieng(cac_tu)
        for c in cac_tu:
            if any(k.isdigit() for k in c):
                print(f"CHỮ SỐ  {ma}  {c!r}: lời đọc viết số bằng chữ")
                loi_tim_thay += 1
        for c in cum(loi):
            n = so_tieng(tu(c))
            if n > NGUONG:
                print(f"DÀI {n:2d}  {ma}  {vai or 'lời kể'}  {c}")
                loi_tim_thay += 1
    vai = sorted({v or "lời kể" for _, v, _ in luot})
    print(f"Quy ước đếm: {QUY_UOC}. Lượt lời: {len(luot)}. Tổng: {tong} tiếng. Vai: {', '.join(vai)}")
    for d in bo:
        print(f"BỎ QUA (không đếm): {d}")
    print("ĐẠT" if not loi_tim_thay else f"CÓ {loi_tim_thay} LỖI")
    return 1 if loi_tim_thay else 0


def lenh_so(kich_ban, loi_thu):
    a, _ = doc(kich_ban)
    b, bo = doc(loi_thu)
    ta = [c for _, _, loi in a for c in tu(loi)]
    tb = [c for _, _, loi in b for c in tu(loi)]
    for d in bo:
        print(f"BỎ QUA trong bản lời thu (không so): {d}")
    n = min(len(ta), len(tb))
    khac = next((i for i in range(n) if ta[i] != tb[i]), None)
    if khac is None and len(ta) == len(tb):
        print(f"ĐẠT: {len(ta)} chữ trùng nhau, đúng thứ tự.")
        print("Phép này không kiểm vai và không kiểm nghĩa của chỗ đổi dấu: soát hai thứ đó bằng mắt.")
        return 0
    i = n if khac is None else khac
    print(f"KHÁC ở chữ thứ {i + 1}: kịch bản có {len(ta)} chữ, bản lời thu có {len(tb)} chữ.")
    print("  kịch bản   :", " ".join(ta[max(0, i - 6): i + 7]))
    print("  bản lời thu:", " ".join(tb[max(0, i - 6): i + 7]))
    return 1


def main(argv):
    if len(argv) == 3 and argv[1] == "dem":
        return lenh_dem(argv[2])
    if len(argv) == 4 and argv[1] == "so":
        return lenh_so(argv[2], argv[3])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
