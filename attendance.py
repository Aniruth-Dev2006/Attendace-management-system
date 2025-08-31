import tkinter as tk
from tkinter import *
import os, cv2
import shutil
import csv
import numpy as np
from PIL import ImageTk, Image
import pandas as pd
import datetime
import time
import tkinter.font as font
import pyttsx3

# project module
import show_attendance
import takeImage
import trainImage
import automaticAttedance

# engine = pyttsx3.init()
# engine.say("Welcome!")
# engine.say("Please browse through your options..")
# engine.runAndWait()


def text_to_speech(user_text):
    engine = pyttsx3.init()
    engine.say(user_text)
    engine.runAndWait()


haarcasecade_path = "haarcascade_frontalface_default.xml"
trainimagelabel_path = (
    "./TrainingImageLabel/Trainner.yml"
)
trainimage_path = "/TrainingImage"
if not os.path.exists(trainimage_path):
    os.makedirs(trainimage_path)

studentdetail_path = (
    "./StudentDetails/studentdetails.csv"
)
attendance_path = "Attendance"

window = Tk()
window.title("CLASS VISION - Face Recognition Attendance System")
window.geometry("1280x720")
window.resizable(False, False)
dialog_title = "QUIT"
dialog_text = "Are you sure want to close?"
window.configure(background="#0f0f23")  # Modern dark blue theme

# Custom colors
PRIMARY_COLOR = "#1a1a2e"
SECONDARY_COLOR = "#16213e"
ACCENT_COLOR = "#0f3460"
HIGHLIGHT_COLOR = "#e94560"
TEXT_COLOR = "#ffffff"
SUBTEXT_COLOR = "#a8a8a8"

# to destroy screen
def del_sc1():
    sc1.destroy()


# error message for name and no
def err_screen():
    global sc1
    sc1 = tk.Tk()
    sc1.geometry("450x150")
    sc1.iconbitmap("AMS.ico")
    sc1.title("Warning!!")
    sc1.configure(background=PRIMARY_COLOR)
    sc1.resizable(0, 0)
    
    # Error icon
    error_icon = tk.Label(
        sc1,
        text="⚠️",
        fg=HIGHLIGHT_COLOR,
        bg=PRIMARY_COLOR,
        font=("Arial", 24),
    ).pack(pady=(20, 10))
    
    tk.Label(
        sc1,
        text="Enrollment & Name required!!!",
        fg=TEXT_COLOR,
        bg=PRIMARY_COLOR,
        font=("Segoe UI", 16, "bold"),
    ).pack()
    
    # Modern button
    ok_btn = tk.Button(
        sc1,
        text="OK",
        command=del_sc1,
        fg=TEXT_COLOR,
        bg=HIGHLIGHT_COLOR,
        width=10,
        height=1,
        activebackground="#c73e1d",
        font=("Segoe UI", 12, "bold"),
        relief=FLAT,
        cursor="hand2"
    )
    ok_btn.pack(pady=20)

def testVal(inStr, acttyp):
    if acttyp == "1":  # insert
        if not inStr.isdigit():
            return False
    return True

# Header section with gradient effect
header_frame = tk.Frame(window, bg=PRIMARY_COLOR, height=120)
header_frame.pack(fill=X, pady=(0, 20))

# Logo and title
logo = Image.open("UI_Image/0001.png")
logo = logo.resize((60, 57), Image.LANCZOS)
logo1 = ImageTk.PhotoImage(logo)

logo_label = tk.Label(header_frame, image=logo1, bg=PRIMARY_COLOR)
logo_label.place(x=50, y=30)

title_label = tk.Label(
    header_frame, 
    text="CLASS VISION", 
    bg=PRIMARY_COLOR, 
    fg=HIGHLIGHT_COLOR, 
    font=("Segoe UI", 32, "bold")
)
title_label.place(x=130, y=35)

