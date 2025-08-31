import pandas as pd
from glob import glob
import os
import tkinter
import csv
import tkinter as tk
from tkinter import *

# Custom colors to match main UI
PRIMARY_COLOR = "#1a1a2e"
SECONDARY_COLOR = "#16213e"
ACCENT_COLOR = "#0f3460"
HIGHLIGHT_COLOR = "#e94560"
TEXT_COLOR = "#ffffff"
SUBTEXT_COLOR = "#a8a8a8"

def subjectchoose(text_to_speech):
    def calculate_attendance():
        Subject = tx.get()
        if Subject=="":
            t='Please enter the subject name.'
            text_to_speech(t)
    
        filenames = glob(
            f"Attendance\\{Subject}\\{Subject}*.csv"
        )
        df = [pd.read_csv(f) for f in filenames]
        newdf = df[0]
        for i in range(1, len(df)):
            newdf = newdf.merge(df[i], how="outer")
        newdf.fillna(0, inplace=True)
        newdf["Attendance"] = 0
        for i in range(len(newdf)):
            newdf["Attendance"].iloc[i] = str(int(round(newdf.iloc[i, 2:-1].mean() * 100)))+'%'
            #newdf.sort_values(by=['Enrollment'],inplace=True)
        newdf.to_csv(f"Attendance\\{Subject}\\attendance.csv", index=False)

        root = tkinter.Tk()
        root.title("Attendance of "+Subject)
        root.configure(background=PRIMARY_COLOR)
        cs = f"Attendance\\{Subject}\\attendance.csv"
        with open(cs) as file:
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
                        relief=tkinter.FLAT,
                    )
                    label.grid(row=r, column=c)
                    c += 1
                r += 1
        root.mainloop()
        print(newdf)

    subject = Tk()
    subject.title("View Attendance - CLASS VISION")
    subject.geometry("600x400")
    subject.resizable(0, 0)
    subject.configure(background=PRIMARY_COLOR)
    
    # Header
    header_frame = tk.Frame(subject, bg=SECONDARY_COLOR, height=80)
    header_frame.pack(fill=X)
    
    title_label = tk.Label(
        header_frame,
        text="📊 View Attendance Records",
        bg=SECONDARY_COLOR,
        fg=HIGHLIGHT_COLOR,
        font=("Segoe UI", 20, "bold"),
    )
    title_label.place(x=150, y=25)
    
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

    def Attf():
        sub = tx.get()
        if sub == "":
            t="Please enter the subject name!!!"
            text_to_speech(t)
        else:
            os.startfile(
            f"Attendance\\{sub}"
            )

    # Buttons frame
    button_frame = tk.Frame(content_frame, bg=PRIMARY_COLOR)
    button_frame.pack(pady=20)
    
    # Check Sheets button
    attf = tk.Button(
        button_frame,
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
        activebackground="#1a4a6b"
    )
    attf.pack(side=LEFT, padx=(0, 20))
    
    # Calculate Attendance button
    calc_btn = tk.Button(
        button_frame,
        text="📊 Calculate Attendance",
        command=calculate_attendance,
        bd=0,
        font=("Segoe UI", 12, "bold"),
        bg=HIGHLIGHT_COLOR,
        fg=TEXT_COLOR,
        height=2,
        width=18,
        relief=FLAT,
        cursor="hand2",
        activebackground="#c73e1d"
    )
    calc_btn.pack(side=LEFT)
    
    subject.mainloop()
