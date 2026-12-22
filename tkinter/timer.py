import datetime as dt
import customtkinter as ctk

ctk.set_appearance_mode("dark")
bg_main = "#0B0B0D"
bg_card = "#151518"
bg_btn = "#1D1D21"
accent = "#DDFB56"
gray = "#8C8C94"
white = "#F4F4F5"
black = "#111111"

window = ctk.CTk()
window.title("Timer")
window.geometry("800x600")
window.resizable(False, False)
window.configure(fg_color=bg_main)

left_sec = 0
timer_id = None

def open_clock():
    frame_timer.pack_forget()
    frame_clock.pack(fill="both", expand=True, padx=24, pady=(0, 12))


def open_timer():
    frame_clock.pack_forget()
    frame_timer.pack(fill="both", expand=True, padx=24, pady=(0, 12))


def update_clock():
    now = dt.datetime.now()
    label_time.configure(text=now.strftime("%H:%M:%S"))
    label_date.configure(text=now.strftime("%d.%m.%Y"))
    window.after(1000, update_clock)


def start_timer():
    global left_sec, timer_id

    if timer_id is not None:
        return

    try:
        mins = int(int_min.get())
        secs = int(int_sec.get())
    except ValueError:
        label_status.configure(text="Введи числа!", text_color="#F87171")
        return

    left_sec = mins * 60 + secs
    if left_sec <= 0:
        label_status.configure(text="Поставьте время больше 0", text_color="#F87171")
        return

    label_status.configure(text="Идет отсчет...", text_color=accent)
    tick_timer()


def tick_timer():
    global left_sec, timer_id

    mins = left_sec // 60
    secs = left_sec % 60
    label_timer.configure(text=f"{mins:02d}:{secs:02d}")

    if left_sec == 0:
        timer_id = None
        window.bell()
        label_status.configure(text="Время вышло!", text_color="#34D399")
        return

    left_sec -= 1
    timer_id = window.after(1000, tick_timer)


def reset_timer():
    global left_sec, timer_id

    if timer_id is not None:
        window.after_cancel(timer_id)
        timer_id = None

    left_sec = 0
    label_timer.configure(text="00:00")
    label_status.configure(text="Сброшено!", text_color=gray)


menu = ctk.CTkFrame(window, fg_color=bg_card, corner_radius=16)
menu.pack(fill="x", padx=24, pady=(24, 14))

b1 = ctk.CTkButton(
    menu,
    text="Часы",
    fg_color=bg_btn,
    text_color=white,
    command=open_clock,
)
b1.pack(side="left", expand=True, padx=4, pady=4)

b2 = ctk.CTkButton(
    menu,
    text="Таймер",
    fg_color=bg_btn,
    text_color=white,
    command=open_timer,
)
b2.pack(side="left", expand=True, padx=4, pady=4)


frame_clock = ctk.CTkFrame(window, fg_color=bg_card, corner_radius=24)

ctk.CTkLabel(
    frame_clock,
    text="Время сейчас:",
    font=("Arial", 16),
    text_color=gray,
).pack(pady=(80, 6))

label_time = ctk.CTkLabel(
    frame_clock,
    text="00:00:00",
    font=("Arial", 54, "bold"),
    text_color=white,
)
label_time.pack(pady=(0, 8))

label_date = ctk.CTkLabel(
    frame_clock,
    text="01.01.2026",
    font=("Arial", 18),
    text_color=gray,
)
label_date.pack()


frame_timer = ctk.CTkFrame(window, fg_color=bg_card, corner_radius=24)

inputs = ctk.CTkFrame(frame_timer, fg_color="transparent")
inputs.pack(pady=(50, 10))

int_min = ctk.CTkEntry(
    inputs,
    width=75,
    height=46,
    justify="center",
    fg_color=bg_btn,
    border_width=0,
    font=("Arial", 18, "bold"),
)
int_min.pack(side="left", padx=6)
int_min.insert(0, "00")

ctk.CTkLabel(
    inputs,
    text=":",
    font=("Arial", 22, "bold"),
    text_color=gray,
).pack(side="left")

int_sec = ctk.CTkEntry(
    inputs,
    width=75,
    height=46,
    justify="center",
    fg_color=bg_btn,
    border_width=0,
    font=("Arial", 18, "bold"),
)
int_sec.pack(side="left", padx=6)
int_sec.insert(0, "10")

label_timer = ctk.CTkLabel(
    frame_timer,
    text="00:10",
    font=("Arial", 52, "bold"),
    text_color=white,
)
label_timer.pack(pady=(8, 4))

label_status = ctk.CTkLabel(
    frame_timer,
    text="Готов к запуску",
    font=("Arial", 13),
    text_color=gray,
)
label_status.pack(pady=(0, 26))

btns = ctk.CTkFrame(frame_timer, fg_color="transparent")
btns.pack()

b3 = ctk.CTkButton(
    btns,
    text="Старт",
    width=120,
    height=42,
    corner_radius=20,
    fg_color=accent,
    text_color=black,
    command=start_timer,
)
b3.pack(side="left", padx=6)

b4 = ctk.CTkButton(
    btns,
    text="Сброс",
    width=120,
    height=42,
    corner_radius=20,
    fg_color=bg_btn,
    command=reset_timer,
)
b4.pack(side="left", padx=6)


footer = ctk.CTkLabel(
    window,
    text="Проект сделали: Мельников Я. & Архипов М.",
    font=("Arial", 11),
    text_color=gray,
)
footer.pack(pady=(0, 14))

open_clock()
update_clock()
window.mainloop()