subtitle_label = tk.Label(
    header_frame,
    text="AI-Powered Face Recognition Attendance System",
    bg=PRIMARY_COLOR,
    fg=SUBTEXT_COLOR,
    font=("Segoe UI", 14)
)
subtitle_label.place(x=130, y=75)

# Welcome message
welcome_frame = tk.Frame(window, bg=SECONDARY_COLOR, relief=FLAT, bd=0)
welcome_frame.pack(fill=X, padx=50, pady=(0, 40))

welcome_label = tk.Label(
    welcome_frame,
    text="Welcome to CLASS VISION",
    bg=SECONDARY_COLOR,
    fg=TEXT_COLOR,
    font=("Segoe UI", 28, "bold"),
    pady=20
)
welcome_label.pack()

# Feature icons section - Fixed layout
icons_frame = tk.Frame(window, bg=window.cget("bg"))
icons_frame.pack(pady=(0, 20))

# Register icon
ri = Image.open("UI_Image/register.png")
ri = ri.resize((120, 120), Image.LANCZOS)
r = ImageTk.PhotoImage(ri)
label1 = Label(icons_frame, image=r, bg=window.cget("bg"))
label1.image = r
label1.pack(side=LEFT, padx=(100, 0))

# Verify icon
vi = Image.open("UI_Image/verifyy.png")
vi = vi.resize((120, 120), Image.LANCZOS)
v = ImageTk.PhotoImage(vi)
label3 = Label(icons_frame, image=v, bg=window.cget("bg"))
label3.image = v
label3.pack(side=LEFT, padx=(200, 0))

# Attendance icon
ai = Image.open("UI_Image/attendance.png")
ai = ai.resize((120, 120), Image.LANCZOS)
a = ImageTk.PhotoImage(ai)
label2 = Label(icons_frame, image=a, bg=window.cget("bg"))
label2.image = a
label2.pack(side=LEFT, padx=(200, 0))

# Feature labels frame
labels_frame = tk.Frame(window, bg=window.cget("bg"))
labels_frame.pack(pady=(0, 30))

tk.Label(labels_frame, text="Register Student", bg=window.cget("bg"), fg=TEXT_COLOR, font=("Segoe UI", 14, "bold")).pack(side=LEFT, padx=(100, 0))
tk.Label(labels_frame, text="Take Attendance", bg=window.cget("bg"), fg=TEXT_COLOR, font=("Segoe UI", 14, "bold")).pack(side=LEFT, padx=(200, 0))
tk.Label(labels_frame, text="View Records", bg=window.cget("bg"), fg=TEXT_COLOR, font=("Segoe UI", 14, "bold")).pack(side=LEFT, padx=(200, 0))

