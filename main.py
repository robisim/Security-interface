import customtkinter as ctk
import random
from tkinter import messagebox

# ---------- CONFIG ----------
ctk.set_appearance_mode("dark")  # or "light"
ctk.set_default_color_theme("blue")


class SecureAccessApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Secure Access System")
        self.geometry("480x400")
        self.resizable(False, False)
        self.current_frame = None

        # Credentials
        self.correct_username = "admin"
        self.correct_password = "123"
        self.correct_answer = "blue"

        # OTP
        self.generated_otp = None

        # Pattern/Image
        self.correct_sequence = ["Dog", "Cat", "Car"]
        self.correct_pattern = "2580"

        self.show_login_frame()

    # --- Utility: switch frame ---
    def switch_frame(self, new_frame):
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = new_frame(self)
        self.current_frame.pack(expand=True, fill="both", padx=20, pady=20)

    # --- Frames ---
    def show_login_frame(self):
        self.switch_frame(LoginFrame)

    def show_security_question_frame(self):
        self.switch_frame(SecurityQuestionFrame)

    def show_otp_frame(self):
        self.switch_frame(OtpFrame)

    def show_pattern_image_frame(self):
        self.switch_frame(PatternImageFrame)


# ------------------ LOGIN ------------------
class LoginFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        ctk.CTkLabel(self, text="🔐 Login", font=("Helvetica", 24, "bold")).pack(pady=20)

        self.username_entry = ctk.CTkEntry(self, placeholder_text="Username")
        self.username_entry.pack(pady=10)

        self.password_entry = ctk.CTkEntry(self, placeholder_text="Password", show="*")
        self.password_entry.pack(pady=10)

        ctk.CTkButton(self, text="Login", command=self.check_login).pack(pady=15)

    def check_login(self):
        user = self.username_entry.get()
        pwd = self.password_entry.get()
        if user == self.master.correct_username and pwd == self.master.correct_password:
            messagebox.showinfo("Login", "✅ Login successful!")
            self.master.show_security_question_frame()
        else:
            messagebox.showerror("Login", "❌ Invalid username or password")


# ------------------ SECURITY QUESTION ------------------
class SecurityQuestionFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        ctk.CTkLabel(self, text="🧠 Security Question", font=("Helvetica", 22, "bold")).pack(pady=20)
        ctk.CTkLabel(self, text="What is your favorite color?").pack(pady=10)

        self.answer_entry = ctk.CTkEntry(self, placeholder_text="Type your answer here")
        self.answer_entry.pack(pady=10)

        ctk.CTkButton(self, text="Submit", command=self.check_answer).pack(pady=15)

    def check_answer(self):
        answer = self.answer_entry.get().strip().lower()
        if answer == self.master.correct_answer:
            messagebox.showinfo("Security", "✅ Correct answer!")
            self.master.show_otp_frame()
        else:
            messagebox.showerror("Security", "❌ Wrong answer. Access Denied.")


# ------------------ OTP VERIFICATION ------------------
class OtpFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        ctk.CTkLabel(self, text="📱 OTP Verification", font=("Helvetica", 22, "bold")).pack(pady=20)

        self.master.generated_otp = random.randint(1000, 9999)
        ctk.CTkLabel(self, text=f"Your OTP: {self.master.generated_otp}", text_color="orange").pack(pady=5)

        self.otp_entry = ctk.CTkEntry(self, placeholder_text="Enter OTP")
        self.otp_entry.pack(pady=10)

        ctk.CTkButton(self, text="Verify", command=self.verify_otp).pack(pady=15)

    def verify_otp(self):
        entered = self.otp_entry.get().strip()
        if entered == str(self.master.generated_otp):
            messagebox.showinfo("OTP", "✅ OTP verified!")
            self.master.show_pattern_image_frame()
        else:
            messagebox.showerror("OTP", "❌ Incorrect OTP.")


# ------------------ PATTERN + IMAGE SECURITY ------------------
class PatternImageFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        ctk.CTkLabel(self, text="🧩 Image + Pattern Security", font=("Helvetica", 22, "bold")).pack(pady=20)

        self.images = ["🐶 Dog", "🐱 Cat", "🚗 Car", "🌳 Tree", "📱 Phone"]
        ctk.CTkLabel(self, text="Select correct image sequence:").pack(pady=10)

        self.vars = []
        for img in self.images:
            var = ctk.BooleanVar()
            chk = ctk.CTkCheckBox(self, text=img, variable=var)
            chk.pack(anchor="w", padx=40)
            self.vars.append((img, var))

        self.pattern_entry = ctk.CTkEntry(self, placeholder_text="Enter pattern (e.g., 2580)")
        self.pattern_entry.pack(pady=15)

        ctk.CTkButton(self, text="Verify", command=self.verify_pattern_image).pack(pady=15)

    def verify_pattern_image(self):
        selected = [img.split()[1] for img, var in self.vars if var.get()]
        pattern = self.pattern_entry.get().strip()

        if selected == self.master.correct_sequence and pattern == self.master.correct_pattern:
            messagebox.showinfo("Access", "✅ Access Granted. Welcome!")
            self.master.destroy()
        else:
            messagebox.showerror("Access", "❌ Access Denied. Try again.")


# ------------------ RUN APP ------------------
if __name__ == "__main__":
    app = SecureAccessApp()
    app.mainloop()
