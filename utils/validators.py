"""
Kiểm tra và validate dữ liệu đầu vào
"""
import os
from config.settings import SUPPORTED_FORMATS


class Validator:
    """Class validation cho các đầu vào"""
    
    @staticmethod
    def validate_image_path(path):
        """
        Kiểm tra đường dẫn ảnh hợp lệ
        
        Args:
            path: Đường dẫn cần kiểm tra
            
        Returns:
            tuple: (bool, str) - (hợp lệ?, thông báo)
        """
        if not os.path.exists(path):
            return False, "File không tồn tại"
        
        ext = os.path.splitext(path)[1].lower()
        if ext not in SUPPORTED_FORMATS:
            return False, f"Định dạng không hỗ trợ. Chỉ hỗ trợ: {', '.join(SUPPORTED_FORMATS)}"
        
        return True, "OK"
    
    @staticmethod
    def validate_quality(quality):
        """
        Kiểm tra chất lượng nén (0-100)
        
        Args:
            quality: Giá trị chất lượng
            
        Returns:
            tuple: (bool, int|str) - (hợp lệ?, giá trị đã parse hoặc thông báo lỗi)
        """
        try:
            q = int(quality)
            if 0 <= q <= 100:
                return True, q
            return False, "Chất lượng phải từ 0-100"
        except:
            return False, "Chất lượng phải là số"
    
    @staticmethod
    def validate_dimensions(width, height):
        """
        Kiểm tra kích thước hợp lệ
        
        Args:
            width: Chiều rộng
            height: Chiều cao
            
        Returns:
            tuple: (bool, tuple|str) - (hợp lệ?, (width, height) hoặc thông báo lỗi)
        """
        try:
            w = int(width)
            h = int(height)
            if w > 0 and h > 0:
                return True, (w, h)
            return False, "Kích thước phải lớn hơn 0"
        except:
            return False, "Kích thước phải là số"
    
    @staticmethod
    def validate_transparency(value):
        """
        Kiểm tra độ trong suốt (0-1)
        
        Args:
            value: Giá trị độ trong suốt
            
        Returns:
            tuple: (bool, float|str) - (hợp lệ?, giá trị hoặc thông báo lỗi)
        """
        try:
            v = float(value)
            if 0 <= v <= 1:
                return True, v
            return False, "Độ trong suốt phải từ 0-1"
        except:
            return False, "Độ trong suốt phải là số"
    
    @staticmethod
    def validate_position(position):
        """
        Kiểm tra vị trí watermark
        
        Args:
            position: Chuỗi vị trí
            
        Returns:
            tuple: (bool, str) - (hợp lệ?, vị trí hoặc thông báo lỗi)
        """
        valid_positions = ['top-left', 'top-right', 'bottom-left', 'bottom-right', 'center']
        pos = position.lower()
        
        if pos in valid_positions:
            return True, pos
        
        return False, f"Vị trí phải là một trong: {', '.join(valid_positions)}"