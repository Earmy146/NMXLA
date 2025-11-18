#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IMAGE COLORIZATION MODULE
=========================
Tô màu ảnh xám bằng AI (DeOldify)
"""

import cv2
import os


class ImageColorization:
    """Tô màu ảnh xám bằng AI"""
    
    def __init__(self):
        self.colorizer = None
        self.deoldify_available = False
        
        try:
            import torch
            from deoldify import device
            from deoldify.device_id import DeviceId
            from deoldify.visualize import get_image_colorizer
            from pathlib import Path
            
            # Chọn device (CPU hoặc GPU)
            torch_device = torch.device(DeviceId.CPU)
            if torch.cuda.is_available():
                torch_device = torch.device(DeviceId.GPU_0)
            
            # Khởi tạo colorizer
            self.colorizer = get_image_colorizer(artistic=True)
            self.deoldify_available = True
            
        except ImportError:
            print("⚠️  DeOldify chưa được cài đặt. Chức năng tô màu AI không khả dụng.")
            print("   Cài đặt: pip install deoldify")
    
    def colorize_image(self, input_path, output_path, render_factor=35):
        """
        Tô màu ảnh xám bằng AI
        
        Args:
            input_path (str): Đường dẫn ảnh đầu vào (ảnh xám)
            output_path (str): Đường dẫn lưu kết quả
            render_factor (int): Độ chi tiết (10-40, càng cao càng chi tiết nhưng chậm hơn)
        
        Returns:
            tuple: (success: bool, message: str)
        """
        if not self.deoldify_available:
            return False, "DeOldify chưa được cài đặt"
        
        try:
            from pathlib import Path
            
            # Đọc ảnh
            image = cv2.imread(input_path)
            if image is None:
                return False, "Không thể đọc ảnh"
            
            # Chuyển sang grayscale nếu chưa phải
            if len(image.shape) == 3:
                gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                temp_gray_path = input_path.replace('.jpg', '_temp_gray.jpg')
                cv2.imwrite(temp_gray_path, gray)
                input_path = temp_gray_path
            
            # Tô màu bằng DeOldify
            input_path_obj = Path(input_path)
            result_dir = Path(os.path.dirname(output_path))
            
            # Tạo thư mục kết quả nếu chưa có
            os.makedirs(result_dir, exist_ok=True)
            
            # Thực hiện tô màu
            colorized_image = self.colorizer.get_transformed_image(
                path=input_path_obj,
                render_factor=render_factor,
                watermarked=False
            )
            
            # Lưu kết quả
            colorized_image.save(output_path)
            
            # Xóa file tạm nếu có
            if 'temp_gray' in input_path:
                os.remove(input_path)
            
            return True, f"Đã tô màu thành công: {output_path}"
            
        except Exception as e:
            return False, f"Lỗi khi tô màu: {str(e)}"
    
    def colorize_simple(self, input_path, output_path):
        """
        Tô màu đơn giản không dùng AI (dùng colormap)
        Phương án dự phòng khi không có DeOldify
        
        Args:
            input_path (str): Đường dẫn ảnh xám
            output_path (str): Đường dẫn lưu kết quả
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            # Đọc ảnh
            image = cv2.imread(input_path)
            if image is None:
                return False, "Không thể đọc ảnh"
            
            # Chuyển sang grayscale nếu cần
            if len(image.shape) == 3:
                gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            else:
                gray = image
            
            # Áp dụng colormap (giả lập tô màu)
            colorized = cv2.applyColorMap(gray, cv2.COLORMAP_JET)
            
            # Lưu kết quả
            cv2.imwrite(output_path, colorized)
            
            return True, f"Đã tô màu (colormap): {output_path}"
            
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def process_image(self, input_path, output_path, use_ai=True, render_factor=35):
        """
        Xử lý tô màu ảnh
        
        Args:
            input_path (str): Đường dẫn ảnh đầu vào
            output_path (str): Đường dẫn lưu kết quả
            use_ai (bool): Sử dụng AI (DeOldify) hay không
            render_factor (int): Độ chi tiết cho AI (10-40)
        
        Returns:
            tuple: (success: bool, message: str)
        """
        if use_ai and self.deoldify_available:
            return self.colorize_image(input_path, output_path, render_factor)
        else:
            return self.colorize_simple(input_path, output_path)


# Test module
if __name__ == "__main__":
    colorizer = ImageColorization()
    
    if colorizer.deoldify_available:
        print("✅ DeOldify đã sẵn sàng!")
    else:
        print("⚠️  DeOldify chưa có, sẽ dùng colormap thay thế")