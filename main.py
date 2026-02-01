# Pomodoro Timer - Study/Work timer with breaks
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
SKY_BLUE = "#E0F7FA"
FONT_NAME = "Arial"

# Timer durations in minutes
WORK_MIN = 25  # Work session
SHORT_BREAK_MIN = 5  # Short break
LONG_BREAK_MIN = 20  # Long break

reps = 0  # Track completed sessions
timer = None  # Store timer ID for cancellation


# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    # Stop current timer countdown
    window.after_cancel(timer)

    # Reset display to starting state
    canvas.itemconfig(timer_text, text="00:00")
    label_1.config(text="Timer")
    checkmark_label.config(text="")

    # Reset session counter
    global reps
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps
    reps += 1  # Increase session count

    # Convert minutes to seconds for countdown
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    # Decide what type of session this is
    if reps % 8 == 0:  # Every 8th session = long break
        count_down(long_break_sec)
        label_1.config(text="Break", fg=RED)
    elif reps % 2 == 0:  # Even sessions = short break
        count_down(short_break_sec)
        label_1.config(text="Break", fg=PINK)
    else:  # Odd sessions = work session
        count_down(work_sec)
        label_1.config(text="Work", fg=GREEN)


# ---------------------------- WINDOW POP FUNCTION ------------------------------- #
def pop_window_to_front():
    # Bring timer window to front when session ends
    window.attributes('-topmost', True)  # Make window stay on top
    window.attributes('-topmost', False)  # Allow other windows on top again
    window.focus_force()  # Give focus to timer window
    window.lift()  # Bring window above others


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
import math


def count_down(count):
    # Convert seconds to minutes:seconds format
    count_min = math.floor(count / 60)
    count_sec = count % 60

    # Add leading zero for single-digit seconds
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    # Update timer display
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")

    # Continue countdown if time remains
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)  # Call again after 1 second
    else:
        # Countdown finished - session complete
        pop_window_to_front()  # Bring window to attention
        start_timer()  # Start next session automatically

        # Update checkmarks for completed work sessions
        marks = ""
        work_sessions = math.floor(reps / 2)  # Each work session = 2 reps (work+break)
        for _ in range(work_sessions):
            marks += "✔"  # Add checkmark for each work session
        checkmark_label.config(text=marks)


# ---------------------------- UI SETUP ------------------------------- #
from tkinter import *

# Create main window
window = Tk()
window.config(padx=80, pady=50, bg=SKY_BLUE)
window.title("Pomodoro Timer App")

# Timer title label
label_1 = Label(text="Timer", font=(FONT_NAME, 35, "bold"), fg=GREEN, bg=SKY_BLUE)
label_1.grid(row=0, column=1)

# Canvas for timer image and text
canvas = Canvas(width=200, height=224, bg=SKY_BLUE, highlightthickness=0)
Img = PhotoImage(file="stop_watch.png")
canvas.create_image(102, 112, image=Img)
timer_text = canvas.create_text(98, 126, text="00:00", font=(FONT_NAME, 25, 'bold'), fill="white")
canvas.grid(row=1, column=1)

# Control buttons
start_button = Button(text="Start", background="white", command=start_timer)
start_button.grid(row=2, column=0)
reset_button = Button(text="Reset", background="white", command=reset_timer)
reset_button.grid(row=2, column=2)

# Checkmarks for completed sessions
checkmark_label = Label(text="", font=("Arial", 20, "normal"), fg=GREEN, bg=SKY_BLUE)
checkmark_label.grid(row=3, column=1)

# Start the application
window.mainloop()