import tkinter as tk
import tkinter.font as tkfont
import subprocess
import sys
import os

# --- CONSTANTS ---
COLOR_BG, COLOR_PRIMARY, COLOR_PANEL, COLOR_HOVER, COLOR_TEXT, COLOR_ARROW, COLOR_POPUP_RED = "#F8F8FA", "#0A0A0A", "#E0E0E0", "#FF5252", "#000000", "#000000", "#FF5252"
PANEL_WIDTH, PANEL_HEIGHT, PANEL_CORNER_RADIUS = 320, 85, 20

def create_rounded_rect(canvas, x1, y1, x2, y2, radius, **kwargs):
    points = [x1+radius, y1, x2-radius, y1, x2, y1, x2, y1+radius, x2, y2-radius, x2, y2, x2-radius, y2, x1+radius, y2, x1, y2, x1, y2-radius, x1, y1+radius, x1, y1]
    return canvas.create_polygon(points, **kwargs, smooth=True)

class StudyUKEssentialRulesPage:
    def __init__(self, root):
        self.root = root
        self.root.title("StudyUK Compass")
        self.root.geometry("360x640")
        self.root.configure(bg=COLOR_BG)
        self.root.resizable(False, False)
        self.popup_is_open = False
        self.setup_header()
        self.setup_canvas()

    def setup_header(self):
        header_frame = tk.Frame(self.root, bg=COLOR_BG)
        header_frame.pack(fill="x", pady=(20, 5))
        btn_back = tk.Label(header_frame, text="←", font=("Arial", 20), bg=COLOR_BG, cursor="hand2")
        btn_back.pack(side="left", padx=15)
        btn_back.bind("<Button-1>", self.go_back_to_home)
        tk.Label(header_frame, text="ESSENTIAL RULES & LAWS", font=("Arial", 16, "bold"), bg=COLOR_BG, fg=COLOR_PRIMARY).pack(side="left", expand=True)
        tk.Frame(self.root, bg="black", height=2).pack(fill="x", padx=10)

    def go_back_to_home(self, event):
        self.root.destroy()
        try:
            script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "B.py")
            subprocess.Popen([sys.executable, script_path])
        except Exception as e: print(e)

    def setup_canvas(self):
        self.canvas = tk.Canvas(self.root, bg=COLOR_BG, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.create_panel(20, "📖", "ACADEMIC INTEGRITY")
        self.create_panel(125, "👨‍🏫", "ATTENDANCE POLICY")
        self.create_panel(230, "🏎️", "DRIVING IN THE UK", icon_size=28, icon_y_offset=-14)
        self.create_panel(335, "🛂", "VISA COMPLIANCE")
        self.create_panel(440, "⏳", "WORK HOUR LIMIT", command=self.show_work_limit_popup)

    def create_panel(self, y_pos, icon_char, title_text, command=None, icon_size=22, icon_y_offset=0):
        tag_bg, tag_all = f"bg_{y_pos}", f"panel_{y_pos}"
        bg_id = create_rounded_rect(self.canvas, 20, y_pos, 340, y_pos + PANEL_HEIGHT, radius=PANEL_CORNER_RADIUS, fill=COLOR_PANEL, outline="", tags=(tag_bg, tag_all))
        center_y = y_pos + (PANEL_HEIGHT / 2)
        self.canvas.create_text(45, center_y + icon_y_offset, text=icon_char, font=("Arial", icon_size), fill=COLOR_TEXT, anchor="w", tags=tag_all)
        self.canvas.create_text(95, center_y, text=title_text, font=("Arial", 12, "bold"), fill=COLOR_TEXT, anchor="w", tags=tag_all)
        self.canvas.create_text(315, center_y, text=">", font=("Arial", 20, "bold"), fill=COLOR_ARROW, anchor="e", tags=tag_all)

        self.canvas.tag_bind(tag_all, "<Enter>", lambda e: [self.canvas.itemconfig(bg_id, fill=COLOR_HOVER)] + ([self.canvas.config(cursor="hand2")] if command else []))
        self.canvas.tag_bind(tag_all, "<Leave>", lambda e: [self.canvas.itemconfig(bg_id, fill=COLOR_PANEL)] + ([self.canvas.config(cursor="")] if command else []))
        self.canvas.tag_bind(tag_all, "<Button-1>", lambda e: command() if command and not self.popup_is_open else None)

    def show_work_limit_popup(self):
        if self.popup_is_open: return
        self.popup_is_open = True
        self.canvas.create_rectangle(0, 0, 360, 640, fill="#000000", stipple="gray50", tags="popup_ui")
        cx, cy, width, height = 180, 260, 300, 240
        self.canvas.create_rectangle(cx - width/2, cy - height/2, cx + width/2, cy + height/2, fill=COLOR_POPUP_RED, outline="", tags="popup_ui")
        font_main = tkfont.Font(family="Arial", size=9, weight="bold")
        self.canvas.create_text(cx - 130, cy - 100, text="●", font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 110, cy - 100, text="YOU CAN ONLY WORK 20 HOURS A WEEK\nDURING TERM AND 40 HOURS IN HOLIDAYS.", font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 130, cy - 50, text="●", font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 110, cy - 50, text="ACCORDING TO UK GOVT. A WEEK IS FROM\nMONDAY-SUNDAY", font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 115, cy - 5, text="⚠️", font=("Arial", 16), fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 85, cy, text="EXCEEDING THIS BY EVEN 1 MINUTE CAN\nLEAD TO DEPORTATION.", font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 130, cy + 50, text="●", font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 110, cy + 50, text="PLEASE REFER TO YOUR UNIVERSITY\nCALENDAR FOR TERM DATES", font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.tag_bind("popup_ui", "<Button-1>", lambda e: self.close_popup())

    def close_popup(self):
        self.canvas.delete("popup_ui")
        self.popup_is_open = False

if __name__ == "__main__":
    root = tk.Tk()
    app = StudyUKEssentialRulesPage(root)
    root.mainloop()