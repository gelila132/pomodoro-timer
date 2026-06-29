from operator import truediv
from tkinter import *
from tkinter.font import BOLD
import time
import math
PINK="#e2979c"
RED="#e7305b"
GREEN="#9bdeac"
YELLOW="#f7f5dd"
FONT_NAME="Courier"
WORK_MIN=25
SHORT_BREAK_MIN=5
LONG_BREAK_MIN=20
reps=0
timer=None
def reset_timer():
    window.after_cancel(timer)
    title_label.config(text="Timer",fg=GREEN)
    check_marks.config(text="")
    canvas.itemconfig(timer_text, text="00:00")

def start_timer():
    global reps
    reps+=1
    work_sec=WORK_MIN*60
    short_break_sec=SHORT_BREAK_MIN*60
    long_break_sec=LONG_BREAK_MIN*60

    if reps%2!=0 :
        count_down(work_sec)
        title_label.config(text="Work", fg=GREEN)
    elif reps%8==0:
        count_down(long_break_sec)
        title_label.config(text="Long Break",fg=RED)
    elif reps%2==0:
        count_down(short_break_sec)
        title_label.config(text="Short Break", fg=PINK)


def count_down(count):
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec<10:
        count_sec=f"0{count_sec}"
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer=window.after(1000, count_down,count-1)
    else:
        start_timer()
        mark=""
        work_sessions=math.floor(reps/2)
        for _ in range(work_sessions):
            mark+="✔"
        check_marks.config(text=mark)



window=Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50,bg=YELLOW)


canvas=Canvas(window,width=276,height=276,bg=YELLOW,highlightthickness=0)
photo_img=PhotoImage(file="tomato.png")
canvas.create_image(138,138,image=photo_img)
timer_text=canvas.create_text(138,170,text="00:00",fill="white",font=(FONT_NAME,35,BOLD))
title_label=Label(text="Timer",font=(FONT_NAME,40,BOLD),fg=GREEN,bg=YELLOW)
title_label.grid(row=0,column=1)
canvas.grid(row=1,column=1,padx=10,pady=10)
start_button=Button(text="Start",command=start_timer)
start_button.grid(row=2,column=0)
reset_button=Button(text="Reset",highlightthickness=0,command=reset_timer)
reset_button.grid(row=2,column=2)
check_marks=Label(fg=GREEN,bg=YELLOW)
check_marks.grid(row=3,column=1)

window.mainloop()