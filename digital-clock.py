"""Clock + Stopwatch GUI.

Shows the current time (updates every second) and a simple stopwatch
timer with Start / Stop / Reset controls. The window remains open until
the user closes it or clicks Exit.
"""

import time
import tkinter as tk


def main():
    root = tk.Tk()
    root.title("Digital Clock & Timer")

    # Current time label (big)
    time_label = tk.Label(root, font=('calibri', 40, 'bold'), background='yellow', foreground='black')
    time_label.pack(anchor='center', padx=20, pady=(20, 10))

    def update_time():
        now = time.strftime('%H:%M:%S')
        time_label.config(text=now)
        time_label.after(1000, update_time)

    update_time()

    # Stopwatch / timer components
    timer_seconds = 0
    timer_running = False

    timer_label = tk.Label(root, text='Timer: 00:00', font=('calibri', 20), background='white', foreground='black')
    timer_label.pack(pady=(0, 10))

    def update_timer():
        nonlocal timer_seconds, timer_running
        if timer_running:
            timer_seconds += 1
            mins, secs = divmod(timer_seconds, 60)
            timer_label.config(text=f'Timer: {mins:02d}:{secs:02d}')
        root.after(1000, update_timer)

    def start_timer():
        nonlocal timer_running
        timer_running = True

    def stop_timer():
        nonlocal timer_running
        timer_running = False

    def reset_timer():
        nonlocal timer_seconds
        timer_seconds = 0
        timer_label.config(text='Timer: 00:00')

    update_timer()

    # Controls: Start / Stop / Reset / Exit
    controls = tk.Frame(root)
    controls.pack(pady=(10, 20))

    start_btn = tk.Button(controls, text='Start', width=8, command=start_timer)
    start_btn.pack(side='left', padx=6)

    stop_btn = tk.Button(controls, text='Stop', width=8, command=stop_timer)
    stop_btn.pack(side='left', padx=6)

    reset_btn = tk.Button(controls, text='Reset', width=8, command=reset_timer)
    reset_btn.pack(side='left', padx=6)

    exit_btn = tk.Button(controls, text='Exit', width=8, command=root.destroy)
    exit_btn.pack(side='left', padx=6)

    root.mainloop()


if __name__ == '__main__':
    main()
