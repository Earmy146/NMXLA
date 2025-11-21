# 🎨 Image Processing Toolkit

Công cụ xử lý ảnh chuyên nghiệp với 6 chức năng chính và 28+ thuật toán khác nhau.

## 📋 Mục lục

- [Tính năng](#tính-năng)
- [Cấu trúc project](#cấu-trúc-project)
- [Cài đặt](#cài-đặt)
- [Sử dụng](#sử-dụng)
- [Chi tiết chức năng](#chi-tiết-chức-năng)

## ✨ Tính năng

### 1. 🎨 Bộ lọc ảnh (14 hiệu ứng)
- Grayscale - Ảnh xám
- Blur - Làm mờ
- Sharpen - Làm sắc nét
- Edge Detection - Phát hiện cạnh
- Invert Colors - Đảo màu
- Cartoonize - Hoạt hình
- Pixelate - Pixel hóa
- Thermal Vision - Nhiệt kế
- Vintage - Cổ điển
- Watercolor - Màu nước
- Cinematic - Điện ảnh
- Pencil Sketch - Phác họa
- Lomo Effect
- Rainbow - Cầu vồng

### 2. 🔍 Phát hiện cạnh (7 thuật toán)
- Canny
- Sobel
- Laplacian
- Prewitt
- Roberts
- Kirsch
- Robinson

### 3. 📦 Nén và chuyển đổi ảnh
- Nén ảnh với chất lượng tùy chỉnh (0-100)
- Chuyển đổi định dạng (JPEG, PNG)
- Resize ảnh
- Xem tỷ lệ nén

### 4. 🖊️ Phác họa bút chì
- Phác họa đen trắng
- Phác họa có màu
- Phác họa chi tiết

### 5. 🔐 Steganography (Giấu tin)
- Giấu tin nhắn trong ảnh bằng thuật toán LSB
- Trích xuất tin nhắn từ ảnh
- Kiểm tra độ dài tối đa

### 6. 💧 Watermark
- Thêm watermark ảnh với độ trong suốt
- Thêm watermark chữ (5 vị trí)

## 📁 Cấu trúc project

```
image_processing_project/
│
├── main.py                          # File chính chạy ứng dụng
├── requirements.txt                 # Các thư viện cần cài đặt
├── README.md                        # Hướng dẫn sử dụng
│
├── config/
│   ├── __init__.py
│   └── settings.py                  # Cấu hình chung
│
├── modules/
│   ├── __init__.py
│   ├── filters.py                   # 14 bộ lọc ảnh
│   ├── edge_detection.py            # 7 thuật toán phát hiện cạnh
│   ├── compression.py               # Nén và chuyển đổi ảnh
│   ├── steganography.py             # Giấu tin nhắn trong ảnh
│   ├── sketch.py                    # Chuyển ảnh thành phác họa
│   └── watermark.py                 # Thêm watermark
│
├── utils/
│   ├── __init__.py
│   ├── image_handler.py             # Xử lý đọc/ghi ảnh
│   └── validators.py                # Kiểm tra đầu vào
│
├── uploads/                         # Thư mục lưu ảnh upload
└── outputs/                         # Thư mục lưu kết quả
```

## 🚀 Cài đặt

### Yêu cầu hệ thống
- Python 3.12x trở lên
- pip

### Bước 1: Clone hoặc tải project

### Bước 2: Tạo thư mục cho các module

```bash
# Tạo các thư mục cần thiết
mkdir -p config modules utils uploads outputs

# Tạo file __init__.py
touch config/__init__.py
touch modules/__init__.py
touch utils/__init__.py
```

### Bước 3: Cài đặt thư viện

```bash
pip install -r requirements.txt
```

Hoặc cài đặt thủ công:

```bash
pip install opencv-python==4.8.1.78
pip install numpy==1.24.3
pip install Pillow==10.1.0
pip install matplotlib==3.7.2
pip install stegano==0.11.3
```

### Bước 4: Chạy ứng dụng

```bash
python main.py
```

## 📖 Sử dụng

### Khởi động ứng dụng

```bash
python main.py
```

Bạn sẽ thấy menu chính:

```
╔════════════════ MENU CHÍNH ════════════════╗
║                                            ║
║  1. 🎨 Bộ lọc ảnh (14 hiệu ứng)           ║
║  2. 🔍 Phát hiện cạnh (7 thuật toán)      ║
║  3. 📦 Nén và chuyển đổi ảnh              ║
║  4. 🖊️  Phác họa bút chì                   ║
║  5. 🔐 Giấu tin trong ảnh (Steganography) ║
║  6. 💧 Thêm watermark                      ║
║  7. ❌ Thoát chương trình                  ║
║                                            ║
╚════════════════════════════════════════════╝
```

### Ví dụ sử dụng

#### 1. Áp dụng bộ lọc
```
Chọn: 1
Nhập đường dẫn ảnh: ./sample.jpg
Chọn bộ lọc: 6 (Cartoonize)
```

#### 2. Phát hiện cạnh
```
Chọn: 2
Nhập đường dẫn ảnh: ./sample.jpg
Chọn thuật toán: 1 (Canny)
```

#### 3. Nén ảnh
```
Chọn: 3
Đường dẫn ảnh đầu vào: ./sample.jpg
Chất lượng (0-100): 80
Định dạng (JPEG/PNG): JPEG
Resize? (y/n): n
```

#### 4. Giấu tin nhắn
```
Chọn: 5
Chọn chức năng: 1
Đường dẫn ảnh gốc: ./sample.jpg
Tin nhắn cần giấu: Hello World!
```

#### 5. Thêm watermark chữ
```
Chọn: 6
Chọn loại: 2
Đường dẫn ảnh gốc: ./sample.jpg
Nội dung watermark: © 2024
Vị trí: bottom-right
```

## 🔧 Chi tiết chức năng

### Bộ lọc ảnh

**Grayscale**: Chuyển ảnh màu thành ảnh xám

**Blur**: Làm mờ ảnh bằng Gaussian Blur

**Sharpen**: Tăng độ sắc nét của ảnh

**Cartoonize**: Tạo hiệu ứng hoạt hình với bilateral filter

**Pixelate**: Tạo hiệu ứng pixel hóa

**Thermal Vision**: Mô phỏng camera nhiệt

**Vintage**: Hiệu ứng ảnh cổ điển

**Cinematic**: Hiệu ứng điện ảnh

### Phát hiện cạnh

Tất cả thuật toán đều hoạt động với ảnh grayscale và trả về ảnh cạnh đen trắng.

**Canny**: Thuật toán phát hiện cạnh tốt nhất, sử dụng gradient và non-maximum suppression

**Sobel**: Sử dụng convolution với Sobel kernels

**Laplacian**: Sử dụng second derivative

**Prewitt, Roberts, Kirsch, Robinson**: Các thuật toán khác với kernels đặc biệt

### Steganography

Sử dụng thuật toán **LSB (Least Significant Bit)** để giấu tin nhắn trong các bit ít quan trọng nhất của pixel.

**Lưu ý**: 
- Chỉ hoạt động với ảnh PNG để giữ nguyên thông tin
- Độ dài tin nhắn tối đa phụ thuộc vào kích thước ảnh

### Watermark

**Watermark ảnh**: Ghép ảnh watermark với độ trong suốt tùy chỉnh

**Watermark chữ**: Thêm text với 5 vị trí:
- top-left
- top-right
- bottom-left
- bottom-right
- center

## 📝 Ghi chú

- Tất cả kết quả sẽ được lưu trong thư mục `outputs/`
- Định dạng ảnh hỗ trợ: JPG, JPEG, PNG, BMP, TIFF
- Kích thước ảnh tối đa: 4000x4000 pixels

## 🐛 Xử lý lỗi

Nếu gặp lỗi khi import module:
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

Hoặc chạy với:
```bash
python -m main
```

## 📄 License

MIT License

## 👨‍💻 Tác giả

Dự án mẫu về xử lý ảnh với Python

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Hãy tạo pull request hoặc issue nếu bạn có ý tưởng cải thiện.
