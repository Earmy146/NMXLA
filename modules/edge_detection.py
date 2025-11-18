"""
Phát hiện cạnh - 7 thuật toán khác nhau
"""
import cv2
import numpy as np


class EdgeDetection:
    """Class chứa các thuật toán phát hiện cạnh"""
    
    @staticmethod
    def canny(image, threshold1=50, threshold2=150):
        """
        Thuật toán Canny Edge Detection
        
        Args:
            image: Ảnh đầu vào
            threshold1: Ngưỡng thấp
            threshold2: Ngưỡng cao
        """
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
        edges = cv2.Canny(gray, threshold1, threshold2)
        return edges
    
    @staticmethod
    def sobel(image):
        """Thuật toán Sobel"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
        sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=5)
        sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=5)
        magnitude = np.hypot(sobel_x, sobel_y)
        magnitude = (255 * magnitude / np.max(magnitude)).astype(np.uint8)
        return magnitude
    
    @staticmethod
    def laplacian(image):
        """Thuật toán Laplacian"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)
        laplacian = np.uint8(np.abs(laplacian))
        return laplacian
    
    @staticmethod
    def prewitt(image):
        """Thuật toán Prewitt"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
        prewitt_x = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])
        prewitt_y = np.array([[1, 1, 1], [0, 0, 0], [-1, -1, -1]])
        
        prewitt_x_edges = cv2.filter2D(gray, cv2.CV_64F, prewitt_x)
        prewitt_y_edges = cv2.filter2D(gray, cv2.CV_64F, prewitt_y)
        magnitude = np.sqrt(prewitt_x_edges**2 + prewitt_y_edges**2)
        magnitude = (255 * magnitude / np.max(magnitude)).astype(np.uint8)
        return magnitude
    
    @staticmethod
    def roberts(image):
        """Thuật toán Roberts Cross"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
        roberts_kernel = np.array([[-1, 0], [0, -1]])
        roberts_edges = cv2.filter2D(gray, cv2.CV_64F, roberts_kernel)
        roberts_edges = np.uint8(np.abs(roberts_edges))
        return roberts_edges
    
    @staticmethod
    def kirsch(image):
        """Thuật toán Kirsch"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
        kirsch_kernel = np.array([[3, 5, 3], [0, 0, 0], [-3, -5, -3]])
        kirsch_edges = cv2.filter2D(gray, cv2.CV_64F, kirsch_kernel)
        kirsch_edges = np.uint8(np.abs(kirsch_edges))
        return kirsch_edges
    
    @staticmethod
    def robinson(image):
        """Thuật toán Robinson"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if len(image.shape) == 3 else image
        robinson_kernel = np.array([[1, 0, -1], [2, 0, -2], [1, 0, -1]])
        robinson_edges = cv2.filter2D(gray, cv2.CV_64F, robinson_kernel)
        robinson_edges = np.uint8(np.abs(robinson_edges))
        return robinson_edges
    
    @classmethod
    def get_all_methods(cls):
        """
        Trả về danh sách tất cả thuật toán
        
        Returns:
            dict: Dictionary với key là số thứ tự, value là tuple (tên, hàm)
        """
        return {
            '1': ('Canny', cls.canny),
            '2': ('Sobel', cls.sobel),
            '3': ('Laplacian', cls.laplacian),
            '4': ('Prewitt', cls.prewitt),
            '5': ('Roberts', cls.roberts),
            '6': ('Kirsch', cls.kirsch),
            '7': ('Robinson', cls.robinson),
        }