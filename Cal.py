import customtkinter as ctk

# ตั้งค่าธีมเบื้องต้น (Dark Mode และสีปุ่มหลักเป็นสีน้ำเงิน)
ctk.set_appearance_mode("Dark") 
ctk.set_default_color_theme("blue")

class Calculator(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # ตั้งค่าหน้าต่างโปรแกรม
        self.title("เครื่องคิดเลขสุดเท่")
        self.geometry("320x450")
        self.resizable(False, False) # ล็อกขนาดหน้าต่าง
        
        # สร้างช่องแสดงผลลัพธ์ (Display)
        self.entry = ctk.CTkEntry(self, width=300, height=60, font=("Helvetica", 36), justify="right")
        self.entry.grid(row=0, column=0, columnspan=4, padx=10, pady=(20, 20))
        
        # กำหนดปุ่มและตำแหน่ง (Text, Row, Column, สีพิเศษถ้ามี)
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3, "#FF9500"),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3, "#FF9500"),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3, "#FF9500"),
            ('C', 4, 0, "#FF3B30"), ('0', 4, 1), ('=', 4, 2, "#34C759"), ('+', 4, 3, "#FF9500")
        ]
        
        # วนลูปสร้างปุ่มตามลิสต์ด้านบน
        for btn_info in buttons:
            text = btn_info[0]
            r = btn_info[1]
            c = btn_info[2]
            
            # ถ้ามีการกำหนดสีพิเศษ (เช่น ปุ่มเครื่องหมาย ให้ใช้สีนั้น)
            btn_color = btn_info[3] if len(btn_info) == 4 else None
            
            btn = ctk.CTkButton(
                self, 
                text=text, 
                width=65, 
                height=65, 
                font=("Helvetica", 24, "bold"),
                fg_color=btn_color,
                command=lambda t=text: self.on_click(t)
            )
            btn.grid(row=r, column=c, padx=5, pady=5)
            
    def on_click(self, char):
        # ฟังก์ชันทำงานเมื่อปุ่มถูกกด
        if char == 'C':
            self.entry.delete(0, 'end') # ล้างหน้าจอ
        elif char == '=':
            try:
                # ดึงข้อความมาคำนวณด้วยฟังก์ชัน eval()
                expression = self.entry.get()
                result = eval(expression)
                self.entry.delete(0, 'end')
                self.entry.insert('end', str(result))
            except Exception:
                # หากคำนวณไม่ได้ (เช่น 5/0) ให้แสดง Error
                self.entry.delete(0, 'end')
                self.entry.insert('end', "Error")
        else:
            # พิมพ์ตัวเลขหรือเครื่องหมายต่อท้าย
            self.entry.insert('end', char)

# รันโปรแกรม
if __name__ == "__main__":
    app = Calculator()
    app.mainloop()