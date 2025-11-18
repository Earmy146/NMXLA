"""
Bộ lọc ảnh - 14 hiệu ứng khác nhau
"""
import cv2
import numpy as np


class ImageFilters:
    """Class chứa các bộ lọc ảnh"""
    
    @staticmethod
    def apply_grayscale(image):
        """Chuyển sang ảnh xám"""
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    @staticmethod
    def apply_blur(image, kernel_size=15):
        """Làm mờ ảnh với Gaussian Blur"""
        return cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)
    
    @staticmethod
    def apply_sharpen(image):
        """Làm sắc nét ảnh"""
        kernel = np.array([[-1, -1, -1],
                          [-1, 9, -1],
                          [-1, -1, -1]])
        return cv2.filter2D(image, -1, kernel)
    
    @staticmethod
    def apply_edge_detection(image):
        """Phát hiện cạnh đơn giản với Canny"""
        return cv2.Canny(image, 100, 200)
    
    @staticmethod
    def apply_invert_colors(image):
        """Đảo màu ảnh"""
        return cv2.bitwise_not(image)
    
    @staticmethod
    def apply_cartoonize(image):
        """Hiệu ứng hoạt hình"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, 
                                      cv2.THRESH_BINARY, 9, 9)
        color = cv2.bilateralFilter(image, 9, 300, 300)
        return cv2.bitwise_and(color, color, mask=edges)
    
    @staticmethod
    def apply_pixelate(image, scale=10):
        """Hiệu ứng pixel hóa"""
        h, w = image.shape[:2]
        small = cv2.resize(image, (w // scale, h // scale), interpolation=cv2.INTER_LINEAR)
        return cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)
    
    @staticmethod
    def apply_thermal_vision(image):
        """Hiệu ứng nhiệt kế"""
        h, w, _ = image.shape
        thermal_image = np.zeros((h, w, 3), dtype=np.uint8)
        thermal_image[:, :, 0] = 255
        thermal_image[:, :, 1] = ((image[:, :, 1] + image[:, :, 2]) / 2).astype(np.uint8)
        thermal_image[:, :, 2] = image[:, :, 0]
        return thermal_image
    
    @staticmethod
    def apply_vintage(image):
        """Hiệu ứng cổ điển"""
        return cv2.applyColorMap(image, cv2.COLORMAP_PINK)
    
    @staticmethod
    def apply_watercolor(image):
        """Hiệu ứng màu nước"""
        kernel = np.array([[-1, -1, -1],
                          [-1, 8, -1],
                          [-1, -1, -1]], dtype=np.float32)
        return cv2.filter2D(image, -1, kernel)
    
    @staticmethod
    def apply_cinematic(image):
        """Hiệu ứng điện ảnh"""
        color_corrected = cv2.applyColorMap(image, cv2.COLORMAP_WINTER)
        return cv2.addWeighted(image, 0.7, color_corrected, 0.3, 0)
    
    @staticmethod
    def apply_pencil_sketch(image):
        """Hiệu ứng phác họa bút chì"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        gray_inv = cv2.bitwise_not(gray)
        comic = cv2.adaptiveThreshold(gray_inv, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                      cv2.THRESH_BINARY, 9, 9)
        return cv2.cvtColor(comic, cv2.COLOR_GRAY2BGR)
    
    @staticmethod
    def apply_lomo(image):
        """Hiệu ứng Lomo"""
        return cv2.applyColorMap(image, cv2.COLORMAP_SUMMER)
    
    @staticmethod
    def apply_rainbow(image):
        """Hiệu ứng cầu vồng"""
        h, w, _ = image.shape
        rainbow = np.zeros((h, w, 3), dtype=np.uint8)
        rainbow[:, :, 0] = 255
        rainbow[:, :, 1] = (np.sin(np.linspace(0, 2 * np.pi, w)) * 255).astype(np.uint8)
        rainbow[:, :, 2] = (np.cos(np.linspace(0, 2 * np.pi, w)) * 255).astype(np.uint8)
        return cv2.addWeighted(image, 0.7, rainbow, 0.3, 0)
    
    @classmethod
    def get_all_filters(cls):
        """
        Trả về danh sách tất cả bộ lọc
        
        Returns:
            dict: Dictionary với key là số thứ tự, value là tuple (tên, hàm)
        """
        return {
            '1': ('Grayscale - Ảnh xám', cls.apply_grayscale),
            '2': ('Blur - Làm mờ', cls.apply_blur),
            '3': ('Sharpen - Làm sắc nét', cls.apply_sharpen),
            '4': ('Edge Detection - Phát hiện cạnh', cls.apply_edge_detection),
            '5': ('Invert Colors - Đảo màu', cls.apply_invert_colors),
            '6': ('Cartoonize - Hoạt hình', cls.apply_cartoonize),
            '7': ('Pixelate - Pixel hóa', cls.apply_pixelate),
            '8': ('Thermal Vision - Nhiệt kế', cls.apply_thermal_vision),
            '9': ('Vintage - Cổ điển', cls.apply_vintage),
            '10': ('Watercolor - Màu nước', cls.apply_watercolor),
            '11': ('Cinematic - Điện ảnh', cls.apply_cinematic),
            '12': ('Pencil Sketch - Phác họa', cls.apply_pencil_sketch),
            '13': ('Lomo Effect', cls.apply_lomo),
            '14': ('Rainbow - Cầu vồng', cls.apply_rainbow),
        }