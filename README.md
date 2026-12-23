# Image Processing

Công cụ xử lý ảnh chạy hoàn toàn trên máy (Windows), không cần upload ảnh lên web.

> Đây là **repo trưng bày**: chỉ có mô tả và một phần code tiêu biểu. Mã nguồn đầy đủ nằm ở repo riêng tư.

## Tính năng chính

- Chỉnh sửa cơ bản: cắt, xoay, lật, đổi kích thước, thêm chữ.
- Chuyển định dạng và giảm dung lượng ảnh.
- Tìm ảnh trùng: trùng tuyệt đối, và cùng nội dung nhưng khác kích thước hoặc chất lượng nén.
- Xử lý hàng loạt, ghép và tách ảnh, xóa nền.

## Công nghệ

Python, FastAPI, Pillow, OpenCV, NumPy, SciPy; giao diện HTML/CSS/JavaScript; đóng gói bằng pywebview.

## Case khó: ảnh đơn sắc bị báo trùng

Perceptual hash cố ý bỏ qua độ sáng và màu tuyệt đối, nên với ảnh gần như một màu, các ảnh khác hẳn nhau vẫn có thể cho hash giống nhau.

Cách xử lý trong app: đo độ lệch chuẩn độ sáng để nhận ra ảnh "ít thông tin". Nếu chỉ một trong hai ảnh thuộc loại này thì bỏ cặp đó. Nếu cả hai đều thuộc loại này thì so thêm màu trung bình.

## Phần code trích

| File | Nội dung |
|---|---|
| `showcase/hashing.py` | pHash, dHash, aHash, biến thể lật/xoay, khoảng cách Hamming |
| `showcase/classify.py` | Chấm độ tin cậy từ ba khoảng cách, gom nhóm bằng union-find |
| `showcase/demo.py` | So hai ảnh bằng dòng lệnh (bản rút gọn, không gồm bước lọc ảnh đơn sắc) |

```bash
pip install pillow numpy scipy pytest
python -m showcase.demo a.jpg b.jpg
python -m pytest
```

Thiết kế phần tìm ảnh trùng có tham khảo cách làm của Perception, imagededup và Czkawka.

## Cách làm

Dự án được phát triển với hỗ trợ của AI. Tôi phụ trách yêu cầu, kiểm thử và quyết định thiết kế.
