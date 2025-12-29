from tkinter import Tk, Canvas
import time
import colorsys
import sys

# -------- Tick Sound --------
if sys.platform.startswith("win"):
    import winsound
    def tick():
        winsound.Beep(1200, 40)
else:
    def tick():
        print("\a", end="")

# -------- Window Setup --------
app = Tk()
app.title("Neon Digital Clock")
app.attributes("-fullscreen", True)
app.configure(bg="black")

app.bind("<Escape>", lambda e: app.attributes("-fullscreen", False))

# -------- 12 / 24 Toggle --------
is_24_hour = True
def toggle_format(event=None):
    global is_24_hour
    is_24_hour = not is_24_hour

app.bind("t", toggle_format)
app.bind("T", toggle_format)

# -------- Canvas --------
canvas = Canvas(app, bg="black", highlightthickness=0)
canvas.pack(fill="both", expand=True)

# -------- Animated Background --------
hue = 0.0
def animated_background():
    global hue
    hue = (hue + 0.002) % 1.0
    r, g, b = colorsys.hsv_to_rgb(hue, 0.4, 0.15)
    bg = f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"
    canvas.configure(bg=bg)
    app.configure(bg=bg)
    canvas.after(40, animated_background)

# -------- Smooth Clock --------
last_second = -1

def neon_clock():
    global last_second
    canvas.delete("clock")

    now = time.time()
    t = time.localtime(now)
    ms = int((now - int(now)) * 100)

    if is_24_hour:
        time_text = time.strftime("%H:%M:%S", t) + f".{ms:02d}"
    else:
        time_text = time.strftime("%I:%M:%S", t) + f".{ms:02d} " + time.strftime("%p", t)

    date_text = time.strftime("%A, %d %B %Y", t)

    # Tick once per second
    if t.tm_sec != last_second:
        tick()
        last_second = t.tm_sec

    w, h = canvas.winfo_width(), canvas.winfo_height()
    x, y = w // 2, h // 2

    glow_colors = ["#00ffff", "#00ccff", "#0099ff", "#0066ff"]

    # Time glow
    for c in glow_colors:
        canvas.create_text(
            x, y,
            text=time_text,
            font=("Boulder", 140, "bold"),
            fill=c,
            tags="clock"
        )

    canvas.create_text(
        x, y,
        text=time_text,
        font=("Boulder", 140, "bold"),
        fill="white",
        tags="clock"
    )

    # Date glow
    for c in glow_colors:
        canvas.create_text(
            x, y + 130,
            text=date_text,
            font=("Arial", 36, "bold"),
            fill=c,
            tags="clock"
        )

    canvas.create_text(
        x, y + 130,
        text=date_text,
        font=("Arial", 36, "bold"),
        fill="white",
        tags="clock"
    )

    canvas.after(40, neon_clock)  # ~25 FPS

animated_background()
neon_clock()
app.mainloop()
def main():
    # Read two integers from the user
    try:
        num1 = int(input("Enter the first integer: "))
        num2 = int(input("Enter the second integer: "))
    except ValueError:
        print("Please enter valid integers.")
        return

    # Perform arithmetic operations
    addition = num1 + num2
    subtraction = num1 - num2
    multiplication = num1 * num2

    # Handle division by zero
    if num2 != 0:
        division = num1 / num2
    else:
        division = "undefined (division by zero)"

    # Display the results
    print(f"Addition: {num1} + {num2} = {addition}")
    print(f"Subtraction: {num1} - {num2} = {subtraction}")
    print(f"Multiplication: {num1} * {num2} = {multiplication}")
    print(f"Division: {num1} / {num2} = {division}")