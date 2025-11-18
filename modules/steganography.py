"""
Giấu và trích xuất tin nhắn trong ảnh (Steganography)
"""
from PIL import Image
from stegano import lsb


class Steganography:
    """Class xử lý steganography"""
    
    @staticmethod
    def hide_message(image_path, message, output_path):
        """
        Giấu tin nhắn trong ảnh bằng thuật toán LSB
        
        Args:
            image_path (str): Đường dẫn ảnh gốc
            message (str): Tin nhắn cần giấu
            output_path (str): Đường dẫn ảnh đã giấu tin
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            original_image = Image.open(image_path)
            secret_image = lsb.hide(original_image, message)
            secret_image.save(output_path)
            
            return True, f"Đã giấu tin nhắn thành công vào: {output_path}"
        except Exception as e:
            return False, f"Lỗi khi giấu tin: {str(e)}"
    
    @staticmethod
    def reveal_message(image_path):
        """
        Trích xuất tin nhắn từ ảnh
        
        Args:
            image_path (str): Đường dẫn ảnh chứa tin nhắn
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            encoded_image = Image.open(image_path)
            message = lsb.reveal(encoded_image)
            
            if message:
                return True, message
            else:
                return False, "Không tìm thấy tin nhắn ẩn trong ảnh"
        except Exception as e:
            return False, f"Lỗi khi trích xuất tin: {str(e)}"
    
    @staticmethod
    def get_max_message_length(image_path):
        """
        Tính độ dài tối đa của tin nhắn có thể giấu
        
        Args:
            image_path (str): Đường dẫn ảnh
            
        Returns:
            int: Số ký tự tối đa
        """
        try:
            image = Image.open(image_path)
            width, height = image.size
            # LSB sử dụng 1 bit cho mỗi pixel
            # Mỗi ký tự ASCII cần 8 bits
            max_chars = (width * height * 3) // 8  # 3 channels (RGB)
            return max_chars
        except:
            return 0