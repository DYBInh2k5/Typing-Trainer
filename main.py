import tkinter as tk
from tkinter import ttk, messagebox
import time
import random
import json
from datetime import datetime
import cv2
from PIL import Image, ImageTk
import threading

class TypingTrainer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Typing Trainer - Luyện Gõ 10 Ngón")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Dữ liệu bài tập
        self.lessons = {
            "Cơ bản": [
                "asdf jkl;",
                "fff jjj",
                "ddd kkk",
                "sss lll",
                "aaa ;;;",
                "fdsa ;lkj"
            ],
            "Trung bình": [
                "the quick brown fox",
                "jumps over the lazy dog",
                "hello world python",
                "typing speed test",
                "practice makes perfect"
            ],
            "Nâng cao": [
                "Python is a powerful programming language",
                "Machine learning and artificial intelligence",
                "Web development with Django and Flask",
                "Data science and analytics with pandas",
                "Object-oriented programming concepts"
            ]
        }
        
        # Biến trạng thái
        self.current_text = ""
        self.typed_text = ""
        self.start_time = None
        self.is_typing = False
        self.current_lesson = "Cơ bản"
        
        # Camera variables
        self.camera = None
        self.camera_running = False
        self.camera_thread = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="🖐️📹 TYPING TRAINER WITH CAMERA", 
                              font=('Arial', 18, 'bold'), 
                              fg='white', bg='#2c3e50')
        title_label.pack(pady=15)
        
        # Main container with camera
        main_container = tk.Frame(self.root, bg='#f0f0f0')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Left side - Camera
        left_frame = tk.Frame(main_container, bg='#f0f0f0', width=400)
        left_frame.pack(side='left', fill='y', padx=(0, 20))
        left_frame.pack_propagate(False)
        
        # Camera controls
        camera_control_frame = tk.Frame(left_frame, bg='#f0f0f0')
        camera_control_frame.pack(fill='x', pady=(0, 10))
        
        self.camera_btn = tk.Button(camera_control_frame, text="📹 Bật Camera", 
                                   command=self.toggle_camera,
                                   bg='#3498db', fg='white', 
                                   font=('Arial', 12, 'bold'),
                                   padx=20)
        self.camera_btn.pack()
        
        # Camera display
        self.camera_frame = tk.Frame(left_frame, bg='black', relief='sunken', bd=2)
        self.camera_frame.pack(fill='both', expand=True)
        
        self.camera_label = tk.Label(self.camera_frame, text="📹\nCamera sẽ hiển thị ở đây\n\nGiúp bạn kiểm tra tư thế\nvà vị trí ngón tay", 
                                    font=('Arial', 12), 
                                    bg='black', fg='white',
                                    justify='center')
        self.camera_label.pack(expand=True)
        
        # Right side - Main app
        right_frame = tk.Frame(main_container, bg='#f0f0f0')
        right_frame.pack(side='right', fill='both', expand=True)
        
        # Control panel
        control_frame = tk.Frame(right_frame, bg='#f0f0f0')
        control_frame.pack(fill='x', pady=(0, 20))
        
        # Lesson selection
        tk.Label(control_frame, text="Chọn cấp độ:", 
                font=('Arial', 12), bg='#f0f0f0').pack(side='left')
        
        self.lesson_var = tk.StringVar(value=self.current_lesson)
        lesson_combo = ttk.Combobox(control_frame, textvariable=self.lesson_var,
                                   values=list(self.lessons.keys()), state='readonly')
        lesson_combo.pack(side='left', padx=(10, 20))
        lesson_combo.bind('<<ComboboxSelected>>', self.change_lesson)
        
        # Buttons
        self.start_btn = tk.Button(control_frame, text="Bắt đầu", 
                                  command=self.start_typing,
                                  bg='#27ae60', fg='white', 
                                  font=('Arial', 12, 'bold'),
                                  padx=20)
        self.start_btn.pack(side='left', padx=5)
        
        self.reset_btn = tk.Button(control_frame, text="Làm lại", 
                                  command=self.reset_typing,
                                  bg='#e74c3c', fg='white', 
                                  font=('Arial', 12, 'bold'),
                                  padx=20)
        self.reset_btn.pack(side='left', padx=5)
        
        # Stats frame
        stats_frame = tk.Frame(right_frame, bg='#ecf0f1', relief='raised', bd=2)
        stats_frame.pack(fill='x', pady=(0, 20))
        
        self.wpm_label = tk.Label(stats_frame, text="WPM: 0", 
                                 font=('Arial', 14, 'bold'), 
                                 bg='#ecf0f1', fg='#2c3e50')
        self.wpm_label.pack(side='left', padx=20, pady=10)
        
        self.accuracy_label = tk.Label(stats_frame, text="Độ chính xác: 100%", 
                                      font=('Arial', 14, 'bold'), 
                                      bg='#ecf0f1', fg='#2c3e50')
        self.accuracy_label.pack(side='left', padx=20, pady=10)
        
        self.time_label = tk.Label(stats_frame, text="Thời gian: 0s", 
                                  font=('Arial', 14, 'bold'), 
                                  bg='#ecf0f1', fg='#2c3e50')
        self.time_label.pack(side='left', padx=20, pady=10)
        
        # Text display area
        text_frame = tk.Frame(right_frame, bg='white', relief='sunken', bd=2)
        text_frame.pack(fill='both', expand=True, pady=(0, 20))
        
        # Target text
        tk.Label(text_frame, text="Văn bản cần gõ:", 
                font=('Arial', 12, 'bold'), bg='white').pack(anchor='w', padx=10, pady=(10, 5))
        
        self.target_text = tk.Text(text_frame, height=3, font=('Courier', 14),
                                  wrap='word', state='disabled',
                                  bg='#f8f9fa', fg='#2c3e50')
        self.target_text.pack(fill='x', padx=10, pady=(0, 10))
        
        # Input area
        tk.Label(text_frame, text="Gõ vào đây:", 
                font=('Arial', 12, 'bold'), bg='white').pack(anchor='w', padx=10, pady=(10, 5))
        
        self.input_text = tk.Text(text_frame, height=3, font=('Courier', 14),
                                 wrap='word', bg='white', fg='#2c3e50')
        self.input_text.pack(fill='x', padx=10, pady=(0, 10))
        self.input_text.bind('<KeyRelease>', self.on_type)
        self.input_text.bind('<Button-1>', self.start_typing_on_click)
        
        # Virtual keyboard
        self.create_virtual_keyboard(right_frame)
        
        # Load first lesson
        self.load_new_text()
        
    def create_virtual_keyboard(self, parent):
        kb_frame = tk.Frame(parent, bg='#34495e', relief='raised', bd=2)
        kb_frame.pack(fill='x', pady=(10, 0))
        
        tk.Label(kb_frame, text="Bàn phím ảo - Vị trí ngón tay", 
                font=('Arial', 12, 'bold'), 
                bg='#34495e', fg='white').pack(pady=5)
        
        # Keyboard layout
        rows = [
            ['`', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '-', '='],
            ['Tab', 'Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P', '[', ']'],
            ['Caps', 'A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', ';', "'"],
            ['Shift', 'Z', 'X', 'C', 'V', 'B', 'N', 'M', ',', '.', '/']
        ]
        
        # Finger colors
        finger_colors = {
            # Left hand
            '`': '#e74c3c', '1': '#e74c3c', 'Q': '#e74c3c', 'Tab': '#e74c3c', 'Caps': '#e74c3c', 'A': '#e74c3c', 'Shift': '#e74c3c', 'Z': '#e74c3c',
            '2': '#f39c12', 'W': '#f39c12', 'S': '#f39c12', 'X': '#f39c12',
            '3': '#f1c40f', 'E': '#f1c40f', 'D': '#f1c40f', 'C': '#f1c40f',
            '4': '#27ae60', '5': '#27ae60', 'R': '#27ae60', 'T': '#27ae60', 'F': '#27ae60', 'G': '#27ae60', 'V': '#27ae60', 'B': '#27ae60',
            # Right hand
            '6': '#3498db', '7': '#3498db', 'Y': '#3498db', 'U': '#3498db', 'H': '#3498db', 'J': '#3498db', 'N': '#3498db', 'M': '#3498db',
            '8': '#9b59b6', 'I': '#9b59b6', 'K': '#9b59b6', ',': '#9b59b6',
            '9': '#e67e22', 'O': '#e67e22', 'L': '#e67e22', '.': '#e67e22',
            '0': '#95a5a6', '-': '#95a5a6', '=': '#95a5a6', 'P': '#95a5a6', '[': '#95a5a6', ']': '#95a5a6', ';': '#95a5a6', "'": '#95a5a6', '/': '#95a5a6'
        }
        
        self.key_buttons = {}
        
        for i, row in enumerate(rows):
            row_frame = tk.Frame(kb_frame, bg='#34495e')
            row_frame.pack(pady=2)
            
            for key in row:
                color = finger_colors.get(key, '#7f8c8d')
                btn = tk.Button(row_frame, text=key, width=4, height=2,
                               bg=color, fg='white', font=('Arial', 10, 'bold'),
                               relief='raised', bd=2)
                btn.pack(side='left', padx=1)
                self.key_buttons[key.lower()] = btn
        
        # Space bar
        space_frame = tk.Frame(kb_frame, bg='#34495e')
        space_frame.pack(pady=2)
        space_btn = tk.Button(space_frame, text='SPACE', width=40, height=2,
                             bg='#95a5a6', fg='white', font=('Arial', 10, 'bold'),
                             relief='raised', bd=2)
        space_btn.pack()
        self.key_buttons[' '] = space_btn
        
    def change_lesson(self, event=None):
        self.current_lesson = self.lesson_var.get()
        self.reset_typing()
        
    def load_new_text(self):
        texts = self.lessons[self.current_lesson]
        self.current_text = random.choice(texts)
        
        self.target_text.config(state='normal')
        self.target_text.delete(1.0, tk.END)
        self.target_text.insert(1.0, self.current_text)
        self.target_text.config(state='disabled')
        
    def start_typing(self):
        if not self.is_typing:
            self.is_typing = True
            self.start_time = time.time()
            self.input_text.focus()
            self.start_btn.config(state='disabled')
            
    def start_typing_on_click(self, event=None):
        if not self.is_typing:
            self.start_typing()
            
    def on_type(self, event=None):
        if not self.is_typing:
            return
            
        self.typed_text = self.input_text.get(1.0, tk.END).rstrip('\n')
        
        # Highlight current character
        self.highlight_text()
        
        # Highlight keyboard
        if len(self.typed_text) < len(self.current_text):
            current_char = self.current_text[len(self.typed_text)].lower()
            self.highlight_key(current_char)
        
        # Update stats
        self.update_stats()
        
        # Check completion
        if self.typed_text == self.current_text:
            self.complete_typing()
            
    def highlight_text(self):
        self.target_text.config(state='normal')
        self.target_text.tag_remove('correct', 1.0, tk.END)
        self.target_text.tag_remove('incorrect', 1.0, tk.END)
        self.target_text.tag_remove('current', 1.0, tk.END)
        
        # Configure tags
        self.target_text.tag_config('correct', background='#d5f4e6')
        self.target_text.tag_config('incorrect', background='#f8d7da')
        self.target_text.tag_config('current', background='#fff3cd')
        
        for i, char in enumerate(self.typed_text):
            if i < len(self.current_text):
                start_pos = f"1.{i}"
                end_pos = f"1.{i+1}"
                
                if char == self.current_text[i]:
                    self.target_text.tag_add('correct', start_pos, end_pos)
                else:
                    self.target_text.tag_add('incorrect', start_pos, end_pos)
        
        # Highlight current character
        if len(self.typed_text) < len(self.current_text):
            current_pos = len(self.typed_text)
            start_pos = f"1.{current_pos}"
            end_pos = f"1.{current_pos+1}"
            self.target_text.tag_add('current', start_pos, end_pos)
            
        self.target_text.config(state='disabled')
        
    def highlight_key(self, char):
        # Reset all keys
        for btn in self.key_buttons.values():
            original_color = btn.cget('bg')
            if original_color == '#ffff00':  # Reset if highlighted
                # Get original color based on key
                pass
        
        # Highlight current key
        if char in self.key_buttons:
            self.key_buttons[char].config(bg='#ffff00')
            self.root.after(200, lambda: self.reset_key_color(char))
            
    def reset_key_color(self, char):
        if char in self.key_buttons:
            # Reset to original color (simplified)
            self.key_buttons[char].config(bg='#7f8c8d')
            
    def update_stats(self):
        if not self.start_time:
            return
            
        elapsed_time = time.time() - self.start_time
        
        # Calculate WPM
        words_typed = len(self.typed_text.split())
        minutes = elapsed_time / 60
        wpm = int(words_typed / minutes) if minutes > 0 else 0
        
        # Calculate accuracy
        correct_chars = sum(1 for i, char in enumerate(self.typed_text) 
                           if i < len(self.current_text) and char == self.current_text[i])
        accuracy = int((correct_chars / len(self.typed_text)) * 100) if self.typed_text else 100
        
        # Update labels
        self.wpm_label.config(text=f"WPM: {wpm}")
        self.accuracy_label.config(text=f"Độ chính xác: {accuracy}%")
        self.time_label.config(text=f"Thời gian: {int(elapsed_time)}s")
        
    def complete_typing(self):
        self.is_typing = False
        elapsed_time = time.time() - self.start_time
        
        words_typed = len(self.typed_text.split())
        minutes = elapsed_time / 60
        wpm = int(words_typed / minutes) if minutes > 0 else 0
        
        messagebox.showinfo("Hoàn thành!", 
                           f"Chúc mừng!\n"
                           f"Tốc độ: {wpm} WPM\n"
                           f"Thời gian: {int(elapsed_time)} giây\n"
                           f"Độ chính xác: 100%")
        
        self.start_btn.config(state='normal')
        
    def reset_typing(self):
        self.is_typing = False
        self.start_time = None
        self.typed_text = ""
        
        self.input_text.delete(1.0, tk.END)
        self.load_new_text()
        
        self.wpm_label.config(text="WPM: 0")
        self.accuracy_label.config(text="Độ chính xác: 100%")
        self.time_label.config(text="Thời gian: 0s")
        
        self.start_btn.config(state='normal')
        
        # Reset text highlighting
        self.target_text.config(state='normal')
        self.target_text.tag_remove('correct', 1.0, tk.END)
        self.target_text.tag_remove('incorrect', 1.0, tk.END)
        self.target_text.tag_remove('current', 1.0, tk.END)
        self.target_text.config(state='disabled')
        
    def toggle_camera(self):
        if not self.camera_running:
            self.start_camera()
        else:
            self.stop_camera()
            
    def start_camera(self):
        try:
            self.camera = cv2.VideoCapture(0)
            if not self.camera.isOpened():
                messagebox.showerror("Lỗi Camera", "Không thể mở camera. Vui lòng kiểm tra kết nối.")
                return
                
            self.camera_running = True
            self.camera_btn.config(text="📹 Tắt Camera", bg='#e74c3c')
            
            # Start camera thread
            self.camera_thread = threading.Thread(target=self.update_camera, daemon=True)
            self.camera_thread.start()
            
        except Exception as e:
            messagebox.showerror("Lỗi Camera", f"Không thể khởi động camera: {str(e)}")
            
    def stop_camera(self):
        self.camera_running = False
        if self.camera:
            self.camera.release()
            self.camera = None
            
        self.camera_btn.config(text="📹 Bật Camera", bg='#3498db')
        
        # Reset camera display
        self.camera_label.config(image='')
        self.camera_label.config(text="📹\nCamera đã tắt\n\nBấm 'Bật Camera'\nđể khởi động lại")
        
    def update_camera(self):
        while self.camera_running and self.camera:
            try:
                ret, frame = self.camera.read()
                if not ret:
                    break
                    
                # Flip frame horizontally (mirror effect)
                frame = cv2.flip(frame, 1)
                
                # Resize frame to fit display
                height, width = frame.shape[:2]
                max_width = 380
                max_height = 280
                
                # Calculate scaling factor
                scale = min(max_width/width, max_height/height)
                new_width = int(width * scale)
                new_height = int(height * scale)
                
                frame = cv2.resize(frame, (new_width, new_height))
                
                # Add overlay text
                cv2.putText(frame, "Kiem tra tu the tay", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                cv2.putText(frame, "va vi tri ngon tay", (10, 60), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                
                # Convert to RGB
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                
                # Convert to PIL Image
                pil_image = Image.fromarray(frame_rgb)
                
                # Convert to PhotoImage
                photo = ImageTk.PhotoImage(pil_image)
                
                # Update label in main thread
                self.root.after(0, self.update_camera_display, photo)
                
                # Control frame rate
                time.sleep(0.033)  # ~30 FPS
                
            except Exception as e:
                print(f"Camera error: {e}")
                break
                
        # Clean up if loop exits
        if self.camera_running:
            self.root.after(0, self.stop_camera)
            
    def update_camera_display(self, photo):
        if self.camera_running:
            self.camera_label.config(image=photo, text='')
            self.camera_label.image = photo  # Keep a reference
        
    def run(self):
        try:
            self.root.mainloop()
        finally:
            # Clean up camera when closing
            if self.camera_running:
                self.stop_camera()

if __name__ == "__main__":
    app = TypingTrainer()
    app.run()