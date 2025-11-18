"""
Xử lý đọc/ghi và thao tác cơ bản với ảnh
"""
import cv2
import numpy as np
from PIL import Image
import os
from config.settings import SUPPORTED_FORMATS, MAX_IMAGE_SIZE


class ImageHandler:
    """Class xử lý ảnh"""
    
    @staticmethod
    def load_image(image_path):
        """
        Đọc ảnh từ đường dẫn
        
        Args:
            image_path: Đường dẫn đến file ảnh
            
        Returns:
            numpy.ndarray: Ảnh đã đọc (BGR format)
            
        Raises:
            FileNotFoundError: Nếu file không tồn tại
            ValueError: Nếu định dạng không hỗ trợ hoặc không đọc được ảnh
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Không tìm thấy file: {image_path}")
        
        ext = os.path.splitext(image_path)[1].lower()
        if ext not in SUPPORTED_FORMATS:
            raise ValueError(f"Định dạng không hỗ trợ: {ext}")
        
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError("Không thể đọc ảnh")
        
        return image
    
    @staticmethod
    def save_image(image, output_path):
        """
        Lưu ảnh ra file
        
        Args:
            image: Ảnh cần lưu (numpy array)
            output_path: Đường dẫn file đầu ra
            
        Returns:
            str: Đường dẫn file đã lưu
        """
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        cv2.imwrite(output_path, image)
        return output_path
    
    @staticmethod
    def resize_if_needed(image, max_size=MAX_IMAGE_SIZE):
        """
        Resize ảnh nếu vượt quá kích thước cho phép
        
        Args:
            image: Ảnh cần resize
            max_size: Tuple (width, height) kích thước tối đa
            
        Returns:
            numpy.ndarray: Ảnh đã resize (nếu cần)
        """
        h, w = image.shape[:2]
        if h > max_size[1] or w > max_size[0]:
            scale = min(max_size[0] / w, max_size[1] / h)
            new_w = int(w * scale)
            new_h = int(h * scale)
            image = cv2.resize(image, (new_w, new_h))
        return image
    
    @staticmethod
    def display_image(image, title="Image"):
        """
        Hiển thị ảnh trong cửa sổ
        
        Args:
            image: Ảnh cần hiển thị
            title: Tiêu đề cửa sổ
        """
        cv2.imshow(title, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
    @staticmethod
    def get_image_info(image):
        """
        Lấy thông tin cơ bản của ảnh
        
        Args:
            image: Ảnh cần lấy thông tin
            
        Returns:
            dict: Dictionary chứa thông tin ảnh
        """
        h, w = image.shape[:2]
        channels = image.shape[2] if len(image.shape) == 3 else 1
        
        return {
            'width': w,
            'height': h,
            'channels': channels,
            'size': (w, h),
            'dtype': image.dtype
        }