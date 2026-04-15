import tkinter as tk
import tkinter.font as tkfont
import subprocess
import sys
import os
import math
import webbrowser
import mysql.connector

# --- CONSTANTS ---
COLOR_BG, COLOR_PRIMARY, COLOR_ACTIVE_DOT, COLOR_ACTIVE_TEXT, COLOR_POPUP_BG = "#F8F8FA", "#0A0A0A", "#4285F4", "#6B9BFA", "#DDDDDD"
LINE_WIDTH, POINT_RADIUS = 2, 8


def create_rounded_rect(canvas, x1, y1, x2, y2, radius, **kwargs):
    points = [x1 + radius, y1, x2 - radius, y1, x2, y1, x2, y1 + radius, x2, y2 - radius, x2, y2, x2 - radius, y2,
              x1 + radius, y2, x1, y2, x1, y2 - radius, x1, y1 + radius, x1, y1]
    return canvas.create_polygon(points, **kwargs, smooth=True)


class InteractiveRoadmapPage:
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
        tk.Label(header_frame, text="BEFORE COMING TO UK", font=("Arial", 16, "bold"), bg=COLOR_BG,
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
        self.points = [(280, 40), (80, 110), (280, 180), (80, 250), (280, 320), (80, 390), (280, 460)]

        for i in range(len(self.points) - 1):
            x1, y1 = self.points[i]
            x2, y2 = self.points[i + 1]
            mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
            line_end_x, line_end_y = x2, y2
            if i == len(self.points) - 2:
                angle = math.atan2(y2 - y1, x2 - x1)
                line_end_x, line_end_y = x2 - 22 * math.cos(angle), y2 - 22 * math.sin(angle)
            self.canvas.create_line(x1, y1, mid_x, mid_y, width=LINE_WIDTH, fill=COLOR_PRIMARY, arrow=tk.LAST,
                                    arrowshape=(10, 12, 5))
            self.canvas.create_line(mid_x, mid_y, line_end_x, line_end_y, width=LINE_WIDTH, fill=COLOR_PRIMARY)

        labels = [("APPLY & OFFER", "right"), ("CLEAR INTERVIEW", "left"), ("RECEIVE CAS", "right"),
                  ("SECURE FUNDING", "left"), ("BOOK TB TEST", "right"), ("BOOK APPOINTMENT\nFOR VISA", "left"),
                  ("VISA RECEIVED", "right")]

        for i, (x, y) in enumerate(self.points):
            text_str, align = labels[i]
            item_tag = f"step_{i}"

            if i == 6:
                self.canvas.create_text(x, y, text="😊", font=("Arial", 20), fill=COLOR_PRIMARY,
                                        tags=(item_tag, f"dot_{i}"))
                text_y_offset = 25
            else:
                self.canvas.create_oval(x - POINT_RADIUS, y - POINT_RADIUS, x + POINT_RADIUS, y + POINT_RADIUS,
                                        fill=COLOR_PRIMARY, outline="", tags=(item_tag, f"dot_{i}"))
                text_y_offset = 15

            self.canvas.create_text(x, y + text_y_offset, text=text_str, font=("Arial", 9, "bold"), fill=COLOR_PRIMARY,
                                    anchor="n", justify=tk.LEFT if align == "left" else tk.RIGHT,
                                    tags=(item_tag, f"text_{i}"))

            # Bind the hover effect to every single point
            self.canvas.tag_bind(item_tag, "<Enter>", lambda e, idx=i: self.on_dot_enter(idx))
            self.canvas.tag_bind(item_tag, "<Leave>", lambda e, idx=i: self.on_dot_leave(idx))

            # Bind click events
            if i == 5:
                self.canvas.tag_bind(item_tag, "<Button-1>", lambda e: self.show_vfs_popup())
            else:
                self.canvas.tag_bind(item_tag, "<Button-1>", lambda e, name=text_str: print(f"[{name}] clicked!"))

    def on_dot_enter(self, idx):
        if self.popup_is_open: return  # Don't hover if overlay is active
        if idx != 6:  # Standard dots
            self.canvas.itemconfig(f"dot_{idx}", fill=COLOR_ACTIVE_DOT)
        self.canvas.itemconfig(f"text_{idx}", fill=COLOR_ACTIVE_TEXT)
        self.canvas.config(cursor="hand2")

    def on_dot_leave(self, idx):
        if self.popup_is_open: return
        if idx != 6:  # Standard dots
            self.canvas.itemconfig(f"dot_{idx}", fill=COLOR_PRIMARY)
        self.canvas.itemconfig(f"text_{idx}", fill=COLOR_PRIMARY)
        self.canvas.config(cursor="")

    def show_vfs_popup(self):
        if self.popup_is_open: return
        self.popup_is_open = True

        self.canvas.itemconfig("dot_5", fill=COLOR_ACTIVE_DOT)
        self.canvas.itemconfig("text_5", fill=COLOR_ACTIVE_TEXT)

        self.canvas.create_rectangle(0, 0, 360, 640, fill="#000000", stipple="gray50", tags="popup_ui")
        cx, cy, width, height = 180, 260, 300, 320
        create_rounded_rect(self.canvas, cx - width / 2, cy - height / 2, cx + width / 2, cy + height / 2, radius=15,
                            fill=COLOR_POPUP_BG, outline="", tags="popup_ui")

        font_main = tkfont.Font(family="Arial", size=10, weight="bold")
        self.canvas.create_text(cx - 120, cy - 120,
                                text="●   YOU NEED TO BOOK AN\n     APPOINTMENT AT A VFS CENTRE\n     FOR YOUR BIOMETRICS AND VISA",
                                font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 120, cy - 40, text="●   DOCUMENTS REQUIRED -", font=font_main, fill="black",
                                anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 90, cy - 15,
                                text="1. PASSPORT\n2. CAS\n3. FINANCIAL EVIDENCE\n4. ENGLISH LANGUAGE\n    PROFICIENCE TEST\n5. TB TEST RESULT\n6. IHS PAYMENT",
                                font=font_main, fill="black", anchor="nw", tags="popup_ui")
        self.canvas.create_text(cx - 80, cy + 120, text="🔗", font=("Arial", 16), fill="black", tags="popup_ui")

        link_id = self.canvas.create_text(cx - 50, cy + 120, text="www.vfsglobal.com", font=font_main, fill="black",
                                          anchor="w", tags="popup_ui")
        self.canvas.tag_bind(link_id, "<Enter>", lambda e: self.canvas.config(cursor="hand2"))
        self.canvas.tag_bind(link_id, "<Leave>", lambda e: self.canvas.config(cursor=""))
        self.canvas.tag_bind(link_id, "<Button-1>", lambda e: webbrowser.open("https://www.vfsglobal.com"))

        self.canvas.tag_bind("popup_ui", "<Button-1>", self.close_popup)

        # --- THE MYSQL BACKEND TRIGGER ---
        try:
            mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="admin",
                database="studyuk_db"
            )
            mycursor = mydb.cursor()
            sql = "UPDATE user_progress SET vfs_appointment_booked = TRUE WHERE user_id = 1"
            mycursor.execute(sql)
            mydb.commit()
            print("Backend Success: VFS Appointment marked as TRUE in MySQL!")
        except Exception as e:
            print(f"Database error: {e}")

    def close_popup(self, event=None):
        self.canvas.delete("popup_ui")
        self.canvas.itemconfig("dot_5", fill=COLOR_PRIMARY)
        self.canvas.itemconfig("text_5", fill=COLOR_PRIMARY)
        self.popup_is_open = False


if __name__ == "__main__":
    root = tk.Tk()
    app = InteractiveRoadmapPage(root)
    root.mainloop()

