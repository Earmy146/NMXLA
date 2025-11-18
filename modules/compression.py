"""
Nén và chuyển đổi định dạng ảnh
"""
from PIL import Image
import os


class ImageCompression:
    """Class xử lý nén và chuyển đổi ảnh"""
    
    @staticmethod
    def compress_image(input_path, output_path, quality=85, 
                      resize=None, output_format='JPEG'):
        """
        Nén và chuyển đổi ảnh
        
        Args:
            input_path (str): Đường dẫn ảnh đầu vào
            output_path (str): Đường dẫn ảnh đầu ra
            quality (int): Chất lượng (0-100)
            resize (tuple): Tuple (width, height) hoặc None
            output_format (str): 'JPEG' hoặc 'PNG'
            
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            image = Image.open(input_path)
            
            # Resize nếu cần
            if resize:
                image = image.resize(resize, Image.LANCZOS)
            
            # Chuyển đổi định dạng
            if output_format.upper() == 'PNG':
                # PNG hỗ trợ transparency
                if image.mode != 'RGBA':
                    image = image.convert('RGBA')
                image.save(output_path, format='PNG', optimize=True)
            else:
                # JPEG không hỗ trợ transparency
                if image.mode == 'RGBA':
                    image = image.convert('RGB')
                image.save(output_path, format='JPEG', 
                          optimize=True, quality=quality)
            
            # Tính kích thước file
            original_size = os.path.getsize(input_path) / 1024  # KB
            compressed_size = os.path.getsize(output_path) / 1024  # KB
            ratio = (1 - compressed_size / original_size) * 100
            
            message = f"""Đã nén thành công!
Kích thước gốc: {original_size:.2f} KB
Kích thước mới: {compressed_size:.2f} KB
Tỷ lệ nén: {ratio:.1f}%
Lưu tại: {output_path}"""
            
            return True, message
            
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    @staticmethod
    def batch_compress(input_dir, output_dir, quality=85, 
                      resize=None, output_format='JPEG'):
        """
        Nén hàng loạt ảnh trong thư mục
        
        Args:
            input_dir (str): Thư mục chứa ảnh đầu vào
            output_dir (str): Thư mục lưu ảnh đầu ra
            quality (int): Chất lượng (0-100)
            resize (tuple): Tuple (width, height) hoặc None
            output_format (str): 'JPEG' hoặc 'PNG'
            
        Returns:
            list: Danh sách kết quả [(filename, success, message), ...]
        """
        results = []
        
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        for filename in os.listdir(input_dir):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
                input_path = os.path.join(input_dir, filename)
                
                # Tạo tên file output
                name, _ = os.path.splitext(filename)
                ext = '.png' if output_format.upper() == 'PNG' else '.jpg'
                output_path = os.path.join(output_dir, name + ext)
                
                success, msg = ImageCompression.compress_image(
                    input_path, output_path, quality, resize, output_format
                )
                results.append((filename, success, msg))
        
        return results