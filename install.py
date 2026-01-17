#!/usr/bin/env python3
"""
Script tự động cài đặt các thư viện cần thiết cho Typing Trainer
"""

import subprocess
import sys
import os

def install_package(package):
    """Cài đặt package bằng pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ Đã cài đặt {package}")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ Lỗi khi cài đặt {package}")
        return False

def check_camera():
    """Kiểm tra camera có hoạt động không"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✅ Camera hoạt động bình thường")
            cap.release()
            return True
        else:
            print("⚠️ Không thể truy cập camera")
            return False
    except ImportError:
        print("⚠️ OpenCV chưa được cài đặt")
        return False

def main():
    print("🖐️📹 TYPING TRAINER - SETUP")
    print("=" * 40)
    
    # Danh sách packages cần cài
    packages = [
        "opencv-python",
        "Pillow"
    ]
    
    print("Đang cài đặt các thư viện cần thiết...")
    
    success_count = 0
    for package in packages:
        if install_package(package):
            success_count += 1
    
    print(f"\n📊 Kết quả: {success_count}/{len(packages)} packages đã cài đặt thành công")
    
    if success_count == len(packages):
        print("\n🎉 Cài đặt hoàn tất!")
        print("\nKiểm tra camera...")
        check_camera()
        print("\n🚀 Bạn có thể chạy ứng dụng bằng lệnh:")
        print("   python main.py")
    else:
        print("\n❌ Có lỗi trong quá trình cài đặt")
        print("Vui lòng cài đặt thủ công:")
        for package in packages:
            print(f"   pip install {package}")

if __name__ == "__main__":
    main()