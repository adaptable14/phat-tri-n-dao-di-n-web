"""Bài C2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C2")
k.bo_khung(tieu_de="Homestay Mây Ngàn")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s10()
k.nhom("Nhãn tiện ích")
k.hop_linh_hoat(".amenities", "Danh sách tiện ích là hộp linh hoạt, có đúng chín nhãn", con="li", so_con=9)
k.hop_huong_dong(".amenities", "Nhãn xếp theo hàng ngang và tự xuống dòng khi hết chỗ (flex-wrap: wrap, hoặc flex-flow)", huong="row", dong="wrap")
k.kiem_gap_s09(".amenities", "Khoảng cách giữa các nhãn là 0.5rem, cả ngang lẫn dọc (gap)", hang="0.5rem", cot="0.5rem")
k.danh_sach_dat_lai(".amenities", "Danh sách tiện ích bỏ vùng đệm trái và dấu đầu dòng")
k.khong_le_giua_con(".amenities", "Nhãn không dùng lề để tạo khoảng cách")
k.nhom("Ba bước đặt phòng")
k.hop_linh_hoat(".booking-steps", "Danh sách các bước là hộp linh hoạt, có đúng ba mục", con="li", so_con=3)
k.hop_huong_dong(".booking-steps", "Các bước xếp thành cột dọc (flex-direction: column)", huong="column")
k.kiem_gap_s09(".booking-steps", "Khoảng cách giữa hai bước là 1rem (gap)", hang="1rem")
k.danh_sach_dat_lai(".booking-steps", "Danh sách các bước bỏ vùng đệm trái và dấu đầu dòng")
k.khong_le_giua_con(".booking-steps", "Các bước không dùng lề để tạo khoảng cách")
k.ket_luan()
