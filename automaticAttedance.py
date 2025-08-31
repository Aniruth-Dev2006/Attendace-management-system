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
import tkinter.ttk as tkk
import tkinter.font as font

# Custom colors to match main UI
PRIMARY_COLOR = "#1a1a2e"
SECONDARY_COLOR = "#16213e"
ACCENT_COLOR = "#0f3460"
HIGHLIGHT_COLOR = "#e94560"
TEXT_COLOR = "#ffffff"
SUBTEXT_COLOR = "#a8a8a8"

haarcasecade_path = "haarcascade_frontalface_default.xml"
trainimagelabel_path = (
    "TrainingImageLabel\\Trainner.yml"
)
trainimage_path = "TrainingImage"
studentdetail_path = (
    "StudentDetails\\studentdetails.csv"
)
attendance_path = "Attendance"

# for choose subject and fill attendance
def subjectChoose(text_to_speech):
    def FillAttendance():
        sub = tx.get()
        now = time.time()
        future = now + 20
        print(now)
        print(future)
        if sub == "":
            t = "Please enter the subject name!!!"
            text_to_speech(t)
        else:
            try:
                recognizer = cv2.face.LBPHFaceRecognizer_create()
                try:
                    recognizer.read(trainimagelabel_path)
                except:
                    e = "Model not found,please train model"
                    Notifica.configure(
                        text=e,
                        bg=HIGHLIGHT_COLOR,
                        fg=TEXT_COLOR,
                        width=33,
                        font=("Segoe UI", 12, "bold"),
                    )
                    Notifica.place(x=20, y=250)
                    text_to_speech(e)
                facecasCade = cv2.CascadeClassifier(haarcasecade_path)
                df = pd.read_csv(studentdetail_path)
                cam = cv2.VideoCapture(0)
                font = cv2.FONT_HERSHEY_SIMPLEX
                col_names = ["Enrollment", "Name"]
                attendance = pd.DataFrame(columns=col_names)
                while True:
                    ___, im = cam.read()
                    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
                    faces = facecasCade.detectMultiScale(gray, 1.2, 5)
                    for (x, y, w, h) in faces:
                        global Id

                        Id, conf = recognizer.predict(gray[y : y + h, x : x + w])
                        if conf < 70:
                            print(conf)
                            global Subject
                            global aa
                            global date
                            global timeStamp
                            Subject = tx.get()
                            ts = time.time()
                            date = datetime.datetime.fromtimestamp(ts).strftime(
                                "%Y-%m-%d"
                            )
                            timeStamp = datetime.datetime.fromtimestamp(ts).strftime(
                                "%H:%M:%S"
                            )
                            aa = df.loc[df["Enrollment"] == Id]["Name"].values
                            global tt
                            tt = str(Id) + "-" + aa
                            # En='1604501160'+str(Id)
                            attendance.loc[len(attendance)] = [
                                Id,
                                aa,
                            ]
                            cv2.rectangle(im, (x, y), (x + w, y + h), (0, 260, 0), 4)
                            cv2.putText(
                                im, str(tt), (x + h, y), font, 1, (255, 255, 0,), 4
                            )
                        else:
                            Id = "Unknown"
                            tt = str(Id)
                            cv2.rectangle(im, (x, y), (x + w, y + h), (0, 25, 255), 7)
                            cv2.putText(
                                im, str(tt), (x + h, y), font, 1, (0, 25, 255), 4
                            )
                    if time.time() > future:
                        break

                    attendance = attendance.drop_duplicates(
                        ["Enrollment"], keep="first"
                    )
                    cv2.imshow("Filling Attendance...", im)
                    key = cv2.waitKey(30) & 0xFF
                    if key == 27:
                        break

                ts = time.time()
                print(aa)
                # attendance["date"] = date
                # attendance["Attendance"] = "P"
                attendance[date] = 1
                date = datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d")
                timeStamp = datetime.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
                Hour, Minute, Second = timeStamp.split(":")
                # fileName = "Attendance/" + Subject + ".csv"
                path = os.path.join(attendance_path, Subject)
                if not os.path.exists(path):
                    os.makedirs(path)
                fileName = (
                    f"{path}/"
                    + Subject
                    + "_"
                    + date
                    + "_"
                    + Hour
                    + "-"
                    + Minute
                    + "-"
                    + Second
                    + ".csv"
                )
                attendance = attendance.drop_duplicates(["Enrollment"], keep="first")
                print(attendance)
                attendance.to_csv(fileName, index=False)

                m = "Attendance Filled Successfully of " + Subject
                Notifica.configure(
                    text=m,
                    bg=HIGHLIGHT_COLOR,
                    fg=TEXT_COLOR,
                    width=33,
                    relief=FLAT,
                    bd=0,
                    font=("Segoe UI", 12, "bold"),
                )
                text_to_speech(m)

                Notifica.place(x=20, y=250)

                cam.release()
                cv2.destroyAllWindows()

                import csv
                import tkinter

                root = tkinter.Tk()
                root.title("Attendance of " + Subject)
                root.configure(background=PRIMARY_COLOR)
                cs = os.path.join(path, fileName)
                print(cs)
                with open(cs, newline="") as file:
                    reader = csv.reader(file)
                    r = 0

                    for col in reader:
                        c = 0
                        for row in col:

                            label = tkinter.Label(
                                root,
                                width=10,
                                height=1,
                                fg=TEXT_COLOR,
                                font=("Segoe UI", 12, "bold"),
                                bg=SECONDARY_COLOR,
                                text=row,
                                relief=FLAT,
                            )
                            label.grid(row=r, column=c)
                            c += 1
                        r += 1
                root.mainloop()
                print(attendance)
            except:
                f = "No Face found for attendance"
                text_to_speech(f)
                cv2.destroyAllWindows()

    ###windo is frame for subject chooser
    subject = Tk()
    subject.title("Take Attendance - CLASS VISION")
    subject.geometry("700x500")
    subject.resizable(0, 0)
    subject.configure(background=PRIMARY_COLOR)
    
    # Header
    header_frame = tk.Frame(subject, bg=SECONDARY_COLOR, height=80)
    header_frame.pack(fill=X)
    
    title_label = tk.Label(
        header_frame,
        text="📚 Take Automatic Attendance",
        bg=SECONDARY_COLOR,
        fg=HIGHLIGHT_COLOR,
        font=("Segoe UI", 20, "bold"),
    )
    title_label.place(x=200, y=25)
    
    # Main content frame
    content_frame = tk.Frame(subject, bg=PRIMARY_COLOR)
    content_frame.pack(fill=BOTH, expand=True, padx=40, pady=30)
    
    # Subject input section
    sub_label = tk.Label(
        content_frame,
        text="Subject Name:",
        bg=PRIMARY_COLOR,
        fg=TEXT_COLOR,
        font=("Segoe UI", 14, "bold"),
    )
    sub_label.pack(anchor=W, pady=(0, 10))
    
    tx = tk.Entry(
        content_frame,
        width=20,
        bd=0,
        bg=SECONDARY_COLOR,
        fg=TEXT_COLOR,
        relief=FLAT,
        font=("Segoe UI", 16),
        insertbackground=TEXT_COLOR
    )
    tx.pack(fill=X, pady=(0, 30), ipady=12)
    
    # Notification label
    Notifica = tk.Label(
        content_frame,
        text="Ready to take attendance...",
        bg=SECONDARY_COLOR,
        fg=SUBTEXT_COLOR,
        width=35,
        height=2,
        font=("Segoe UI", 11),
        relief=FLAT,
        anchor=W
    )
    Notifica.pack(fill=X, pady=(0, 30), ipady=10)
    
    # Main action button - Automatic Attendance
    main_button_frame = tk.Frame(content_frame, bg=PRIMARY_COLOR)
    main_button_frame.pack(pady=(0, 20))
    
    # Automatic Attendance button (Primary action)
    auto_attendance_btn = tk.Button(
        main_button_frame,
        text="🤖 START AUTOMATIC ATTENDANCE",
        command=FillAttendance,
        bd=0,
        font=("Segoe UI", 16, "bold"),
        bg=HIGHLIGHT_COLOR,
        fg=TEXT_COLOR,
        height=3,
        width=25,
        relief=FLAT,
        cursor="hand2",
        activebackground="#d63384",
        activeforeground=TEXT_COLOR
    )
    auto_attendance_btn.pack(pady=10)
    
    # Secondary buttons frame
    secondary_buttons_frame = tk.Frame(content_frame, bg=PRIMARY_COLOR)
    secondary_buttons_frame.pack(pady=10)
    
    def Attf():
        sub = tx.get()
        if sub == "":
            t = "Please enter the subject name!!!"
            text_to_speech(t)
        else:
            os.startfile(
                f"Attendance\\{sub}"
            )

    # Button hover effects for responsive behavior
    def on_enter_check_sheets(event):
        attf.configure(bg="#2a5a8a", relief=RAISED, bd=2)
        attf.configure(font=("Segoe UI", 13, "bold"))
        
    def on_leave_check_sheets(event):
        attf.configure(bg=ACCENT_COLOR, relief=FLAT, bd=0)
        attf.configure(font=("Segoe UI", 12, "bold"))
        
    def on_enter_fill_attendance(event):
        fill_a.configure(bg="#2a5a8a", relief=RAISED, bd=2)
        fill_a.configure(font=("Segoe UI", 13, "bold"))
        
    def on_leave_fill_attendance(event):
        fill_a.configure(bg=ACCENT_COLOR, relief=FLAT, bd=0)
        fill_a.configure(font=("Segoe UI", 12, "bold"))

    # Check Sheets button with responsive effects
    attf = tk.Button(
        secondary_buttons_frame,
        text="📋 Check Sheets",
        command=Attf,
        bd=0,
        font=("Segoe UI", 12, "bold"),
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        height=2,
        width=15,
        relief=FLAT,
        cursor="hand2",
        activebackground="#2a5a8a",
        activeforeground=TEXT_COLOR
    )
    attf.pack(side=LEFT, padx=(0, 20))
    
    # Bind hover events for responsive behavior
    attf.bind("<Enter>", on_enter_check_sheets)
    attf.bind("<Leave>", on_leave_check_sheets)

    # Fill Attendance button with responsive effects (Alternative method)
    fill_a = tk.Button(
        secondary_buttons_frame,
        text="📊 Manual Fill",
        command=FillAttendance,
        bd=0,
        font=("Segoe UI", 12, "bold"),
        bg=ACCENT_COLOR,
        fg=TEXT_COLOR,
        height=2,
        width=15,
        relief=FLAT,
        cursor="hand2",
        activebackground="#2a5a8a",
        activeforeground=TEXT_COLOR
    )
    fill_a.pack(side=LEFT)
    
    # Bind hover events for responsive behavior
    fill_a.bind("<Enter>", on_enter_fill_attendance)
    fill_a.bind("<Leave>", on_leave_fill_attendance)
    
    subject.mainloop()
