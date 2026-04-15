import tkinter as tk
import tkinter.font as tkfont
import subprocess
import sys
import os
from PIL import Image, ImageTk

# --- CONSTANTS ---
COLOR_BG = "#F8F8FA"
COLOR_PANEL = "#E0E0E0"
COLOR_TITLE = "#0D1C3C"
COLOR_DETAIL = "#505050"
COLOR_LOGO_BLUE = "#1A5A9E"
COLOR_ARROW = "#000000"
COLOR_HOVER = "#D5D5D5"

PANEL_WIDTH = 320
PANEL_HEIGHT = 100
PANEL_CORNER_RADIUS = 20
PANEL_PADDING_Y = 15


# --- HELPERS ---
def create_rounded_rect(canvas, x1, y1, x2, y2, radius, **kwargs):
    points = [x1 + radius, y1, x2 - radius, y1, x2, y1, x2, y1 + radius, x2, y2 - radius, x2, y2, x2 - radius, y2,
              x1 + radius, y2, x1, y2, x1, y2 - radius, x1, y1 + radius, x1, y1]
    return canvas.create_polygon(points, **kwargs, smooth=True)


class NavPanelComponent:
    def __init__(self, parent, title_text, detail_text, command=None):
        self.command = command
        self.canvas = tk.Canvas(parent, width=PANEL_WIDTH, height=PANEL_HEIGHT, bg=COLOR_BG, highlightthickness=0)
        self.canvas.pack(pady=PANEL_PADDING_Y, anchor="n")

        tag_all = "clickable_area"

        self.panel_bg = create_rounded_rect(self.canvas, 5, 5, PANEL_WIDTH - 5, PANEL_HEIGHT - 5,
                                            radius=PANEL_CORNER_RADIUS, fill=COLOR_PANEL, outline="", tags=tag_all)
        self.canvas.create_text(20, 20, text=title_text, font=("Arial", 13, "bold"), fill=COLOR_TITLE, anchor="nw",
                                tags=tag_all)
        self.canvas.create_text(20, 48, text=detail_text, font=("Arial", 10), fill=COLOR_DETAIL, anchor="nw", width=230,
                                justify="left", tags=tag_all)
        self.canvas.create_text(PANEL_WIDTH - 25, PANEL_HEIGHT / 2, text=">", font=("Courier", 24, "bold"),
                                fill=COLOR_ARROW, anchor="center", tags=tag_all)

        self.canvas.tag_bind(tag_all, "<Enter>", lambda e: [self.canvas.itemconfig(self.panel_bg, fill=COLOR_HOVER),
                                                            self.canvas.config(cursor="hand2")])
        self.canvas.tag_bind(tag_all, "<Leave>", lambda e: [self.canvas.itemconfig(self.panel_bg, fill=COLOR_PANEL),
                                                            self.canvas.config(cursor="")])
        self.canvas.tag_bind(tag_all, "<Button-1>", lambda e: self.command() if self.command else None)


# --- MAIN APP CLASS ---
class StudyUKCompassApp:
    def __init__(self, root):
        self.root = root
        self.root.title("StudyUK Compass")
        self.root.geometry("360x640")
        self.root.configure(bg=COLOR_BG)
        self.root.resizable(False, False)
        self.setup_ui()

    def setup_ui(self):
        self.header_frame = tk.Frame(self.root, bg=COLOR_BG)
        self.header_frame.pack(fill="x", pady=(20, 5))

        self.add_logo()

        tk.Frame(self.root, bg="black", height=2).pack(fill="x", padx=10)
        self.content_frame = tk.Frame(self.root, bg=COLOR_BG)
        self.content_frame.pack(fill="both", expand=True, pady=(20, 0))

        NavPanelComponent(self.content_frame, "1. Before Coming to UK",
                          "Pre-Departure checklist, Visa application guide, financial proof.",
                          lambda: self.launch_page("C.py"))
        NavPanelComponent(self.content_frame, "2. After Arriving in UK",
                          "Settling in procedure, GP Registration, Banking Setup, NI Number.",
                          lambda: self.launch_page("D.py"))
        NavPanelComponent(self.content_frame, "3. Essential Rules & Laws",
                          "Work Hours limits, Visa Compliance, Academic integrity Rules.",
                          lambda: self.launch_page("E.py"))

    def add_logo(self):
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            logo_path = os.path.join(current_dir, "app_logo.tif")

            pil_img = Image.open(logo_path)
            width, height = pil_img.size
            center_x, center_y = width / 2, height / 2
            min_dim = min(width, height)
            square_size = min_dim * 0.80

            crop_box = (center_x - (square_size / 2), center_y - (square_size / 2), center_x + (square_size / 2),
                        center_y + (square_size / 2))
            pil_img = pil_img.crop(crop_box)
            pil_img = pil_img.resize((80, 80), Image.Resampling.LANCZOS)

            self.tk_logo = ImageTk.PhotoImage(pil_img)
            tk.Label(self.header_frame, image=self.tk_logo, bg=COLOR_BG).pack(pady=(0, 5))

        except Exception:
            tk.Label(self.header_frame, text="©", font=("Arial", 30), bg=COLOR_BG, fg=COLOR_LOGO_BLUE).pack()

        tk.Label(self.header_frame, text="StudyUK Compass", font=("Arial", 12, "bold"), bg=COLOR_BG,
                 fg=COLOR_LOGO_BLUE).pack()
        tk.Label(self.header_frame, text="NAVIGATE YOUR JOURNEY", font=("Arial", 7), bg=COLOR_BG, fg="#808080").pack()

    def launch_page(self, filename):
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            script_path = os.path.join(current_dir, filename)

            # --- THE CRITICAL FIX ---
            # Launches the new script fully detached so it doesn't crash on broken print pipes
            subprocess.Popen(
                [sys.executable, script_path],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                close_fds=True
            )

            self.root.destroy()
        except Exception:
            pass


if __name__ == "__main__":
    root = tk.Tk()
    app = StudyUKCompassApp(root)
    root.mainloop()