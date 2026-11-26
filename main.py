import tkinter as tk
import math
from datetime import datetime

# --- Color Palette & Config ---
BG_COLOR = "#1c1c1e"
RING_BG = "#262629"
RING_BORDER = "#3a3a3e"
TEXT_DIM = "#6e6e73"
ACTIVE_DAY_COLOR = "#30d158"     # Green highlight (SAT/SUN etc.)
ACTIVE_MONTH_COLOR = "#0a84ff"   # Blue highlight (NOV/DEC etc.)
ACTIVE_DATE_COLOR = "#ff453a"    # Red highlight (1-31)
HAND_COLOR = "#ffffff"
SECOND_HAND_COLOR = "#ff9f0a"

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN",
          "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
DAYS = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


class ModernConcentricClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Clock Modern Way")
        self.root.geometry("600x680")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        # Header Title
        self.title_label = tk.Label(
            root,
            text="Clock Modern Way",
            font=("Segoe UI", 24, "bold"),
            bg=BG_COLOR,
            fg="#f5f5f7"
        )
        self.title_label.pack(pady=(25, 10))

        # Main Drawing Canvas
        self.size = 540
        self.cx = self.size // 2
        self.cy = self.size // 2
        self.canvas = tk.Canvas(
            root,
            width=self.size,
            height=self.size,
            bg=BG_COLOR,
            highlightthickness=0
        )
        self.canvas.pack()

        # Digital readout at bottom for clarity
        self.digital_label = tk.Label(
            root,
            text="",
            font=("Consolas", 13),
            bg=BG_COLOR,
            fg="#98989d"
        )
        self.digital_label.pack(pady=(5, 15))

        self.update_clock()

    def draw_circle(self, radius, fill="", outline=RING_BORDER, width=2):
        self.canvas.create_oval(
            self.cx - radius, self.cy - radius,
            self.cx + radius, self.cy + radius,
            fill=fill, outline=outline, width=width
        )

    def draw_rotating_ring(self, items, active_index, radius, font_size, active_color):
        """
        Har item ko circle par place karta hai aur active_index wale item ko
        top center (-90 degree / 12 o'clock position) par rotate karke rakhta hai.
        """
        total = len(items)
        step_deg = 360.0 / total

        for i, label in enumerate(items):
            # Offset calculate karna taaki active item hamesha top (-90 deg) par rahe
            angle_deg = -90 + (i - active_index) * step_deg
            angle_rad = math.radians(angle_deg)

            x = self.cx + radius * math.cos(angle_rad)
            y = self.cy + radius * math.sin(angle_rad)

            is_active = (i == active_index)
            color = active_color if is_active else TEXT_DIM
            weight = "bold" if is_active else "normal"

            self.canvas.create_text(
                x, y,
                text=label,
                fill=color,
                font=("Consolas", font_size, weight)
            )

    def draw_hand(self, angle_deg, length, width, color):
        angle_rad = math.radians(angle_deg - 90)
        x_end = self.cx + length * math.cos(angle_rad)
        y_end = self.cy + length * math.sin(angle_rad)
        self.canvas.create_line(
            self.cx, self.cy, x_end, y_end,
            fill=color, width=width, capstyle=tk.ROUND
        )

    def update_clock(self):
        self.canvas.delete("all")
        now = datetime.now()

        # 1. Outer Ring: Dates (01 to 31)
        self.draw_circle(245, fill=RING_BG, outline=RING_BORDER, width=2)
        dates = [f"{d:02d}" for d in range(1, 32)]
        self.draw_rotating_ring(
            items=dates,
            active_index=now.day - 1,
            radius=220,
            font_size=11,
            active_color=ACTIVE_DATE_COLOR
        )

        # 2. Middle Ring: Months (JAN to DEC)
        self.draw_circle(192, fill="#202023", outline=RING_BORDER, width=2)
        self.draw_rotating_ring(
            items=MONTHS,
            active_index=now.month - 1,
            radius=165,
            font_size=12,
            active_color=ACTIVE_MONTH_COLOR
        )

        # 3. Inner Ring: Days of Week (MON to SUN)
        self.draw_circle(136, fill=RING_BG, outline=RING_BORDER, width=2)
        self.draw_rotating_ring(
            items=DAYS,
            active_index=now.weekday(),
            radius=110,
            font_size=12,
            active_color=ACTIVE_DAY_COLOR
        )

        # 4. Center Analog Dial
        self.draw_circle(80, fill="#161618", outline=RING_BORDER, width=2)

        # Top Indicator Notch (12 o'clock marker)
        self.canvas.create_polygon(
            self.cx - 6, self.cy - 256,
            self.cx + 6, self.cy - 256,
            self.cx, self.cy - 246,
            fill="#ffffff"
        )

        # Smooth Analog Angles
        sec = now.second + now.microsecond / 1_000_000.0
        minute = now.minute + sec / 60.0
        hour = (now.hour % 12) + minute / 60.0

        sec_angle = sec * 6
        min_angle = minute * 6
        hour_angle = hour * 30

        # Draw Hands (Hour, Minute, Second)
        self.draw_hand(hour_angle, length=42, width=5, color=HAND_COLOR)
        self.draw_hand(min_angle, length=62, width=3, color=HAND_COLOR)
        self.draw_hand(sec_angle, length=68, width=1.5, color=SECOND_HAND_COLOR)

        # Center Pivot Dot
        self.draw_circle(5, fill=SECOND_HAND_COLOR, outline="")

        # Bottom Digital Status Update
        self.digital_label.config(
            text=now.strftime("%A, %d %B %Y  |  %I:%M:%S %p")
        )

        # 50ms refresh for smooth second hand movement
        self.root.after(50, self.update_clock)


if __name__ == "__main__":
    root = tk.Tk()
    app = ModernConcentricClock(root)
    root.mainloop()