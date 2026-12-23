# S02-B09 [Xuất sắc] Trang giới thiệu giải chạy Một Vòng Sân Trường

- Mức độ: Xuất sắc (EXCELLENT) · Thời gian dự kiến: 120 phút · Mức AI: phần chính AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi); phần mở rộng AI-2 kèm nhật ký
- Kiến thức: toàn bộ Session 01, tổng hợp trong một trang nhiều phần

Tệp phát: `S02_B09.zip`, giải nén rồi mở thư mục `S02_B09/bai_09` (link tải gắn trên LMS)

## 1. Bối cảnh

Liên chi đoàn khoa Công nghệ tổ chức giải chạy "Một Vòng Sân Trường" để gây quỹ mua sách cho thư viện ký túc xá. Năm ngoái thông tin của giải chỉ nằm trên một tấm áp phích dán ở sảnh: nhiều bạn chụp lại rồi hỏi nhau lệ phí từng cự ly, mười hai bạn tới sai giờ xuất phát, một đội tiếp sức nộp thiếu tiền vì đọc nhầm dòng. Năm nay ban tổ chức muốn có một trang để gửi vào nhóm lớp, mở bằng điện thoại đọc được hết, và nhờ bạn dựng.

Mục tiêu: dựng một trang HTML chuẩn nhiều phần từ bộ khung tối thiểu (tiêu đề ba cấp, đoạn văn, ảnh, hai loại danh sách, trích dẫn, hai liên kết, hai bảng); dựng đúng một bảng có đủ đầu bảng, thân bảng, chân bảng, có cả ô gộp hàng và ô gộp cột; tự kiểm bằng ba lớp.

## 2. Bạn nhận được

- `starter/index.html`: bộ khung tối thiểu.
- `starter/noi_dung.txt`: toàn bộ chữ của trang.
- `starter/images/ap-phich.png`: ảnh áp phích, ảnh gốc 400 x 240 px.
- `starter/nhat_ky.md`: mẫu nhật ký, chỉ dùng nếu làm phần mở rộng.
- `kiem_tra.py`; ảnh mẫu `mau/mau_390.png`, `mau/mau_1280.png`, `mau/so_do_o.png`. Thư mục `cong_cu` nằm cạnh thư mục `bai_09`, giữ nguyên.

## 3. Việc cần làm

Dựng trang chứa đủ nội dung của `noi_dung.txt`, không đổi câu chữ, theo đúng thứ tự trong tệp:

1. Tên giải là tiêu đề của cả trang. Ngay dưới là ảnh áp phích, hiện rộng 320 px, không méo, có chữ thay thế mô tả hình; rồi tới câu giới thiệu. Trong câu giới thiệu, chỉ cụm ghi ngày hạn đăng ký là điều không được bỏ sót.
2. Năm mục lớn: "Thông tin chung", "Cự ly và lệ phí", "Chuẩn bị", "Lời nhắn của ban tổ chức", "Đăng ký". Mục "Chuẩn bị" có hai mục con: "Cần mang theo", "Các bước đăng ký".
3. Mục "Thông tin chung": bảng thứ nhất bên dưới. Mỗi hàng có tên ở ô đầu; bảng này không có hàng tên cột.
4. Mục "Cự ly và lệ phí": bảng thứ hai bên dưới, đủ ba phần của bảng.
5. "Cần mang theo" là ba thứ không có thứ tự; "Các bước đăng ký" là ba việc phải làm lần lượt. Trong bước thứ hai, mã giải `MV26` cần dễ thấy khi đọc lướt, nhưng không phải lời cảnh báo.
6. Lời nhắn của trưởng ban tổ chức là câu chép nguyên văn từ thư mời: có một câu dẫn, rồi câu trích là một đoạn văn nằm trong phần trích dẫn.
7. Mục "Đăng ký" có hai liên kết, đều mở trang đích ở tab mới; chữ bấm và địa chỉ ghi trong `noi_dung.txt`.
8. Cuối trang: một đường kẻ ngang tách phần ghi chú, rồi câu ghi chú về thời tiết.

**Bảng thứ nhất (Thông tin chung).**

| | |
|---|---|
| Ngày chạy | Chủ nhật, ngày 27 tháng 12 |
| Giờ xuất phát | 6 giờ 30 |
| Nơi xuất phát | Cổng sân vận động của trường |

**Bảng thứ hai (Cự ly và lệ phí).**

| Cự ly | Hình thức | Lệ phí | Quà khi về đích |
|---|---|---|---|
| 2 km | Cá nhân | 20.000 đồng | Vòng tay của giải |
| 5 km | Cá nhân | 30.000 đồng | (chung ô với hàng trên) |
| Tiếp sức 4 km | Đội bốn người | 80.000 đồng mỗi đội | Cúp luân lưu cho đội về nhất |
| Cổ vũ | Không thu phí, không cần đăng ký (một ô rộng ba cột) | | |
| Toàn bộ lệ phí dùng để mua sách cho thư viện ký túc xá. (ghi chú, một ô rộng cả 4 cột) | | | |

- Hai cự ly cá nhân nhận cùng một món quà: chữ "Vòng tay của giải" chỉ viết một lần, trong một ô cao hai hàng.
- Người cổ vũ không có hình thức, lệ phí, quà: ba chỗ đó là một ô.
- Câu về việc dùng lệ phí là ghi chú của cả bảng, không phải một cự ly.