def TakeImageUI():
    ImageUI = Tk()
    ImageUI.title("Register New Student - CLASS VISION")
    ImageUI.geometry("800x600")
    ImageUI.configure(background=PRIMARY_COLOR)
    ImageUI.resizable(0, 0)
    
    # Header
    header_img = tk.Frame(ImageUI, bg=SECONDARY_COLOR, height=80)
    header_img.pack(fill=X)
    
    title_img = tk.Label(
        header_img, 
        text="Register Your Face", 
        bg=SECONDARY_COLOR, 
        fg=HIGHLIGHT_COLOR, 
        font=("Segoe UI", 24, "bold")
    )
    title_img.place(x=280, y=20)

    # Main content frame
    content_frame = tk.Frame(ImageUI, bg=PRIMARY_COLOR)
    content_frame.pack(fill=BOTH, expand=True, padx=40, pady=20)

    # Heading
    heading_label = tk.Label(
        content_frame,
        text="Enter Student Details",
        bg=PRIMARY_COLOR,
        fg=TEXT_COLOR,
        font=("Segoe UI", 18, "bold")
    )
    heading_label.pack(pady=(0, 30))

    # Form fields
    # Enrollment No
    lbl1 = tk.Label(
        content_frame,
        text="Enrollment No:",
        bg=PRIMARY_COLOR,
        fg=TEXT_COLOR,
        font=("Segoe UI", 12, "bold")
    )
    lbl1.pack(anchor=W, pady=(0, 5))
    
    txt1 = tk.Entry(
        content_frame,
        width=25,
        bd=0,
        validate="key",
        bg=SECONDARY_COLOR,
        fg=TEXT_COLOR,
        relief=FLAT,
        font=("Segoe UI", 14),
        insertbackground=TEXT_COLOR
    )
    txt1.pack(fill=X, pady=(0, 20), ipady=10)
    txt1["validatecommand"] = (txt1.register(testVal), "%P", "%d")

    # Name
    lbl2 = tk.Label(
        content_frame,
        text="Full Name:",
        bg=PRIMARY_COLOR,
        fg=TEXT_COLOR,
        font=("Segoe UI", 12, "bold")
    )
    lbl2.pack(anchor=W, pady=(0, 5))
    
    txt2 = tk.Entry(
        content_frame,
        width=25,
        bd=0,
        bg=SECONDARY_COLOR,
        fg=TEXT_COLOR,
        relief=FLAT,
        font=("Segoe UI", 14),
        insertbackground=TEXT_COLOR
    )
    txt2.pack(fill=X, pady=(0, 20), ipady=10)

    # Notification
    lbl3 = tk.Label(
        content_frame,
        text="Status:",
        bg=PRIMARY_COLOR,
        fg=TEXT_COLOR,
        font=("Segoe UI", 12, "bold")
    )
    lbl3.pack(anchor=W, pady=(0, 5))

    message = tk.Label(
        content_frame,
        text="Ready to capture images...",
        width=40,
        height=2,
        bd=0,
        bg=SECONDARY_COLOR,
        fg=SUBTEXT_COLOR,
        relief=FLAT,
        font=("Segoe UI", 11),
        anchor=W
    )
    message.pack(fill=X, pady=(0, 30), ipady=10, padx=(0, 0))

    def take_image():
        l1 = txt1.get()
        l2 = txt2.get()
        takeImage.TakeImage(
            l1,
            l2,
            haarcasecade_path,
            trainimage_path,
            message,
            err_screen,
            text_to_speech,
        )
        txt1.delete(0, "end")
        txt2.delete(0, "end")

    # Button frame
    button_frame = tk.Frame(content_frame, bg=PRIMARY_COLOR)
    button_frame.pack(pady=20)

    # Take Image button
    takeImg = tk.Button(
        button_frame,
        text="📷 Take Image",
        command=take_image,
        bd=0,
        font=("Segoe UI", 12, "bold"),
        bg=HIGHLIGHT_COLOR,
        fg=TEXT_COLOR,
        height=2,
        width=15,
        relief=FLAT,
        cursor="hand2",
        activebackground="#c73e1d"
    )
    takeImg.pack(side=LEFT, padx=(0, 20))

    def train_image():
        trainImage.TrainImage(
            haarcasecade_path,
            trainimage_path,
            trainimagelabel_path,
            message,
            text_to_speech,
        )

    # Train Image button
    trainImg = tk.Button(
        button_frame,
        text="🤖 Train Model",
        command=train_image,
        bd=0,
        font=("Segoe UI", 12, "bold"),
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        height=2,
        width=15,
        relief=FLAT,
        cursor="hand2",
        activebackground="#1a4a6b"
    )
    trainImg.pack(side=LEFT)

# Main action buttons - Fixed layout with responsive features
buttons_frame = tk.Frame(window, bg=window.cget("bg"))
buttons_frame.pack(pady=(0, 40))

# Button hover effects for responsive behavior
def on_enter_register(event):
    register_btn.configure(bg="#d63384", relief=RAISED, bd=2)
    register_btn.configure(font=("Segoe UI", 15, "bold"))
    
def on_leave_register(event):
    register_btn.configure(bg=HIGHLIGHT_COLOR, relief=FLAT, bd=0)
    register_btn.configure(font=("Segoe UI", 14, "bold"))

