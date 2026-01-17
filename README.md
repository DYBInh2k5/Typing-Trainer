# 🖐️📹 Typing Trainer - Luyện Gõ 10 Ngón với Camera

Ứng dụng luyện gõ 10 ngón bằng Python với giao diện đồ họa Tkinter và tính năng camera theo dõi tay.

![Typing Trainer Screenshot](image.png)

> Ứng dụng với giao diện trực quan, bàn phím ảo màu sắc và camera theo dõi tay

## ✨ Tính năng

- **📹 Camera theo dõi**: Xem tư thế tay và vị trí ngón tay khi gõ
- **Bàn phím ảo**: Hiển thị vị trí ngón tay với màu sắc khác nhau
- **3 cấp độ**: Cơ bản, Trung bình, Nâng cao
- **Thống kê real-time**: 
  - Tốc độ gõ (WPM - Words Per Minute)
  - Độ chính xác (%)
  - Thời gian thực hiện
- **Highlight văn bản**: 
  - Xanh: Ký tự đúng
  - Đỏ: Ký tự sai
  - Vàng: Ký tự hiện tại
- **Highlight bàn phím**: Ngón tay cần sử dụng sẽ được làm nổi bật

## 🚀 Cài đặt và chạy

### 1. Cài đặt thư viện cần thiết:
```bash
pip install opencv-python Pillow
```

### 2. Chạy ứng dụng:
```bash
python main.py
```

## 🎯 Cách sử dụng

1. **Bật camera**: Bấm nút "📹 Bật Camera" để theo dõi tay
2. **Chọn cấp độ**: Cơ bản → Trung bình → Nâng cao
3. **Bắt đầu gõ**: Bấm "Bắt đầu" hoặc click vào ô nhập liệu
4. **Theo dõi camera**: Kiểm tra tư thế tay trong khung camera
5. **Gõ theo văn bản** hiển thị ở trên
6. **Theo dõi thống kê** trong quá trình gõ
7. **Bấm "Làm lại"** để thử bài mới

## 📹 Tính năng Camera

- **Mirror effect**: Camera hiển thị như gương để dễ quan sát
- **Overlay text**: Hiển thị hướng dẫn trên camera
- **Real-time**: Cập nhật 30 FPS mượt mà
- **Tự động tắt**: Camera tự động tắt khi đóng ứng dụng
- **Kiểm tra tư thế**: Giúp bạn duy trì tư thế gõ đúng cách

## 🌈 Màu sắc ngón tay

- 🔴 **Đỏ**: Ngón út trái
- 🟠 **Cam**: Ngón áp út trái  
- 🟡 **Vàng**: Ngón giữa trái
- 🟢 **Xanh lá**: Ngón trỏ trái
- 🔵 **Xanh dương**: Ngón trỏ phải
- 🟣 **Tím**: Ngón giữa phải
- 🟤 **Nâu**: Ngón áp út phải
- ⚫ **Xám**: Ngón út phải

## 📚 Bài tập

### Cơ bản
- Luyện hàng home (asdf jkl;)
- Các ký tự cơ bản

### Trung bình  
- Từ và cụm từ tiếng Anh
- Câu ngắn thông dụng

### Nâng cao
- Câu dài về lập trình
- Thuật ngữ kỹ thuật

## 🛠️ Yêu cầu hệ thống

- Python 3.6+
- Webcam/Camera tích hợp hoặc USB
- Tkinter (có sẵn trong Python)
- OpenCV (opencv-python)
- Pillow (PIL)
- Windows/macOS/Linux

## 💡 Lưu ý Camera

- **Quyền truy cập**: Đảm bảo ứng dụng có quyền truy cập camera
- **Ánh sáng**: Sử dụng trong môi trường đủ sáng để camera hoạt động tốt
- **Vị trí**: Đặt camera ở góc nhìn tốt để quan sát được cả hai tay
- **Hiệu năng**: Camera có thể làm chậm máy yếu, có thể tắt nếu cần

## 📈 Mục tiêu luyện tập

- **Người mới**: 20-30 WPM
- **Trung bình**: 40-60 WPM  
- **Thành thạo**: 70+ WPM
- **Chuyên nghiệp**: 100+ WPM

Chúc bạn luyện tập hiệu quả! 💪

## 🔗 Git Repository

### Clone dự án:
```bash
git clone https://github.com/DYBInh2k5/Typing-Trainer.git
cd Typing-Trainer
```

### Cài đặt và chạy:
```bash
# Cài đặt dependencies
python install.py

# Hoặc cài thủ công
pip install -r requirements.txt

# Chạy ứng dụng
python main.py
```

## 🤝 Đóng góp

1. Fork dự án
2. Tạo branch mới (`git checkout -b feature/AmazingFeature`)
3. Commit thay đổi (`git commit -m 'Add some AmazingFeature'`)
4. Push lên branch (`git push origin feature/AmazingFeature`)
5. Tạo Pull Request

## 📄 License

Dự án này được phân phối dưới MIT License. Xem file `LICENSE` để biết thêm chi tiết.

## 👨‍💻 Tác giả

- **Typing Trainer Team** - *Initial work*

## 🙏 Cảm ơn

- OpenCV team cho thư viện computer vision
- Tkinter team cho GUI framework
- Cộng đồng Python vì sự hỗ trợ tuyệt vời