import tkinter as tk
import tkinter.font as tkfont
import subprocess
import sys
import os
import webbrowser

# --- CONSTANTS ---
COLOR_BG, COLOR_PRIMARY, COLOR_PANEL, COLOR_HOVER, COLOR_TEXT, COLOR_ARROW, COLOR_POPUP_BG = "#F8F8FA", "#0A0A0A", "#E0E0E0", "#ADD8E6", "#000000", "#000000", "#DDDDDD"
PANEL_WIDTH, PANEL_HEIGHT, PANEL_CORNER_RADIUS = 320, 85, 20


def create_rounded_rect(canvas, x1, y1, x2, y2, radius, **kwargs):
    points = [x1 + radius, y1, x2 - radius, y1, x2, y1, x2, y1 + radius, x2, y2 - radius, x2, y2, x2 - radius, y2,
              x1 + radius, y2, x1, y2, x1, y2 - radius, x1, y1 + radius, x1, y1]
    return canvas.create_polygon(points, **kwargs, smooth=True)


class StudyUKAfterArrivingPage:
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
        tk.Label(header_frame, text="AFTER ARRIVING IN UK", font=("Arial", 16, "bold"), bg=COLOR_BG,
                 fg=COLOR_PRIMARY).pack(side="left", expand=True)
        tk.Frame(self.root, bg="black", height=2).pack(fill="x", padx=10)

    def go_back_to_home(self, event):
        self.root.destroy()
        try:
            script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "B.py")
            subprocess.Popen([sys.executable, script_path])
        except Exception as e:
            print(e)

    def setup_canvas(self):
        self.canvas = tk.Canvas(self.root, bg=COLOR_BG, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # --- THE SPACING FIX ---
        self.create_panel(20, "✚", "REGISTER GP (NHS)")
        self.create_panel(125, "::", "GET PHONE SIM")
        self.create_panel(230, "🏦", "OPEN BANK ACCOUNT")
        self.create_panel(335, "🎓", "UNI ENROLLMENT")
        self.create_panel(440, "💳", "NI NUMBER", command=self.show_ni_popup)

    def create_panel(self, y_pos, icon_char, title_text, command=None):
        tag_bg, tag_all = f"bg_{y_pos}", f"panel_{y_pos}"
        bg_id = create_rounded_rect(self.canvas, 20, y_pos, 340, y_pos + PANEL_HEIGHT, radius=PANEL_CORNER_RADIUS,
                                    fill=COLOR_PANEL, outline="", tags=(tag_bg, tag_all))
        center_y = y_pos + (PANEL_HEIGHT / 2)
        self.canvas.create_text(45, center_y, text=icon_char, font=("Arial", 22), fill=COLOR_TEXT, anchor="w",
                                tags=tag_all)
        self.canvas.create_text(95, center_y, text=title_text, font=("Arial", 12, "bold"), fill=COLOR_TEXT, anchor="w",
                                tags=tag_all)
        self.canvas.create_text(315, center_y, text=">", font=("Arial", 20, "bold"), fill=COLOR_ARROW, anchor="e",
                                tags=tag_all)

        self.canvas.tag_bind(tag_all, "<Enter>", lambda e: [self.canvas.itemconfig(bg_id, fill=COLOR_HOVER)] + (
            [self.canvas.config(cursor="hand2")] if command else []))
        self.canvas.tag_bind(tag_all, "<Leave>", lambda e: [self.canvas.itemconfig(bg_id, fill=COLOR_PANEL)] + (
            [self.canvas.config(cursor="")] if command else []))
        self.canvas.tag_bind(tag_all, "<Button-1>", lambda e: command() if command and not self.popup_is_open else None)

    def show_ni_popup(self):
        if self.popup_is_open: return
        self.popup_is_open = True
        self.canvas.create_rectangle(0, 0, 360, 640, fill="#000000", stipple="gray50", tags="popup_ui")
        cx, cy, width, height = 180, 260, 310, 310
        create_rounded_rect(self.canvas, cx - width / 2, cy - height / 2, cx + width / 2, cy + height / 2, radius=15,
                            fill=COLOR_POPUP_BG, outline="", tags="popup_ui")
        font_main = tkfont.Font(family="Arial", size=9, weight="bold")
        self.canvas.create_text(cx - 130, cy - 120, text="●", font=font_main, fill="black", anchor="nw",
                                tags="popup_ui")
        self.canvas.create_text(cx - 100, cy - 120, text="YOU NEED A NATIONAL INSURANCE\nNUMBER TO WORK IN THE UK.",
                                font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 130, cy - 60, text="●", font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 100, cy - 60,
                                text="DOCUMENTS REQUIRED -\n  1. PASSPORT\n  2. VISA SHARE CODE\n  3. VALID UK ADDRESS",
                                font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 135, cy + 30, text="£", font=("Arial", 16, "bold"), fill="black", anchor="nw",
                                tags="popup_ui")
        self.canvas.create_text(cx - 100, cy + 35, text="NOTE:", font=("Arial", 9, "bold"), fill="#FF3333", anchor="nw",
                                tags="popup_ui")
        self.canvas.create_text(cx - 55, cy + 35, text="THE UK GOVT. NEVER CHARGES\nFOR NI APPLICATIONS.",
                                font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 110, cy + 100, text="🔗", font=("Arial", 14), fill="black", tags="popup_ui")
        link_id = self.canvas.create_text(cx - 85, cy + 100, text="www.gov.uk/nationalinsurance", font=font_main,
                                          fill="black", anchor="w", tags="popup_ui")
        self.canvas.tag_bind(link_id, "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind(link_id, "<Leave>", lambda e: self.canvas.config(cursor=""))
        self.canvas.tag_bind(link_id, "<Button-1>",
                             lambda e: webbrowser.open("https://www.gov.uk/apply-national-insurance-number"))
        self.canvas.tag_bind("popup_ui", "<Button-1>", lambda e: self.close_popup())

    def close_popup(self):
        self.canvas.delete("popup_ui")
        self.popup_is_open = False


if __name__ == "__main__":
    root = tk.Tk()
    app = StudyUKAfterArrivingPage(root)
    root.mainloop()