def on_enter_attendance(event):
    attendance_btn.configure(bg="#2a5a8a", relief=RAISED, bd=2)
    attendance_btn.configure(font=("Segoe UI", 15, "bold"))
    
def on_leave_attendance(event):
    attendance_btn.configure(bg=ACCENT_COLOR, relief=FLAT, bd=0)
    attendance_btn.configure(font=("Segoe UI", 14, "bold"))

def on_enter_view(event):
    view_btn.configure(bg="#2a5a8a", relief=RAISED, bd=2)
    view_btn.configure(font=("Segoe UI", 15, "bold"))
    
def on_leave_view(event):
    view_btn.configure(bg=ACCENT_COLOR, relief=FLAT, bd=0)
    view_btn.configure(font=("Segoe UI", 14, "bold"))

def on_enter_exit(event):
    exit_btn.configure(bg="#c82333", relief=RAISED, bd=2)
    exit_btn.configure(font=("Segoe UI", 15, "bold"))
    
def on_leave_exit(event):
    exit_btn.configure(bg="#dc3545", relief=FLAT, bd=0)
    exit_btn.configure(font=("Segoe UI", 14, "bold"))

# Register button
register_btn = tk.Button(
    buttons_frame,
    text="👤 Register New Student",
    command=TakeImageUI,
    bd=0,
    font=("Segoe UI", 14, "bold"),
    bg=HIGHLIGHT_COLOR,
    fg=TEXT_COLOR,
    height=2,
    width=20,
    relief=FLAT,
    cursor="hand2",
    activebackground="#d63384",
    activeforeground=TEXT_COLOR
)
register_btn.pack(side=LEFT, padx=(100, 0))

# Bind hover events for responsive behavior
register_btn.bind("<Enter>", on_enter_register)
register_btn.bind("<Leave>", on_leave_register)

def automatic_attedance():
    automaticAttedance.subjectChoose(text_to_speech)

# Take Attendance button
attendance_btn = tk.Button(
    buttons_frame,
    text="📊 Take Attendance",
    command=automatic_attedance,
    bd=0,
    font=("Segoe UI", 14, "bold"),
    bg=ACCENT_COLOR,
    fg=TEXT_COLOR,
    height=2,
    width=20,
    relief=FLAT,
    cursor="hand2",
    activebackground="#2a5a8a",
    activeforeground=TEXT_COLOR
)
attendance_btn.pack(side=LEFT, padx=(100, 0))

# Bind hover events for responsive behavior
attendance_btn.bind("<Enter>", on_enter_attendance)
attendance_btn.bind("<Leave>", on_leave_attendance)

def view_attendance():
    show_attendance.subjectchoose(text_to_speech)

# View Attendance button
view_btn = tk.Button(
    buttons_frame,
    text="📋 View Attendance",
    command=view_attendance,
    bd=0,
    font=("Segoe UI", 14, "bold"),
    bg=ACCENT_COLOR,
    fg=TEXT_COLOR,
    height=2,
    width=20,
    relief=FLAT,
    cursor="hand2",
    activebackground="#2a5a8a",
    activeforeground=TEXT_COLOR
)
view_btn.pack(side=LEFT, padx=(100, 0))

# Bind hover events for responsive behavior
view_btn.bind("<Enter>", on_enter_view)
view_btn.bind("<Leave>", on_leave_view)

# Exit button
exit_btn = tk.Button(
    window,
    text="🚪 EXIT",
    bd=0,
    command=quit,
    font=("Segoe UI", 14, "bold"),
    bg="#dc3545",
    fg=TEXT_COLOR,
    height=2,
    width=15,
    relief=FLAT,
    cursor="hand2",
    activebackground="#c82333",
    activeforeground=TEXT_COLOR
)
exit_btn.pack(side=BOTTOM, pady=20)

# Bind hover events for responsive behavior
exit_btn.bind("<Enter>", on_enter_exit)
exit_btn.bind("<Leave>", on_leave_exit)

window.mainloop()
