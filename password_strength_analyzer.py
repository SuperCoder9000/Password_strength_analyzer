import re
import tkinter as tk
from tkinter import ttk

# ---------------- Password Strength Check ---------------- #
def password_strength(password):
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    errors = sum([length_error, digit_error, uppercase_error, lowercase_error, symbol_error])

    if errors == 0 and len(password) >= 12:
        strength = "Strong ✅"
        color = "#34A853"  # Google Green
        value = 100
    elif errors <= 2:
        strength = "Medium ⚠️"
        color = "#FBBC05"  # Google Yellow
        value = 60
    else:
        strength = "Weak ❌"
        color = "#EA4335"  # Google Red
        value = 30

    feedback = []
    if length_error:
        feedback.append("At least 8 characters long")
    if digit_error:
        feedback.append("At least one digit")
    if uppercase_error:
        feedback.append("At least one uppercase letter")
    if lowercase_error:
        feedback.append("At least one lowercase letter")
    if symbol_error:
        feedback.append("At least one special symbol (!@#$ etc.)")

    return strength, feedback, color, value

# ---------------- Update Strength ---------------- #
def update_strength(event=None):
    pwd = entry.get()
    strength, feedback, color, value = password_strength(pwd)

    result_label.config(text=f"Strength: {strength}", foreground=color)
    progress['value'] = value
    style.configure("TProgressbar", troughcolor="#E8EAED", background=color)

    if feedback:
        feedback_text = "\n".join(f"- {f}" for f in feedback)
        feedback_label.config(text=f"Suggestions:\n{feedback_text}", fg="#5F6368", bg=BG_MAIN)
    else:
        feedback_label.config(text="Looks good! 🎉", fg="#34A853", bg=BG_MAIN)

# ---------------- Toggle Password Visibility ---------------- #
def toggle_password():
    global show_password
    if show_password:
        entry.config(show="*")
        toggle_btn.config(text="Show")
    else:
        entry.config(show="")
        toggle_btn.config(text="Hide")
    show_password = not show_password

# ---------------- Save Password to History ---------------- #
def save_password():
    pwd = entry.get()
    if pwd.strip() == "":
        return
    history_list.insert(tk.END, pwd)
    entry.delete(0, tk.END)
    result_label.config(text="Password archived 🔒", foreground="#4285F4")
    feedback_label.config(text="")
    progress['value'] = 0

# ---------------- Limit Password Length ---------------- #
def limit_length(event=None):
    current_text = entry.get()
    if len(current_text) > 20:
        entry.delete(20, tk.END)
        result_label.config(text="Max 20 characters ⚠️", foreground="#EA4335")

# ---------------- Show/Hide History ---------------- #
def toggle_history():
    global history_visible
    if history_visible:
        history_frame.pack_forget()
        history_btn.config(text="Show History")
    else:
        history_frame.pack(pady=10, fill="both")
        history_btn.config(text="Hide History")
    history_visible = not history_visible

# ---------------- GUI Setup ---------------- #
root = tk.Tk()
root.title("Password Analyzer")
root.geometry("650x520")
root.resizable(False, False)

# Google Light Theme Colors
BG_MAIN = "#FFFFFF"  # white background
BG_PANEL = "#F8F9FA"  # light gray panel
FG_TEXT = "#202124"   # Google text black
FG_SUBTEXT = "#5F6368"  # muted gray
ACCENT = "#4285F4"    # Google Blue

root.configure(bg=BG_MAIN)

# Style
style = ttk.Style(root)
style.theme_use("clam")
style.configure("TProgressbar", thickness=18, troughcolor="#E8EAED", background=ACCENT)

# Main Frame
frame_main = tk.Frame(root, bg=BG_PANEL, bd=2, relief="groove")
frame_main.place(relx=0.5, rely=0.5, anchor="center", width=540, height=460)

# Title
tk.Label(frame_main, text="Password Strength Analyzer", 
         font=("Google Sans", 16, "bold"), bg=BG_PANEL, fg=ACCENT).pack(pady=10)

# Input Section
tk.Label(frame_main, text="Enter Password (max 20 chars):", 
         font=("Google Sans", 12), bg=BG_PANEL, fg=FG_SUBTEXT).pack(pady=5)

frame = tk.Frame(frame_main, bg=BG_PANEL)
frame.pack(pady=5)

entry = ttk.Entry(frame, show="*", font=("Google Sans", 12), width=30)
entry.pack(side="left", padx=5)

toggle_btn = ttk.Button(frame, text="Show", command=toggle_password)
toggle_btn.pack(side="left", padx=5)

save_btn = ttk.Button(frame_main, text="Archive Password", command=save_password)
save_btn.pack(pady=5)

show_password = False
entry.bind("<KeyRelease>", update_strength)
entry.bind("<KeyRelease>", limit_length, add="+")

# Strength Label
result_label = tk.Label(frame_main, text="", font=("Google Sans", 13, "bold"), bg=BG_PANEL, fg=ACCENT)
result_label.pack(pady=10)

# Progressbar
progress = ttk.Progressbar(frame_main, length=350, mode="determinate")
progress.pack(pady=5)

# Feedback
feedback_label = tk.Label(frame_main, text="", font=("Google Sans", 11), bg=BG_PANEL, justify="left", fg=FG_SUBTEXT)
feedback_label.pack(pady=10)

# History Toggle Button
history_btn = ttk.Button(frame_main, text="Show History", command=toggle_history)
history_btn.pack(pady=5)

# History Frame (hidden initially)
history_frame = tk.Frame(frame_main, bg=BG_MAIN)

tk.Label(history_frame, text="Password History", 
         font=("Google Sans", 12, "bold"), bg=BG_MAIN, fg=ACCENT).pack(anchor="w")

history_scroll = tk.Scrollbar(history_frame)
history_scroll.pack(side="right", fill="y")

history_list = tk.Listbox(history_frame, width=50, height=6, 
                          yscrollcommand=history_scroll.set, font=("Google Sans", 10), 
                          bg="#FFFFFF", fg=FG_TEXT, selectbackground=ACCENT, relief="flat")
history_list.pack(side="left", fill="y")

history_scroll.config(command=history_list.yview)

# History visibility state
history_visible = False

root.mainloop()
