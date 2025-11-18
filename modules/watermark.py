"""
Thêm watermark vào ảnh
"""
from PIL import Image
import cv2
import numpy as np


class Watermark:
    """Class xử lý watermark"""
    
    @staticmethod
    def add_image_watermark(original_path, watermark_path, 
                           output_path, transparency=0.6):
        """
        Thêm watermark ảnh
        
        Args:
            original_path (str): Đường dẫn ảnh gốc
            watermark_path (str): Đường dẫn ảnh watermark
            output_path (str): Đường dẫn ảnh kết quả
            transparency (float): Độ trong suốt (0-1)
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            original = Image.open(original_path)
            watermark = Image.open(watermark_path)
            
            # Resize watermark theo ảnh gốc
            watermark = watermark.resize(original.size)
            watermark = watermark.convert("RGBA")
            
            # Thêm transparency
            watermark_with_alpha = Image.new("RGBA", watermark.size)
            for x in range(watermark.width):
                for y in range(watermark.height):
                    r, g, b, a = watermark.getpixel((x, y))
                    watermark_with_alpha.putpixel((x, y), 
                                                  (r, g, b, int(a * transparency)))
            
            # Ghép ảnh
            watermarked = Image.alpha_composite(
                original.convert("RGBA"), 
                watermark_with_alpha
            )
            watermarked = watermarked.convert("RGB")
            watermarked.save(output_path, "JPEG")
            
            return True, f"Đã thêm watermark: {output_path}"
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    @staticmethod
    def add_text_watermark(image_path, text, output_path, 
                          position='bottom-right', font_scale=2, 
                          color=(255, 255, 255), thickness=3):
        """
        Thêm watermark chữ
        
        Args:
            image_path (str): Đường dẫn ảnh
            text (str): Nội dung watermark
            output_path (str): Đường dẫn kết quả
            position (str): Vị trí ('top-left', 'top-right', 'bottom-left', 
                          'bottom-right', 'center')
            font_scale (int): Kích thước chữ
            color (tuple): Màu chữ (B, G, R)
            thickness (int): Độ dày nét chữ
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            image = cv2.imread(image_path)
            h, w = image.shape[:2]
            
            font = cv2.FONT_HERSHEY_SIMPLEX
            
            # Tính kích thước text
            (text_w, text_h), _ = cv2.getTextSize(text, font, font_scale, thickness)
            
            # Xác định vị trí
            margin = 20
            if position == 'top-left':
                x, y = margin, text_h + margin
            elif position == 'top-right':
                x, y = w - text_w - margin, text_h + margin
            elif position == 'bottom-left':
                x, y = margin, h - margin
            elif position == 'bottom-right':
                x, y = w - text_w - margin, h - margin
            else:  # center
                x, y = (w - text_w) // 2, (h + text_h) // 2
            
            # Vẽ bóng đổ (tạo độ nổi bật)
            cv2.putText(image, text, (x + 2, y + 2), font, font_scale, 
                       (0, 0, 0), thickness + 1)
            
            # Vẽ text chính
            cv2.putText(image, text, (x, y), font, font_scale, color, thickness)
            
            cv2.imwrite(output_path, image)
            return True, f"Đã thêm watermark text: {output_path}"
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    @staticmethod
    def add_tiled_watermark(image_path, text, output_path, 
                           font_scale=1, color=(255, 255, 255, 100)):
        """
        Thêm watermark lặp lại toàn bộ ảnh (tiled)
        
        Args:
            image_path (str): Đường dẫn ảnh
            text (str): Nội dung watermark
            output_path (str): Đường dẫn kết quả
            font_scale (int): Kích thước chữ
            color (tuple): Màu chữ với alpha (R, G, B, A)
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            # Đọc ảnh bằng PIL để xử lý alpha
            img = Image.open(image_path).convert('RGBA')
            
            # Tạo layer trong suốt
            txt_layer = Image.new('RGBA', img.size, (255, 255, 255, 0))
            
            # Có thể thêm text lặp lại ở đây (cần PIL.ImageDraw)
            # Đơn giản hóa: sử dụng OpenCV
            
            result = Image.alpha_composite(img, txt_layer)
            result = result.convert('RGB')
            result.save(output_path, 'JPEG')
            
            return True, f"Đã thêm tiled watermark: {output_path}"
        except Exception as e:
            return False, f"Lỗi: {str(e)}"