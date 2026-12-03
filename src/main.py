
import csv
from pathlib import Path


def doc_du_lieu():
    """Đọc dữ liệu sinh viên từ file CSV."""
    duong_dan = Path(__file__).resolve().parent.parent / "data" / "sinhvien.csv"

    with open(duong_dan, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        sinh_vien = list(reader)

    return sinh_vien
def tinh_diem_trung_binh(diem_python, diem_csdl):
    """Tính điểm trung bình của sinh viên."""
    return (diem_python + diem_csdl) / 2


def xep_loai(diem_trung_binh):
    """Xếp loại học lực theo điểm trung bình."""
    if diem_trung_binh >= 8.0:
        return "Giỏi"
    elif diem_trung_binh >= 6.5:
        return "Khá"
    elif diem_trung_binh >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"
def hien_thi_sinh_vien(sinh_vien):
    """Hiển thị thông tin và điểm của sinh viên."""
    print("\n========== DANH SACH SINH VIEN ==========")
    print(f"{'Ma SV':<10}{'Ho ten':<20}{'Python':<10}{'CSDL':<10}{'Diem TB':<10}{'Xep loai'}")
    print("-" * 75)

    for sv in sinh_vien:
        diem_python = float(sv["diem_python"])
        diem_csdl = float(sv["diem_cSDL"])

        diem_tb = tinh_diem_trung_binh(diem_python, diem_csdl)
        loai = xep_loai(diem_tb)

        print(
            f"{sv['ma_sv']:<10}"
            f"{sv['ho_ten']:<20}"
            f"{diem_python:<10.1f}"
            f"{diem_csdl:<10.1f}"
            f"{diem_tb:<10.2f}"
            f"{loai}"
        )


def sinh_vien_cao_nhat(sinh_vien):
    """Tìm sinh viên có điểm trung bình cao nhất."""
    sv_cao_nhat = max(
        sinh_vien,
        key=lambda sv: tinh_diem_trung_binh(
            float(sv["diem_python"]),
            float(sv["diem_cSDL"])
        )
    )

    diem_tb = tinh_diem_trung_binh(
        float(sv_cao_nhat["diem_python"]),
        float(sv_cao_nhat["diem_cSDL"])
    )

    print("\n========== SINH VIEN DIEM CAO NHAT ==========")
    print("Ma sinh vien:", sv_cao_nhat["ma_sv"])
    print("Ho ten:", sv_cao_nhat["ho_ten"])
    print("Diem trung binh:", f"{diem_tb:.2f}")
def ghi_bao_cao(sinh_vien):
    """Ghi báo cáo kết quả vào file baocao.txt."""

    sv_cao_nhat = max(
        sinh_vien,
        key=lambda sv: tinh_diem_trung_binh(
            float(sv["diem_python"]),
            float(sv["diem_cSDL"])
        )
    )

    diem_tb = tinh_diem_trung_binh(
        float(sv_cao_nhat["diem_python"]),
        float(sv_cao_nhat["diem_cSDL"])
    )

    duong_dan = Path(__file__).resolve().parent.parent / "result" / "baocao.txt"

    with open(duong_dan, "w", encoding="utf-8") as file:
        file.write("===== BAO CAO QUAN LY DIEM =====\n")
        file.write(f"Tong so sinh vien: {len(sinh_vien)}\n")
        file.write(f"Diem trung binh cao nhat: {diem_tb:.2f}\n")
        file.write(f"Ma sinh vien: {sv_cao_nhat['ma_sv']}\n")
        file.write(f"Ho ten: {sv_cao_nhat['ho_ten']}\n")
        file.write(f"Xep loai: {xep_loai(diem_tb)}\n")

    print("\nDa ghi bao cao vao result/baocao.txt")

def main():
    """Chương trình chính."""
    try:
        sinh_vien = doc_du_lieu()

        if not sinh_vien:
            print("Danh sach sinh vien rong!")
            return

        # Kiểm tra và chuyển đổi điểm
        for sv in sinh_vien:
            diem_python = float(sv["diem_python"])
            diem_csdl = float(sv["diem_cSDL"])

            if not (0 <= diem_python <= 10 and 0 <= diem_csdl <= 10):
                raise ValueError("Diem phai nam trong khoang 0 den 10!")

        hien_thi_sinh_vien(sinh_vien)
        sinh_vien_cao_nhat(sinh_vien)
        ghi_bao_cao(sinh_vien)


    except FileNotFoundError:
        print("Loi: Khong tim thay file sinhvien.csv!")

    except (ValueError, KeyError) as e:
        print("Loi du lieu:", e)


if __name__ == "__main__":
    main()



