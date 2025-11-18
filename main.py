#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IMAGE PROCESSING TOOLKIT - LAUNCHER
====================================
File khởi chạy chính - Cho phép chọn giao diện CLI hoặc GUI
"""

import sys
import os


class Colors:
    """Màu sắc cho terminal"""
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'


def print_banner():
    """In banner chào mừng"""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║          🎨 IMAGE PROCESSING TOOLKIT 🎨                      ║
║                                                               ║
║              Công cụ xử lý ảnh chuyên nghiệp                ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
{Colors.END}
"""
    print(banner)


def print_menu():
    """In menu chọn giao diện"""
    menu = f"""
{Colors.YELLOW}{Colors.BOLD}
╔══════════════ CHỌN GIAO DIỆN ══════════════╗
║                                            ║
║  1. 🖥️  Giao diện Terminal (CLI)          ║
║  2. 🖼️  Giao diện đồ họa (GUI)            ║
║  3. ❌ Thoát                               ║
║                                            ║
╚════════════════════════════════════════════╝
{Colors.END}
"""
    print(menu)


def run_cli():
    """Chạy giao diện CLI"""
    try:
        from cli.terminal_app import ImageProcessingApp
        
        print(f"\n{Colors.GREEN}🚀 Khởi động giao diện Terminal...{Colors.END}\n")
        app = ImageProcessingApp()
        app.run()
        
    except ImportError as e:
        print(f"{Colors.RED}❌ Không tìm thấy module CLI: {e}{Colors.END}")
        print(f"{Colors.YELLOW}💡 Tạo file cli/terminal_app.py hoặc sử dụng GUI{Colors.END}")
    except Exception as e:
        print(f"{Colors.RED}❌ Lỗi khi chạy CLI: {e}{Colors.END}")


def run_gui():
    """Chạy giao diện GUI"""
    try:
        import tkinter as tk
        from gui.interface import ImageProcessingGUI
        
        print(f"\n{Colors.GREEN}🚀 Khởi động giao diện GUI...{Colors.END}\n")
        
        root = tk.Tk()
        app = ImageProcessingGUI(root)
        root.mainloop()
        
    except ImportError as e:
        print(f"{Colors.RED}❌ Không tìm thấy module GUI: {e}{Colors.END}")
        print(f"{Colors.YELLOW}💡 Cài đặt tkinter: sudo apt-get install python3-tk{Colors.END}")
    except Exception as e:
        print(f"{Colors.RED}❌ Lỗi khi chạy GUI: {e}{Colors.END}")


def main():
    """Hàm main"""
    # Clear screen
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print_banner()
    
    # Kiểm tra tham số dòng lệnh
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        
        if mode in ['cli', 'terminal', 'console']:
            run_cli()
            return
        elif mode in ['gui', 'window', 'graphic']:
            run_gui()
            return
    
    # Hiển thị menu chọn
    while True:
        print_menu()
        choice = input(f"{Colors.GREEN}{Colors.BOLD}Chọn giao diện (1-3): {Colors.END}").strip()
        
        if choice == '1':
            run_cli()
            break
        elif choice == '2':
            run_gui()
            break
        elif choice == '3':
            print(f"\n{Colors.CYAN}👋 Cảm ơn bạn đã sử dụng! Tạm biệt!{Colors.END}\n")
            break
        else:
            print(f"{Colors.RED}❌ Lựa chọn không hợp lệ! Vui lòng chọn 1, 2 hoặc 3.{Colors.END}\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.CYAN}👋 Đã thoát chương trình!{Colors.END}")
    except Exception as e:
        print(f"{Colors.RED}❌ Lỗi: {e}{Colors.END}")