#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IMAGE PROCESSING GUI APPLICATION
=================================
Giao diện đồ họa với Tkinter
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import os
from datetime import datetime

# Import các module xử lý
from modules.filters import ImageFilters
from modules.edge_detection import EdgeDetection
from modules.compression import ImageCompression
from modules.steganography import Steganography
from modules.sketch import PencilSketch
from modules.watermark import Watermark
from modules.colorization import ImageColorization
from utils.image_handler import ImageHandler
from config.settings import UPLOAD_DIR, OUTPUT_DIR


class ImageProcessingGUI:
    """Giao diện chính của ứng dụng"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🎨 Image Processing Toolkit")
        self.root.geometry("1400x800")
        self.root.configure(bg='#1e1e2e')
        
        # Biến lưu trữ
        self.current_image = None
        self.current_image_path = None
        self.processed_image = None
        self.processed_image_path = None
        
        # Handler
        self.handler = ImageHandler()
        self.colorizer = ImageColorization()
        
        # Tạo giao diện
        self.create_widgets()
    
    def create_widgets(self):
        """Tạo các widget giao diện"""
        
        # ========== HEADER ==========
        header_frame = tk.Frame(self.root, bg='#2d2d44', height=80)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="🎨 IMAGE PROCESSING TOOLKIT",
            font=('Arial', 24, 'bold'),
            bg='#2d2d44',
            fg='#00d9ff'
        )
        title_label.pack(pady=20)
        
        # ========== MAIN CONTAINER ==========
        main_container = tk.Frame(self.root, bg='#1e1e2e')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # ========== LEFT PANEL: CONTROLS ==========
        left_panel = tk.Frame(main_container, bg='#2d2d44', width=350)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_panel.pack_propagate(False)
        
        # Title
        control_title = tk.Label(
            left_panel,
            text="⚙️ CHỨC NĂNG",
            font=('Arial', 16, 'bold'),
            bg='#2d2d44',
            fg='#ffffff'
        )
        control_title.pack(pady=15)
        
        # Upload Button
        self.upload_btn = tk.Button(
            left_panel,
            text="📂 CHỌN ẢNH",
            font=('Arial', 12, 'bold'),
            bg='#00d9ff',
            fg='#1e1e2e',
            activebackground='#00b8d9',
            cursor='hand2',
            height=2,
            command=self.upload_image
        )
        self.upload_btn.pack(pady=10, padx=20, fill=tk.X)
        
        # Separator
        ttk.Separator(left_panel, orient='horizontal').pack(fill=tk.X, pady=15, padx=20)
        
        # Category Selection
        category_label = tk.Label(
            left_panel,
            text="Chọn loại xử lý:",
            font=('Arial', 11),
            bg='#2d2d44',
            fg='#ffffff'
        )
        category_label.pack(pady=(0, 5))
        
        self.category_var = tk.StringVar(value="filters")
        
        categories = [
            ("🎨 Bộ lọc ảnh", "filters"),
            ("🔍 Phát hiện cạnh", "edge"),
            ("📦 Nén ảnh", "compress"),
            ("🖊️ Phác họa", "sketch"),
            ("🎨 Tô màu AI", "colorize"),
            ("🔐 Giấu tin", "stego"),
            ("💧 Watermark", "watermark")
        ]
        
        for text, value in categories:
            rb = tk.Radiobutton(
                left_panel,
                text=text,
                variable=self.category_var,
                value=value,
                font=('Arial', 10),
                bg='#2d2d44',
                fg='#ffffff',
                selectcolor='#1e1e2e',
                activebackground='#2d2d44',
                activeforeground='#00d9ff',
                command=self.on_category_change
            )
            rb.pack(anchor=tk.W, padx=30, pady=5)
        
        # Separator
        ttk.Separator(left_panel, orient='horizontal').pack(fill=tk.X, pady=15, padx=20)
        
        # Options Frame (dynamic)
        self.options_frame = tk.Frame(left_panel, bg='#2d2d44')
        self.options_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        # Process Button
        self.process_btn = tk.Button(
            left_panel,
            text="▶️ XỬ LÝ ẢNH",
            font=('Arial', 12, 'bold'),
            bg='#4ade80',
            fg='#1e1e2e',
            activebackground='#22c55e',
            cursor='hand2',
            height=2,
            state=tk.DISABLED,
            command=self.process_image
        )
        self.process_btn.pack(pady=10, padx=20, fill=tk.X)
        
        # Save Button
        self.save_btn = tk.Button(
            left_panel,
            text="💾 LƯU ẢNH",
            font=('Arial', 12, 'bold'),
            bg='#f59e0b',
            fg='#1e1e2e',
            activebackground='#d97706',
            cursor='hand2',
            height=2,
            state=tk.DISABLED,
            command=self.save_image
        )
        self.save_btn.pack(pady=(0, 20), padx=20, fill=tk.X)
        
        # ========== RIGHT PANEL: IMAGE DISPLAY ==========
        right_panel = tk.Frame(main_container, bg='#2d2d44')
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Image container
        image_container = tk.Frame(right_panel, bg='#2d2d44')
        image_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Original Image
        original_frame = tk.Frame(image_container, bg='#1e1e2e')
        original_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        original_label = tk.Label(
            original_frame,
            text="📷 ẢNH GỐC",
            font=('Arial', 12, 'bold'),
            bg='#1e1e2e',
            fg='#00d9ff'
        )
        original_label.pack(pady=10)
        
        self.original_canvas = tk.Canvas(
            original_frame,
            bg='#2d2d44',
            highlightthickness=2,
            highlightbackground='#00d9ff'
        )
        self.original_canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Processed Image
        processed_frame = tk.Frame(image_container, bg='#1e1e2e')
        processed_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        processed_label = tk.Label(
            processed_frame,
            text="✨ KẾT QUẢ",
            font=('Arial', 12, 'bold'),
            bg='#1e1e2e',
            fg='#4ade80'
        )
        processed_label.pack(pady=10)
        
        self.processed_canvas = tk.Canvas(
            processed_frame,
            bg='#2d2d44',
            highlightthickness=2,
            highlightbackground='#4ade80'
        )
        self.processed_canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Status Bar
        self.status_bar = tk.Label(
            self.root,
            text="📌 Sẵn sàng - Vui lòng chọn ảnh để bắt đầu",
            font=('Arial', 10),
            bg='#2d2d44',
            fg='#ffffff',
            anchor=tk.W
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=5)
        
        # Initialize options
        self.on_category_change()
    
    def on_category_change(self):
        """Thay đổi options khi chọn category khác"""
        # Clear old options
        for widget in self.options_frame.winfo_children():
            widget.destroy()
        
        category = self.category_var.get()
        
        if category == "filters":
            self.create_filter_options()
        elif category == "edge":
            self.create_edge_options()
        elif category == "compress":
            self.create_compress_options()
        elif category == "sketch":
            self.create_sketch_options()
        elif category == "colorize":
            self.create_colorize_options()
        elif category == "stego":
            self.create_stego_options()
        elif category == "watermark":
            self.create_watermark_options()
    
    def create_filter_options(self):
        """Tạo options cho bộ lọc"""
        label = tk.Label(
            self.options_frame,
            text="Chọn bộ lọc:",
            font=('Arial', 10, 'bold'),
            bg='#2d2d44',
            fg='#ffffff'
        )
        label.pack(anchor=tk.W, pady=(0, 5))
        
        filters = [
            "Grayscale", "Blur", "Sharpen", "Edge Detection",
            "Invert Colors", "Cartoonize", "Pixelate", "Thermal Vision",
            "Vintage", "Watercolor", "Cinematic", "Pencil Sketch",
            "Lomo", "Rainbow"
        ]
        
        self.filter_var = tk.StringVar(value=filters[0])
        
        filter_menu = ttk.Combobox(
            self.options_frame,
            textvariable=self.filter_var,
            values=filters,
            state='readonly',
            font=('Arial', 10)
        )
        filter_menu.pack(fill=tk.X, pady=5)
    
    def create_edge_options(self):
        """Tạo options cho phát hiện cạnh"""
        label = tk.Label(
            self.options_frame,
            text="Chọn thuật toán:",
            font=('Arial', 10, 'bold'),
            bg='#2d2d44',
            fg='#ffffff'
        )
        label.pack(anchor=tk.W, pady=(0, 5))
        
        methods = ["Canny", "Sobel", "Laplacian", "Prewitt", "Roberts", "Kirsch", "Robinson"]
        
        self.edge_var = tk.StringVar(value=methods[0])
        
        edge_menu = ttk.Combobox(
            self.options_frame,
            textvariable=self.edge_var,
            values=methods,
            state='readonly',
            font=('Arial', 10)
        )
        edge_menu.pack(fill=tk.X, pady=5)
    
    def create_compress_options(self):
        """Tạo options cho nén ảnh"""
        # Quality
        quality_label = tk.Label(
            self.options_frame,
            text="Chất lượng (0-100):",
            font=('Arial', 10),
            bg='#2d2d44',
            fg='#ffffff'
        )
        quality_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.quality_var = tk.IntVar(value=85)
        quality_scale = tk.Scale(
            self.options_frame,
            from_=0,
            to=100,
            variable=self.quality_var,
            orient=tk.HORIZONTAL,
            bg='#2d2d44',
            fg='#ffffff',
            highlightthickness=0
        )
        quality_scale.pack(fill=tk.X, pady=5)
        
        # Format
        format_label = tk.Label(
            self.options_frame,
            text="Định dạng:",
            font=('Arial', 10),
            bg='#2d2d44',
            fg='#ffffff'
        )
        format_label.pack(anchor=tk.W, pady=(10, 5))
        
        self.format_var = tk.StringVar(value="JPEG")
        
        for fmt in ["JPEG", "PNG"]:
            rb = tk.Radiobutton(
                self.options_frame,
                text=fmt,
                variable=self.format_var,
                value=fmt,
                font=('Arial', 9),
                bg='#2d2d44',
                fg='#ffffff',
                selectcolor='#1e1e2e'
            )
            rb.pack(anchor=tk.W, padx=10)
    
    def create_sketch_options(self):
        """Tạo options cho phác họa"""
        label = tk.Label(
            self.options_frame,
            text="Loại phác họa:",
            font=('Arial', 10, 'bold'),
            bg='#2d2d44',
            fg='#ffffff'
        )
        label.pack(anchor=tk.W, pady=(0, 5))
        
        self.sketch_var = tk.StringVar(value="Black & White")
        
        for sketch_type in ["Black & White", "Colored", "Detailed"]:
            rb = tk.Radiobutton(
                self.options_frame,
                text=sketch_type,
                variable=self.sketch_var,
                value=sketch_type,
                font=('Arial', 9),
                bg='#2d2d44',
                fg='#ffffff',
                selectcolor='#1e1e2e'
            )
            rb.pack(anchor=tk.W, padx=10, pady=3)
    
    def create_colorize_options(self):
        """Tạo options cho tô màu"""
        info_label = tk.Label(
            self.options_frame,
            text="Tô màu ảnh xám bằng AI\n(DeOldify)",
            font=('Arial', 9),
            bg='#2d2d44',
            fg='#aaaaaa',
            justify=tk.LEFT
        )
        info_label.pack(anchor=tk.W, pady=5)
        
        if not self.colorizer.deoldify_available:
            warning = tk.Label(
                self.options_frame,
                text="⚠️ DeOldify chưa cài đặt\nSẽ dùng colormap thay thế",
                font=('Arial', 9),
                bg='#2d2d44',
                fg='#f59e0b',
                justify=tk.LEFT
            )
            warning.pack(anchor=tk.W, pady=5)
    
    def create_stego_options(self):
        """Tạo options cho steganography"""
        label = tk.Label(
            self.options_frame,
            text="Chức năng:",
            font=('Arial', 10, 'bold'),
            bg='#2d2d44',
            fg='#ffffff'
        )
        label.pack(anchor=tk.W, pady=(0, 5))
        
        self.stego_mode = tk.StringVar(value="hide")
        
        rb1 = tk.Radiobutton(
            self.options_frame,
            text="Giấu tin nhắn",
            variable=self.stego_mode,
            value="hide",
            font=('Arial', 9),
            bg='#2d2d44',
            fg='#ffffff',
            selectcolor='#1e1e2e',
            command=self.toggle_stego_input
        )
        rb1.pack(anchor=tk.W, padx=10, pady=3)
        
        rb2 = tk.Radiobutton(
            self.options_frame,
            text="Trích xuất tin nhắn",
            variable=self.stego_mode,
            value="reveal",
            font=('Arial', 9),
            bg='#2d2d44',
            fg='#ffffff',
            selectcolor='#1e1e2e',
            command=self.toggle_stego_input
        )
        rb2.pack(anchor=tk.W, padx=10, pady=3)
        
        # Text input for hiding
        self.stego_text_label = tk.Label(
            self.options_frame,
            text="Tin nhắn cần giấu:",
            font=('Arial', 9),
            bg='#2d2d44',
            fg='#ffffff'
        )
        self.stego_text_label.pack(anchor=tk.W, pady=(10, 3))
        
        self.stego_text = tk.Text(
            self.options_frame,
            height=4,
            font=('Arial', 9),
            bg='#1e1e2e',
            fg='#ffffff',
            insertbackground='#ffffff'
        )
        self.stego_text.pack(fill=tk.X, pady=3)
    
    def toggle_stego_input(self):
        """Toggle text input for steganography"""
        if self.stego_mode.get() == "hide":
            self.stego_text_label.pack(anchor=tk.W, pady=(10, 3))
            self.stego_text.pack(fill=tk.X, pady=3)
        else:
            self.stego_text_label.pack_forget()
            self.stego_text.pack_forget()
    
    def create_watermark_options(self):
        """Tạo options cho watermark"""
        label = tk.Label(
            self.options_frame,
            text="Loại watermark:",
            font=('Arial', 10, 'bold'),
            bg='#2d2d44',
            fg='#ffffff'
        )
        label.pack(anchor=tk.W, pady=(0, 5))
        
        self.watermark_type = tk.StringVar(value="text")
        
        rb1 = tk.Radiobutton(
            self.options_frame,
            text="Watermark chữ",
            variable=self.watermark_type,
            value="text",
            font=('Arial', 9),
            bg='#2d2d44',
            fg='#ffffff',
            selectcolor='#1e1e2e',
            command=self.toggle_watermark_input
        )
        rb1.pack(anchor=tk.W, padx=10, pady=3)
        
        rb2 = tk.Radiobutton(
            self.options_frame,
            text="Watermark ảnh",
            variable=self.watermark_type,
            value="image",
            font=('Arial', 9),
            bg='#2d2d44',
            fg='#ffffff',
            selectcolor='#1e1e2e',
            command=self.toggle_watermark_input
        )
        rb2.pack(anchor=tk.W, padx=10, pady=3)
        
        # Text input
        self.watermark_text_label = tk.Label(
            self.options_frame,
            text="Nội dung:",
            font=('Arial', 9),
            bg='#2d2d44',
            fg='#ffffff'
        )
        self.watermark_text_label.pack(anchor=tk.W, pady=(10, 3))
        
        self.watermark_text_entry = tk.Entry(
            self.options_frame,
            font=('Arial', 9),
            bg='#1e1e2e',
            fg='#ffffff',
            insertbackground='#ffffff'
        )
        self.watermark_text_entry.pack(fill=tk.X, pady=3)
        
        # Image input
        self.watermark_image_btn = tk.Button(
            self.options_frame,
            text="Chọn ảnh watermark",
            font=('Arial', 9),
            bg='#444466',
            fg='#ffffff',
            command=self.select_watermark_image
        )
        self.watermark_image_path = None
        
        self.toggle_watermark_input()
    
    def toggle_watermark_input(self):
        """Toggle watermark input"""
        if self.watermark_type.get() == "text":
            self.watermark_text_label.pack(anchor=tk.W, pady=(10, 3))
            self.watermark_text_entry.pack(fill=tk.X, pady=3)
            self.watermark_image_btn.pack_forget()
        else:
            self.watermark_text_label.pack_forget()
            self.watermark_text_entry.pack_forget()
            self.watermark_image_btn.pack(fill=tk.X, pady=10)
    
    def select_watermark_image(self):
        """Chọn ảnh watermark"""
        filepath = filedialog.askopenfilename(
            title="Chọn ảnh watermark",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        if filepath:
            self.watermark_image_path = filepath
            self.update_status(f"Đã chọn watermark: {os.path.basename(filepath)}")
    
    def upload_image(self):
        """Upload ảnh"""
        filepath = filedialog.askopenfilename(
            title="Chọn ảnh",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")]
        )
        
        if filepath:
            try:
                # Load image
                self.current_image = self.handler.load_image(filepath)
                self.current_image_path = filepath
                
                # Display original image
                self.display_image(self.current_image, self.original_canvas)
                
                # Clear processed image
                self.processed_canvas.delete("all")
                self.processed_image = None
                self.save_btn.config(state=tk.DISABLED)
                
                # Enable process button
                self.process_btn.config(state=tk.NORMAL)
                
                # Update status
                h, w = self.current_image.shape[:2]
                self.update_status(f"✅ Đã tải: {os.path.basename(filepath)} ({w}x{h}px)")
                
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể tải ảnh: {str(e)}")
    
    def display_image(self, cv_image, canvas):
        """Hiển thị ảnh lên canvas"""
        # Convert BGR to RGB
        if len(cv_image.shape) == 3:
            rgb_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        else:
            rgb_image = cv2.cvtColor(cv_image, cv2.COLOR_GRAY2RGB)
        
        # Convert to PIL
        pil_image = Image.fromarray(rgb_image)
        
        # Resize to fit canvas
        canvas_width = canvas.winfo_width()
        canvas_height = canvas.winfo_height()
        
        if canvas_width <= 1 or canvas_height <= 1:
            canvas_width = 500
            canvas_height = 600
        
        # Calculate scale
        img_width, img_height = pil_image.size
        scale = min(canvas_width / img_width, canvas_height / img_height) * 0.9
        
        new_width = int(img_width * scale)
        new_height = int(img_height * scale)
        
        pil_image = pil_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Convert to PhotoImage
        photo = ImageTk.PhotoImage(pil_image)
        
        # Display on canvas
        canvas.delete("all")
        canvas.create_image(
            canvas_width // 2,
            canvas_height // 2,
            image=photo,
            anchor=tk.CENTER
        )
        canvas.image = photo  # Keep reference
    
    def process_image(self):
        """Xử lý ảnh"""
        if self.current_image is None:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn ảnh trước!")
            return
        
        try:
            category = self.category_var.get()
            
            self.update_status("⏳ Đang xử lý...")
            self.root.update()
            
            if category == "filters":
                self.process_filter()
            elif category == "edge":
                self.process_edge()
            elif category == "compress":
                self.process_compress()
            elif category == "sketch":
                self.process_sketch()
            elif category == "colorize":
                self.process_colorize()
            elif category == "stego":
                self.process_stego()
            elif category == "watermark":
                self.process_watermark()
            
            if self.processed_image is not None:
                self.display_image(self.processed_image, self.processed_canvas)
                self.save_btn.config(state=tk.NORMAL)
                self.update_status("✅ Xử lý thành công!")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Lỗi khi xử lý: {str(e)}")
            self.update_status(f"❌ Lỗi: {str(e)}")
    
    def process_filter(self):
        """Xử lý bộ lọc"""
        filter_name = self.filter_var.get()
        filters_map = {
            "Grayscale": ImageFilters.apply_grayscale,
            "Blur": ImageFilters.apply_blur,
            "Sharpen": ImageFilters.apply_sharpen,
            "Edge Detection": ImageFilters.apply_edge_detection,
            "Invert Colors": ImageFilters.apply_invert_colors,
            "Cartoonize": ImageFilters.apply_cartoonize,
            "Pixelate": ImageFilters.apply_pixelate,
            "Thermal Vision": ImageFilters.apply_thermal_vision,
            "Vintage": ImageFilters.apply_vintage,
            "Watercolor": ImageFilters.apply_watercolor,
            "Cinematic": ImageFilters.apply_cinematic,
            "Pencil Sketch": ImageFilters.apply_pencil_sketch,
            "Lomo": ImageFilters.apply_lomo,
            "Rainbow": ImageFilters.apply_rainbow
        }
        
        self.processed_image = filters_map[filter_name](self.current_image.copy())
    
    def process_edge(self):
        """Xử lý phát hiện cạnh"""
        method_name = self.edge_var.get()
        methods_map = {
            "Canny": EdgeDetection.canny,
            "Sobel": EdgeDetection.sobel,
            "Laplacian": EdgeDetection.laplacian,
            "Prewitt": EdgeDetection.prewitt,
            "Roberts": EdgeDetection.roberts,
            "Kirsch": EdgeDetection.kirsch,
            "Robinson": EdgeDetection.robinson
        }
        
        self.processed_image = methods_map[method_name](self.current_image.copy())
    
    def process_compress(self):
        """Xử lý nén ảnh"""
        quality = self.quality_var.get()
        output_format = self.format_var.get()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        ext = '.png' if output_format == 'PNG' else '.jpg'
        output_path = os.path.join(OUTPUT_DIR, f"compressed_{timestamp}{ext}")
        
        success, msg = ImageCompression.compress_image(
            self.current_image_path,
            output_path,
            quality,
            None,
            output_format
        )
        
        if success:
            self.processed_image = self.handler.load_image(output_path)
            self.processed_image_path = output_path
        else:
            raise Exception(msg)
    
    def process_sketch(self):
        """Xử lý phác họa"""
        sketch_type = self.sketch_var.get()
        
        if sketch_type == "Black & White":
            self.processed_image = PencilSketch.create_sketch(self.current_image)
        elif sketch_type == "Colored":
            self.processed_image = PencilSketch.create_colored_sketch(self.current_image)
        else:  # Detailed
            self.processed_image = PencilSketch.create_detailed_sketch(self.current_image)
    
    def process_colorize(self):
        """Xử lý tô màu"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(OUTPUT_DIR, f"colorized_{timestamp}.jpg")
        
        success, msg = self.colorizer.process_image(
            self.current_image_path,
            output_path,
            use_ai=self.colorizer.deoldify_available
        )
        
        if success:
            self.processed_image = self.handler.load_image(output_path)
            self.processed_image_path = output_path
        else:
            raise Exception(msg)
    
    def process_stego(self):
        """Xử lý steganography"""
        mode = self.stego_mode.get()
        
        if mode == "hide":
            message = self.stego_text.get("1.0", tk.END).strip()
            if not message:
                raise Exception("Vui lòng nhập tin nhắn cần giấu")
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = os.path.join(OUTPUT_DIR, f"secret_{timestamp}.png")
            
            success, msg = Steganography.hide_message(
                self.current_image_path,
                message,
                output_path
            )
            
            if success:
                self.processed_image = self.handler.load_image(output_path)
                self.processed_image_path = output_path
                messagebox.showinfo("Thành công", f"Đã giấu tin nhắn: {message[:50]}...")
            else:
                raise Exception(msg)
        
        else:  # reveal
            success, message = Steganography.reveal_message(self.current_image_path)
            
            if success:
                messagebox.showinfo("Tin nhắn ẩn", f"Nội dung: {message}")
                self.processed_image = self.current_image.copy()
            else:
                raise Exception(message)
    
    def process_watermark(self):
        """Xử lý watermark"""
        watermark_type = self.watermark_type.get()
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(OUTPUT_DIR, f"watermarked_{timestamp}.jpg")
        
        if watermark_type == "text":
            text = self.watermark_text_entry.get().strip()
            if not text:
                raise Exception("Vui lòng nhập nội dung watermark")
            
            success, msg = Watermark.add_text_watermark(
                self.current_image_path,
                text,
                output_path,
                position='bottom-right'
            )
        else:  # image
            if not hasattr(self, 'watermark_image_path') or not self.watermark_image_path:
                raise Exception("Vui lòng chọn ảnh watermark")
            
            success, msg = Watermark.add_image_watermark(
                self.current_image_path,
                self.watermark_image_path,
                output_path,
                transparency=0.6
            )
        
        if success:
            self.processed_image = self.handler.load_image(output_path)
            self.processed_image_path = output_path
        else:
            raise Exception(msg)
    
    def save_image(self):
        """Lưu ảnh kết quả"""
        if self.processed_image is None:
            messagebox.showwarning("Cảnh báo", "Chưa có ảnh để lưu!")
            return
        
        # Chọn thư mục lưu
        initial_name = f"result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        filepath = filedialog.asksaveasfilename(
            title="Lưu ảnh",
            initialfile=initial_name,
            defaultextension=".jpg",
            filetypes=[
                ("JPEG files", "*.jpg"),
                ("PNG files", "*.png"),
                ("All files", "*.*")
            ]
        )
        
        if filepath:
            try:
                self.handler.save_image(self.processed_image, filepath)
                messagebox.showinfo("Thành công", f"Đã lưu ảnh: {os.path.basename(filepath)}")
                self.update_status(f"💾 Đã lưu: {os.path.basename(filepath)}")
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể lưu ảnh: {str(e)}")
    
    def update_status(self, message):
        """Cập nhật status bar"""
        self.status_bar.config(text=f"📌 {message}")
        self.root.update()