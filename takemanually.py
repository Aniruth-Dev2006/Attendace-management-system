import tkinter as tk
from tkinter import Message, Text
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

ts = time.time()
Date = datetime.datetime.fromtimestamp(ts).strftime("%Y_%m_%d")
timeStamp = datetime.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
Time = datetime.datetime.fromtimestamp(ts).strftime("%H:%M:%S")
Hour, Minute, Second = timeStamp.split(":")
d = {}
index = 0

####GUI for manually fill attendance
def manually_fill():
    global sb
    sb = tk.Tk()
    sb.iconbitmap("AMS.ico")
    sb.title("Manual Attendance - CLASS VISION")
    sb.geometry("600x400")
    sb.configure(background=PRIMARY_COLOR)
    sb.resizable(0, 0)

    def err_screen_for_subject():
        def ec_delete():
            ec.destroy()

        global ec
        ec = tk.Tk()
        ec.geometry("400x150")
        ec.iconbitmap("AMS.ico")
        ec.title("Warning!!")
        ec.configure(background=PRIMARY_COLOR)
        
        # Error icon
        error_icon = tk.Label(
            ec,
            text="⚠️",
            fg=HIGHLIGHT_COLOR,
            bg=PRIMARY_COLOR,
            font=("Arial", 24),
        ).pack(pady=(20, 10))
        
        tk.Label(
            ec,
            text="Please enter subject name!!!",
            fg=TEXT_COLOR,
            bg=PRIMARY_COLOR,
            font=("Segoe UI", 14, "bold"),
        ).pack()
        
        ok_btn = tk.Button(
            ec,
            text="OK",
            command=ec_delete,
            fg=TEXT_COLOR,
            bg=HIGHLIGHT_COLOR,
            width=10,
            height=1,
            activebackground="#c73e1d",
            font=("Segoe UI", 12, "bold"),
            relief=tkk.FLAT,
            cursor="hand2"
        )
        ok_btn.pack(pady=20)

    def fill_attendance():

        ##Create table for Attendance
        global subb
        subb = SUB_ENTRY.get()

        if subb == "":
            err_screen_for_subject()
        else:
            sb.destroy()
            MFW = tk.Tk()
            MFW.iconbitmap("AMS.ico")
            MFW.title("Manual Attendance of " + str(subb) + " - CLASS VISION")
            MFW.geometry("900x600")
            MFW.configure(background=PRIMARY_COLOR)
            MFW.resizable(0, 0)

            def del_errsc2():
                errsc2.destroy()

            def err_screen1():
                global errsc2
                errsc2 = tk.Tk()
                errsc2.geometry("400x150")
                errsc2.iconbitmap("AMS.ico")
                errsc2.title("Warning!!")
                errsc2.configure(background=PRIMARY_COLOR)
                
                # Error icon
                error_icon = tk.Label(
                    errsc2,
                    text="⚠️",
                    fg=HIGHLIGHT_COLOR,
                    bg=PRIMARY_COLOR,
                    font=("Arial", 24),
                ).pack(pady=(20, 10))
                
                tk.Label(
                    errsc2,
                    text="Please enter Student & Enrollment!!!",
                    fg=TEXT_COLOR,
                    bg=PRIMARY_COLOR,
                    font=("Segoe UI", 14, "bold"),
                ).pack()
                
                ok_btn = tk.Button(
                    errsc2,
                    text="OK",
                    command=del_errsc2,
                    fg=TEXT_COLOR,
                    bg=HIGHLIGHT_COLOR,
                    width=10,
                    height=1,
                    activebackground="#c73e1d",
                    font=("Segoe UI", 12, "bold"),
                    relief=tkk.FLAT,
                    cursor="hand2"
                )
                ok_btn.pack(pady=20)

            def testVal(inStr, acttyp):
                if acttyp == "1":  # insert
                    if not inStr.isdigit():
                        return False
                return True

            # Header
            header_frame = tk.Frame(MFW, bg=SECONDARY_COLOR, height=80)
            header_frame.pack(fill=tk.X)
            
            title_label = tk.Label(
                header_frame,
                text=f"📝 Manual Attendance - {subb}",
                bg=SECONDARY_COLOR,
                fg=HIGHLIGHT_COLOR,
                font=("Segoe UI", 20, "bold"),
            )
            title_label.place(x=300, y=25)
            
            # Main content frame
            content_frame = tk.Frame(MFW, bg=PRIMARY_COLOR)
            content_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=20)

            # Enrollment section
            ENR = tk.Label(
                content_frame,
                text="Enter Enrollment:",
                bg=PRIMARY_COLOR,
                fg=TEXT_COLOR,
                font=("Segoe UI", 14, "bold"),
            )
            ENR.pack(anchor=tk.W, pady=(0, 10))

            global ENR_ENTRY
            ENR_ENTRY = tk.Entry(
                content_frame,
                width=25,
                validate="key",
                bg=SECONDARY_COLOR,
                fg=TEXT_COLOR,
                font=("Segoe UI", 14),
                relief=tkk.FLAT,
                insertbackground=TEXT_COLOR
            )
            ENR_ENTRY["validatecommand"] = (ENR_ENTRY.register(testVal), "%P", "%d")
            ENR_ENTRY.pack(fill=tk.X, pady=(0, 20), ipady=10)

            def remove_enr():
                ENR_ENTRY.delete(first=0, last=22)

            # Student name section
            STU_NAME = tk.Label(
                content_frame,
                text="Enter Student Name:",
                bg=PRIMARY_COLOR,
                fg=TEXT_COLOR,
                font=("Segoe UI", 14, "bold"),
            )
            STU_NAME.pack(anchor=tk.W, pady=(0, 10))

            STUDENT_ENTRY = tk.Entry(
                content_frame, 
                width=25, 
                bg=SECONDARY_COLOR, 
                fg=TEXT_COLOR, 
                font=("Segoe UI", 14),
                relief=tkk.FLAT,
                insertbackground=TEXT_COLOR
            )
            STUDENT_ENTRY.pack(fill=tk.X, pady=(0, 20), ipady=10)

            def remove_student():
                STUDENT_ENTRY.delete(first=0, last=22)

            ####get important variable

            def enter_data_DB():
                global index
                global d
                ENROLLMENT = ENR_ENTRY.get()
                STUDENT = STUDENT_ENTRY.get()
                if ENROLLMENT == "":
                    err_screen1()
                elif STUDENT == "":
                    err_screen1()
                else:
                    if index == 0:
                        d = {
                            index: {"Enrollment": ENROLLMENT, "Name": STUDENT, Date: 1}
                        }
                        index += 1
                        ENR_ENTRY.delete(0, "end")
                        STUDENT_ENTRY.delete(0, "end")
                    else:
                        d[index] = {"Enrollment": ENROLLMENT, "Name": STUDENT, Date: 1}
                        index += 1
                        ENR_ENTRY.delete(0, "end")
                        STUDENT_ENTRY.delete(0, "end")
                    # TODO implement CSV code
                print(d)

            def create_csv():
                df = pd.DataFrame(d)
                csv_name = (
                    "Attendance(Manually)/"
                    + subb
                    + "_"
                    + Date
                    + "_"
                    + Hour
                    + "-"
                    + Minute
                    + "-"
                    + Second
                    + ".csv"
                )
                df.to_csv(csv_name)
                O = "CSV created Successfully"
                Notifi.configure(
                    text=O,
                    bg=HIGHLIGHT_COLOR,
                    fg=TEXT_COLOR,
                    width=35,
                    font=("Segoe UI", 12, "bold"),
                )
                Notifi.place(x=180, y=480)
                """import csv
                import tkinter

                root = tkinter.Tk()
                root.title("Attendance of " + subb)
                root.configure(background=PRIMARY_COLOR)
                with open(csv_name, newline="") as file:
                    reader = csv.reader(file)
                    r = 0

                    for col in reader:
                        c = 0
                        for row in col:
                            # i've added some styling
                            label = tkinter.Label(
                                root,
                                width=13,
                                height=1,
                                fg=TEXT_COLOR,
                                font=("Segoe UI", 12, "bold"),
                                bg=SECONDARY_COLOR,
                                text=row,
                                relief=tkk.FLAT,
                            )
                            label.grid(row=r, column=c)
                            c += 1
                        r += 1
                root.mainloop()"""

            # Notification label
            Notifi = tk.Label(
                content_frame,
                text="Ready to enter data...",
                bg=SECONDARY_COLOR,
                fg=SUBTEXT_COLOR,
                width=35,
                height=2,
                font=("Segoe UI", 11),
                relief=tkk.FLAT,
                anchor=tk.W
            )
            Notifi.pack(fill=tk.X, pady=(0, 30), ipady=10)

            # Buttons frame
            button_frame = tk.Frame(content_frame, bg=PRIMARY_COLOR)
            button_frame.pack(pady=20)

            # Clear buttons
            c1ear_enroll = tk.Button(
                button_frame,
                text="🗑️ Clear Enrollment",
                command=remove_enr,
                fg=TEXT_COLOR,
                bg=ACCENT_COLOR,
                width=15,
                height=1,
                activebackground="#1a4a6b",
                font=("Segoe UI", 12, "bold"),
                relief=tkk.FLAT,
                cursor="hand2"
            )
            c1ear_enroll.pack(side=tk.LEFT, padx=(0, 20))

            c1ear_student = tk.Button(
                button_frame,
                text="🗑️ Clear Name",
                command=remove_student,
                fg=TEXT_COLOR,
                bg=ACCENT_COLOR,
                width=15,
                height=1,
                activebackground="#1a4a6b",
                font=("Segoe UI", 12, "bold"),
                relief=tkk.FLAT,
                cursor="hand2"
            )
            c1ear_student.pack(side=tk.LEFT, padx=(0, 20))

            # Main action buttons
            action_frame = tk.Frame(content_frame, bg=PRIMARY_COLOR)
            action_frame.pack(pady=20)

            DATA_SUB = tk.Button(
                action_frame,
                text="📝 Enter Data",
                command=enter_data_DB,
                fg=TEXT_COLOR,
                bg=HIGHLIGHT_COLOR,
                width=18,
                height=2,
                activebackground="#c73e1d",
                font=("Segoe UI", 12, "bold"),
                relief=tkk.FLAT,
                cursor="hand2"
            )
            DATA_SUB.pack(side=tk.LEFT, padx=(0, 20))

            MAKE_CSV = tk.Button(
                action_frame,
                text="📊 Convert to CSV",
                command=create_csv,
                fg=TEXT_COLOR,
                bg=ACCENT_COLOR,
                width=18,
                height=2,
                activebackground="#1a4a6b",
                font=("Segoe UI", 12, "bold"),
                relief=tkk.FLAT,
                cursor="hand2"
            )
            MAKE_CSV.pack(side=tk.LEFT)
            
            # TODO remove check sheet
            def attf():
                import subprocess

                subprocess.Popen(
                    r'explorer /select,"C:/Users/patel/OneDrive/Documents/E/FBAS/Attendance(Manually)"'
                )

            attf = tk.Button(
                content_frame,
                text="📋 Check Sheets",
                command=attf,
                fg=TEXT_COLOR,
                bg=ACCENT_COLOR,
                width=15,
                height=1,
                activebackground="#1a4a6b",
                font=("Segoe UI", 12, "bold"),
                relief=tkk.FLAT,
                cursor="hand2"
            )
            attf.pack(pady=20)

            MFW.mainloop()

    # Header
    header_frame = tk.Frame(sb, bg=SECONDARY_COLOR, height=80)
    header_frame.pack(fill=tk.X)
    
    title_label = tk.Label(
        header_frame,
        text="📝 Manual Attendance Entry",
        bg=SECONDARY_COLOR,
        fg=HIGHLIGHT_COLOR,
        font=("Segoe UI", 20, "bold"),
    )
    title_label.place(x=180, y=25)
    
    # Main content frame
    content_frame = tk.Frame(sb, bg=PRIMARY_COLOR)
    content_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=30)

    # Subject input section
    SUB = tk.Label(
        content_frame,
        text="Subject Name:",
        bg=PRIMARY_COLOR,
        fg=TEXT_COLOR,
        font=("Segoe UI", 14, "bold"),
    )
    SUB.pack(anchor=tk.W, pady=(0, 10))

    global SUB_ENTRY

    SUB_ENTRY = tk.Entry(
        content_frame, 
        width=25, 
        bg=SECONDARY_COLOR, 
        fg=TEXT_COLOR, 
        font=("Segoe UI", 16),
        relief=tkk.FLAT,
        insertbackground=TEXT_COLOR
    )
    SUB_ENTRY.pack(fill=tk.X, pady=(0, 30), ipady=12)

    # Fill attendance button
    fill_manual_attendance = tk.Button(
        content_frame,
        text="�� Fill Attendance",
        command=fill_attendance,
        fg=TEXT_COLOR,
        bg=HIGHLIGHT_COLOR,
        width=20,
        height=2,
        activebackground="#c73e1d",
        font=("Segoe UI", 14, "bold"),
        relief=tkk.FLAT,
        cursor="hand2"
    )
    fill_manual_attendance.pack(pady=20)
    
    sb.mainloop()
