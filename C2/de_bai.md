## C2. Nhãn tiện ích và ba bước đặt phòng của homestay

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `flex-wrap`, `flex-direction`, `gap` (Lesson 02)

**Bối cảnh.** Homestay Mây Ngàn liệt kê chín tiện ích và ba bước đặt phòng. Hiện cả hai danh sách đều là cột dài có dấu chấm đầu dòng. Chủ nhà muốn chín tiện ích thành các nhãn nhỏ nằm theo hàng, hết chỗ thì tự xuống dòng; ba bước đặt phòng vẫn xếp dọc nhưng cách nhau thoáng hơn. Khoảng cách phải đặt ở hộp cha, không đặt lề cho từng nhãn.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C2, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css`:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.amenities` | Hộp linh hoạt, các nhãn nằm theo hàng, tự xuống dòng; khoảng cách giữa hai nhãn 0.5rem, cả ngang lẫn dọc; bỏ vùng đệm trái và dấu đầu dòng |
| `.booking-steps` | Hộp linh hoạt, các bước xếp thành cột; khoảng cách giữa hai bước 1rem; bỏ vùng đệm trái và dấu đầu dòng |

Tệp phát: `C2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở 390 px: chín nhãn nằm trên 4 dòng (3, 2, 3, 1 nhãn), mọi khoảng giữa hai nhãn là 8 px; ở 1280 px chín nhãn nằm trên một dòng. Ba bước cách nhau 16 px ở cả hai bề rộng.

**Tự kiểm.** Trong thư mục `C2`, chạy `python kiem_tra.py`.