Quy định kỹ thuật: chỉ dùng kiến thức Session 01. Không CSS (kể cả thuộc tính `style`), không JavaScript, không biểu mẫu, không thẻ bố cục ngữ nghĩa, không `caption`, `scope`, `colgroup`, không thẻ và thuộc tính trình bày đã lỗi thời (`font`, `center`, `border`, `align`), không dùng `table` để xếp bố cục. Thụt lề 2 khoảng trắng; thẻ không rỗng nào cũng có thẻ đóng; một `h1`, cấp tiêu đề không nhảy bậc; ảnh có `alt`, `width`, `height`; liên kết mở tab mới viết đủ như đã học; tệp lưu bằng bảng mã UTF-8. Làm ngay trong `starter/index.html`.

**Phần mở rộng (tùy chọn, Mức AI: AI-2).** Ban tổ chức muốn thêm mục lớn "Câu hỏi thường gặp" đặt sau mục "Đăng ký", trước đường kẻ ngang cuối trang, gồm 2 đến 3 câu hỏi, mỗi câu hỏi là một mục con kèm một đoạn trả lời.

- Được nhờ một trợ lý AI viết phần mã của mục này. Bạn chịu trách nhiệm về kết quả: mục mới chỉ được dùng kiến thức Session 01 và theo quy ước mã của môn.
- Kiểm phần AI viết bằng cả ba lớp như mục 5, rồi điền `starter/nhat_ky.md` (thay các dấu `...`, không đổi tên tệp): ít nhất 3 dòng giữ - sửa - loại bỏ, trong đó ít nhất 1 dòng "Sửa" hoặc "Loại bỏ" nếu AI viết điều không hợp phạm vi của buổi. Cuối nhật ký ghi câu lệnh bạn đã gửi cho AI.
- Không làm phần mở rộng thì không cần điền và không cần nộp `nhat_ky.md`; không mất điểm phần chính.

## 4. Kết quả mong đợi

Trang mở ở chế độ thiết bị 390 px phải trông như ảnh dưới đây, kể cả tên trên tab. Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Bảng không có đường kẻ là đúng.

![Giao diện mẫu trang giải chạy ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất: tên giải |
| 2 | Ảnh áp phích, rộng 320 px |
| 3 | Câu giới thiệu, chỉ cụm ngày hạn in đậm |
| 4 | Mục lớn "Thông tin chung": bảng thứ nhất, tên ở ô đầu mỗi hàng in đậm |
| 5 | Mục lớn "Cự ly và lệ phí": bảng thứ hai, có ô gộp |
| 6 | Mục lớn "Chuẩn bị", mục con "Cần mang theo": ba dòng có chấm tròn |
| 7 | Mục con "Các bước đăng ký": ba việc được đánh số, mã giải in đậm |
| 8 | Mục lớn lời nhắn: câu dẫn rồi câu trích thụt vào |
| 9 | Mục lớn "Đăng ký": hai liên kết |
| 10 | Đường kẻ ngang |
| 11 | Câu ghi chú về thời tiết |

Cùng trang đó ở 1280 px:

![Giao diện mẫu trang giải chạy ở 1280 px](mau/mau_1280.png)

Sơ đồ ô của hai bảng (viền và nền vàng chỉ để nhìn ô; bài nộp không có viền):

![Sơ đồ ô của hai bảng](mau/so_do_o.png)

Ví dụ để tự soát:

| Điều cần soát | Kết quả đúng |
|---|---|
| Đọc riêng các tiêu đề | Giải chạy Một Vòng Sân Trường; Thông tin chung; Cự ly và lệ phí; Chuẩn bị (Cần mang theo, Các bước đăng ký); Lời nhắn của ban tổ chức; Đăng ký |
| Đếm cột hàng "5 km" | 3 ô viết trong hàng cộng 1 cột do ô quà ở hàng trên trải xuống là 4 cột |
| Đếm cột hàng "Cổ vũ" | 1 ô cộng 1 ô rộng ba cột là 4 cột |
| Bấm "Mở phiếu đăng ký" | Một tab mới mở ra, trang của giải còn ở tab cũ |

## 5. Tự kiểm trước khi nộp

Cách chạy script:

1. VS Code: File, Open Folder, mở thư mục `bai_09`.
2. Menu Terminal, New Terminal.
3. Gõ `python kiem_tra.py` rồi Enter. Windows báo không có lệnh `python` thì thử `py kiem_tra.py`; macOS thử `python3 kiem_tra.py`.

Tự kiểm ba lớp:

1. Script: sửa tới khi mọi mục đạt.
2. Trình kiểm W3C (`https://validator.w3.org/nu/`, chọn "file upload"): không lỗi và không cảnh báo. Bảng lệch số cột chỉ là cảnh báo, vẫn phải sửa.
3. Trình duyệt: F12, chế độ thiết bị 390 px: chữ đọc được, không bị thu nhỏ, ảnh hiện, không phải cuộn ngang; xem lại ở 1280 px.

Script không thay được lớp 2 và lớp 3: nó không biết trang trông thế nào, cũng không biết chữ thay thế bạn viết có mô tả đúng ảnh không. Giảng viên chấm thêm bằng một bộ kiểm riêng: ảnh đúng tỷ lệ, phạm vi của chỗ đánh dấu quan trọng và chỗ làm dễ thấy, địa chỉ đích đúng từng chữ, từng phần nằm đúng mục và đúng thứ tự, câu trích là đoạn văn trong phần trích dẫn.

Lỗi thường gặp: gộp hàng nhưng quên bớt ô; hàng Cổ vũ chỉ rộng hai cột; hàng ghi chú để trong thân bảng.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S02_B09` (ví dụ `CNTT1_IT104_S02_B09`). Gốc kho là nội dung thư mục `starter` sau khi làm: `index.html`, thư mục `images` (có `ap-phich.png`), và `nhat_ky.md` nếu có làm phần mở rộng. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
