"""
Chuyển ảnh thành phác họa bút chì
"""
import cv2


class PencilSketch:
    """Class tạo hiệu ứng phác họa"""
    
    @staticmethod
    def create_sketch(image, blur_value=5):
        """
        Tạo hiệu ứng phác họa bút chì đen trắng
        
        Args:
            image: Ảnh đầu vào (BGR)
            blur_value: Độ mờ (3, 5, 7, ...) - số lẻ
            
        Returns:
            numpy.ndarray: Ảnh phác họa
        """
        # Chuyển sang grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Làm mờ
        blur = cv2.GaussianBlur(gray, (blur_value, blur_value), 0)
        
        # Phát hiện cạnh
        edges = cv2.Canny(blur, 60, 100)
        
        # Đảo màu để có nét vẽ đen trên nền trắng
        sketch = cv2.bitwise_not(edges)
        
        return sketch
    
    @staticmethod
    def create_colored_sketch(image):
        """
        Tạo phác họa có màu
        
        Args:
            image: Ảnh đầu vào (BGR)
            
        Returns:
            numpy.ndarray: Ảnh phác họa có màu
        """
        # Tạo phác họa đen trắng
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blur, 60, 100)
        
        # Chuyển edges thành BGR
        edges_colored = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        
        # Kết hợp với ảnh gốc
        result = cv2.addWeighted(image, 0.7, edges_colored, 0.3, 0)
        
        return result
    
    @staticmethod
    def create_detailed_sketch(image):
        """
        Tạo phác họa chi tiết hơn
        
        Args:
            image: Ảnh đầu vào (BGR)
            
        Returns:
            numpy.ndarray: Ảnh phác họa chi tiết
        """
        # Chuyển sang grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Đảo màu
        inverted = cv2.bitwise_not(gray)
        
        # Làm mờ ảnh đảo
        blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
        
        # Đảo lại và chia
        inverted_blurred = cv2.bitwise_not(blurred)
        sketch = cv2.divide(gray, inverted_blurred, scale=256.0)
        
        return sketch