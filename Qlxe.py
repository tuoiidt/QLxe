#!/usr/bin/env python
# coding: utf-8

# In[1]:


import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import datetime
import csv
import os
import re
from collections import defaultdict

# Biểu phí đỗ xe mặc định
parking_rates = {
    "Xe máy": 5000,
    "Ô tô 4 chỗ": 10000,
    "Ô tô 7 chỗ": 12000,
    "Xe tải nhỏ": 15000,
    "Khác": 10000
}

# Danh sách lưu trữ dữ liệu xe
car_data = []
next_car_id = 1
# Danh sách lưu trữ bãi đỗ
parking_slots = {'Xe máy': 10, 'Ô tô 4 chỗ': 5, 'Ô tô 7 chỗ': 5, 'Xe tải nhỏ': 3, 'Khác': 2}
occupied_slots = {'Xe máy': 0, 'Ô tô 4 chỗ': 0, 'Ô tô 7 chỗ': 3, 'Xe tải nhỏ': 3, 'Khác': 2}
# Danh sách lưu trữ tài khoản
users = {}
current_user = None

class LoginRegisterApp:
    def __init__(self, master):
        self.master = master
        master.title("Hệ thống Quản lý Bãi Đỗ Xe - Đăng nhập")
        master.geometry("700x500")
        master.configure(bg="#0D1117")
        
        # Ngăn chặn việc dãn nội dung khi phóng to (Maximize)
        self.container = tk.Frame(master, bg="#0D1117")
        self.container.pack(fill="both", expand=True)

        self.login_frame = tk.Frame(self.container, bg="#161B22", bd=0, highlightbackground="#30363D", highlightthickness=1, padx=40, pady=30)
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Logo Icon bằng chữ
        logo_frame = tk.Frame(self.login_frame, bg="#1F6FEB", width=70, height=70)
        logo_frame.pack(pady=(0, 15))
        logo_frame.pack_propagate(False)
        tk.Label(logo_frame, text="P", font=("Arial", 36, "bold"), bg="#1F6FEB", fg="white").pack(expand=True)

        # Tiêu đề
        tk.Label(self.login_frame, text="SMART PARKING", font=("Arial", 16, "bold"), bg="#161B22", fg="#E6EDF3").pack(pady=(0, 5))
        tk.Label(self.login_frame, text="Hệ thống quản lý bãi đỗ xe chuyên nghiệp", font=("Arial", 10), bg="#161B22", fg="#8B949E").pack(pady=(0, 25))

        btn_login = tk.Button(self.login_frame, text="Đăng nhập hệ thống", command=self.open_login_window, width=25, font=("Arial", 11, "bold"), bg="#1F6FEB", fg="white", relief="flat", cursor="hand2", pady=8)
        btn_login.pack(pady=8)
        
        btn_reg = tk.Button(self.login_frame, text="Đăng ký tài khoản mới", command=self.open_register_window, width=25, font=("Arial", 11, "bold"), bg="#238636", fg="white", relief="flat", cursor="hand2", pady=8)
        btn_reg.pack(pady=8)
        
        # Footer
        tk.Label(self.container, text="Phiên bản 2.0.1 PRO  •  © 2026 Bản quyền thuộc về Bạn", font=("Arial", 9), bg="#0D1117", fg="#8B949E").pack(side="bottom", pady=20)

        self.load_users()
        self.user_manager_window = None

    def open_register_window(self):
        register_window = tk.Toplevel(self.master)
        register_window.title("Đăng ký tài khoản")
        register_window.geometry("400x450")
        register_window.configure(bg="#0D1117")
        register_window.resizable(False, False)

        tk.Label(register_window, text="ĐĂNG KÝ HỆ THỐNG", font=("Arial", 18, "bold"), bg="#0D1117", fg="#E6EDF3").pack(pady=(25, 10))

        form_frame = tk.Frame(register_window, bg="#161B22", highlightbackground="#30363D", highlightthickness=1)
        form_frame.pack(pady=10, padx=30, fill="both", expand=True)

        tk.Label(form_frame, text="👤 Tên đăng nhập:", font=("Arial", 10, "bold"), bg="#161B22", fg="#8B949E").pack(anchor="w", padx=20, pady=(15, 5))
        username_entry = tk.Entry(form_frame, font=("Arial", 11), bg="#0D1117", fg="#E6EDF3", insertbackground="#22D3EE", relief="flat", bd=0)
        username_entry.pack(fill="x", padx=20, ipady=6)

        tk.Label(form_frame, text="🔒 Mật khẩu:", font=("Arial", 10, "bold"), bg="#161B22", fg="#8B949E").pack(anchor="w", padx=20, pady=(15, 5))
        password_entry = tk.Entry(form_frame, font=("Arial", 11), show="*", bg="#0D1117", fg="#E6EDF3", insertbackground="#22D3EE", relief="flat", bd=0)
        password_entry.pack(fill="x", padx=20, ipady=6)

        tk.Label(form_frame, text="🔑 Xác nhận mật khẩu:", font=("Arial", 10, "bold"), bg="#161B22", fg="#8B949E").pack(anchor="w", padx=20, pady=(15, 5))
        confirm_password_entry = tk.Entry(form_frame, font=("Arial", 11), show="*", bg="#0D1117", fg="#E6EDF3", insertbackground="#22D3EE", relief="flat", bd=0)
        confirm_password_entry.pack(fill="x", padx=20, ipady=6)
        
        tk.Frame(form_frame, bg="#161B22", height=20).pack()

        def register():
            username = username_entry.get().strip()
            password = password_entry.get().strip()
            confirm_password = confirm_password_entry.get().strip()
            if not username or not password or not confirm_password:
                messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ thông tin.")
                return
            if password != confirm_password:
                messagebox.showwarning("Lỗi", "Mật khẩu và xác nhận mật khẩu không khớp.")
                return
            if username in users:
                messagebox.showwarning("Lỗi", "Tên đăng nhập đã tồn tại.")
                return
            users[username] = password
            self.save_users()
            messagebox.showinfo("Thành công", "Đăng ký tài khoản thành công!")
            register_window.destroy()
            if self.user_manager_window and self.user_manager_window.winfo_exists():
                self.user_manager_window.refresh_users_tree()

        btn_reg = tk.Button(form_frame, text="ĐĂNG KÝ NGAY", command=register, font=("Arial", 11, "bold"), bg="#238636", fg="white", relief="flat", cursor="hand2")
        btn_reg.pack(fill="x", padx=20, ipady=8, pady=(0, 20))

    def open_login_window(self):
        login_window = tk.Toplevel(self.master)
        login_window.title("Đăng nhập")
        login_window.geometry("400x380")
        login_window.configure(bg="#0D1117")
        login_window.resizable(False, False)

        tk.Label(login_window, text="ĐĂNG NHẬP", font=("Arial", 20, "bold"), bg="#0D1117", fg="#E6EDF3").pack(pady=(30, 15))

        form_frame = tk.Frame(login_window, bg="#161B22", highlightbackground="#30363D", highlightthickness=1)
        form_frame.pack(pady=10, padx=30, fill="both", expand=True)

        tk.Label(form_frame, text="👤 Tên đăng nhập:", font=("Arial", 10, "bold"), bg="#161B22", fg="#8B949E").pack(anchor="w", padx=20, pady=(20, 5))
        username_entry = tk.Entry(form_frame, font=("Arial", 11), bg="#0D1117", fg="#E6EDF3", insertbackground="#22D3EE", relief="flat", bd=0)
        username_entry.pack(fill="x", padx=20, ipady=6)

        tk.Label(form_frame, text="🔒 Mật khẩu:", font=("Arial", 10, "bold"), bg="#161B22", fg="#8B949E").pack(anchor="w", padx=20, pady=(20, 5))
        password_entry = tk.Entry(form_frame, font=("Arial", 11), show="*", bg="#0D1117", fg="#E6EDF3", insertbackground="#22D3EE", relief="flat", bd=0)
        password_entry.pack(fill="x", padx=20, ipady=6)

        tk.Frame(form_frame, bg="#161B22", height=25).pack()

        def login():
            global current_user
            username = username_entry.get().strip()
            password = password_entry.get().strip()
            if not username or not password:
                messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ thông tin.")
                return
            if username in users and users[username] == password:
                current_user = username
                messagebox.showinfo("Thành công", f"Đăng nhập thành công với tài khoản {username}!")
                login_window.destroy()
                self.master.destroy()
                root = tk.Tk()
                app = ParkingManagementApp(root)
                root.mainloop()
            else:
                messagebox.showwarning("Lỗi", "Tên đăng nhập hoặc mật khẩu không đúng.")

        btn_login = tk.Button(form_frame, text="ĐĂNG NHẬP", command=login, font=("Arial", 11, "bold"), bg="#1F6FEB", fg="white", relief="flat", cursor="hand2")
        btn_login.pack(fill="x", padx=20, ipady=8, pady=(0, 20))

    def save_users(self):
        try:
            with open('users.csv', 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                for username, password in users.items():
                    writer.writerow([username, password])
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu dữ liệu người dùng: {e}")

    def load_users(self):
        global users
        try:
            if os.path.exists('users.csv'):
                with open('users.csv', 'r', encoding='utf-8') as csvfile:
                    reader = csv.reader(csvfile)
                    users = {rows[0]: rows[1] for rows in reader}
            else:
                # Tạo tài khoản mặc định nếu chưa có
                default_password = 'admin'
                users['admin'] = default_password
                self.save_users()
                messagebox.showinfo("Thông báo", "Tạo tài khoản 'admin' mặc định với mật khẩu 'admin'.")

        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải dữ liệu người dùng: {e}")

class ParkingManagementApp:
    def lighten_color(self, hex_color, amount=0.15):
        try:
            hex_color = hex_color.lstrip('#')
            r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
            r = int(r + (255 - r) * amount)
            g = int(g + (255 - g) * amount)
            b = int(b + (255 - b) * amount)
            return f"#{r:02x}{g:02x}{b:02x}"
        except:
            return hex_color

    def __init__(self, master):
        self.master = master
        master.title("Hệ thống Quản lý Bãi Đỗ Xe")
        master.geometry("1280x780")
        master.resizable(True, True)

        # ── PREMIUM DARK PALETTE ──
        BG    = "#0D1117";  PANEL = "#161B22";  ELEV  = "#21262D"
        BDR   = "#30363D";  T1    = "#E6EDF3";  T2    = "#8B949E"
        CYAN  = "#22D3EE";  PURP  = "#A855F7";  GRN   = "#3FB950"
        AMB   = "#D29922";  BLUE  = "#1F6FEB";  RED   = "#DA3633"
        master.configure(bg=BG)

        style = ttk.Style(); style.theme_use("clam")
        style.configure("Treeview", background=PANEL, foreground=T1,
                        fieldbackground=PANEL, rowheight=30, borderwidth=0)
        style.configure("Treeview.Heading", background=ELEV, foreground=T2,
                        font=("Arial",9,"bold"), relief="flat")
        style.map("Treeview", background=[("selected","#1F3A5F")],
                  foreground=[("selected", CYAN)])
        style.configure("TCombobox", fieldbackground=ELEV, background=ELEV,
                        foreground=T1, arrowcolor=T2, borderwidth=0)
        style.map("TCombobox", fieldbackground=[("readonly", ELEV)],
                  selectbackground=[("readonly", BLUE)],
                  selectforeground=[("readonly", "white")])
        style.configure("TNotebook", background=PANEL, borderwidth=0)
        style.configure("TNotebook.Tab", background=ELEV, foreground=T2,
                        padding=[10,5], font=("Arial",8,"bold"))
        style.map("TNotebook.Tab", background=[("selected",BLUE)],
                  foreground=[("selected","white")])

        # ── LAYOUT: sidebar | center | right ──
        
        # Load custom image icons
        self.images = {}
        icon_names = ["home", "car", "report", "settings", "user", "dashboard_car", "dashboard_today", "dashboard_revenue", "dashboard_slots"]
        for name in icon_names:
            try:
                img = tk.PhotoImage(file=f"icons/{name}.png")
                self.images[name] = img
            except:
                self.images[name] = None
        
        outer = tk.Frame(master, bg=BG); outer.pack(fill="both", expand=True)

        # SIDEBAR
        sb = tk.Frame(outer, bg="#010409", width=75); sb.pack(side="left", fill="y")
        sb.pack_propagate(False)
        logo = tk.Frame(sb, bg=BLUE, height=64); logo.pack(fill="x")
        logo.pack_propagate(False)
        tk.Label(logo, text="P", font=("Arial",22,"bold"), bg=BLUE, fg="white").pack(expand=True)
        cmds = {
            "Home": self.refresh_all_data,
            "Cars": self.open_add_car_window,
            "Report": self.generate_revenue_report_text,
            "Config": self.open_rate_config
        }
        
        labels_vi = {
            "Home": "Trang chủ",
            "Cars": "Xe vào/ra",
            "Report": "Báo cáo",
            "Config": "Cài đặt"
        }
        
        for ico, tip in [("🏠","Home"),("🚗","Cars"),("📊","Report"),("⚙","Config")]:
            f = tk.Frame(sb, bg="#010409", cursor="hand2")
            f.pack(fill="x", pady=6)
            
            lbl_ico = tk.Label(f, text=ico, font=("Arial",18), bg="#010409", fg=T2)
            lbl_ico.pack()
            
            lbl_txt = tk.Label(f, text=labels_vi[tip], font=("Arial",8,"bold"), bg="#010409", fg=T2)
            lbl_txt.pack()
            
            # Bind events
            if tip in cmds:
                f.bind("<Button-1>", lambda e, c=cmds[tip]: c())
                lbl_ico.bind("<Button-1>", lambda e, c=cmds[tip]: c())
                lbl_txt.bind("<Button-1>", lambda e, c=cmds[tip]: c())
                
        user_f = tk.Frame(sb, bg="#010409", cursor="hand2")
        user_f.pack(side="bottom", fill="x", pady=14)
        user_lbl = tk.Label(user_f, text="👤", font=("Arial",18), bg="#010409", fg=T2)
        user_lbl.pack()
        user_txt = tk.Label(user_f, text="Tài khoản", font=("Arial",8,"bold"), bg="#010409", fg=T2)
        user_txt.pack()
        user_f.bind("<Button-1>", lambda e: self.manage_users())
        user_lbl.bind("<Button-1>", lambda e: self.manage_users())
        user_txt.bind("<Button-1>", lambda e: self.manage_users())

        # CENTER
        center = tk.Frame(outer, bg=BG); center.pack(side="left", fill="both", expand=True)

        # RIGHT PANEL
        rp = tk.Frame(outer, bg=PANEL, width=265); rp.pack(side="right", fill="y")
        rp.pack_propagate(False)
        tk.Frame(outer, bg=BDR, width=1).place(relx=1,rely=0,anchor="ne")  # border

        # ── CENTER HEADER ──
        hdr = tk.Frame(center, bg=PANEL, height=62); hdr.pack(fill="x")
        hdr.pack_propagate(False)
        ta = tk.Frame(hdr, bg=PANEL); ta.pack(side="left", padx=18, pady=10)
        tk.Label(ta, text="Bảng Điều Khiển Thông Minh",
                 font=("Arial",15,"bold"), bg=PANEL, fg=T1).pack(anchor="w")
        tk.Label(ta, text="Smart Parking Management System  v2.0 PRO",
                 font=("Arial",8), bg=PANEL, fg=T2).pack(anchor="w")
        tk.Frame(center, bg=BDR, height=1).pack(fill="x")

        # ── STAT CARDS ──
        srow = tk.Frame(center, bg=BG); srow.pack(fill="x", padx=14, pady=10)
        def card(par, title, accent, img_name, fallback_icon):
            wrap = tk.Frame(par, bg=accent, bd=0)
            wrap.pack(side="left", expand=True, fill="both", padx=5)
            inner = tk.Frame(wrap, bg=PANEL, bd=0)
            inner.pack(fill="both", expand=True, padx=0, pady=(3,0))
            top = tk.Frame(inner, bg=PANEL); top.pack(fill="x", padx=12, pady=(10,2))
            
            if self.images.get(img_name):
                img = self.images[img_name].subsample(2, 2)
                self.images[img_name+"_small"] = img  # keep reference
                tk.Label(top, image=img, bg=PANEL).pack(side="left")
            else:
                tk.Label(top, text=fallback_icon, font=("Arial",14), bg=PANEL, fg=accent).pack(side="left")
                
            tk.Label(top, text=title, font=("Arial",8,"bold"), bg=PANEL, fg=T2).pack(side="left", padx=6)
            v = tk.Label(inner, text="0", font=("Arial",26,"bold"), bg=PANEL, fg=T1, anchor="w")
            v.pack(fill="x", padx=14, pady=(0,10))
            return v
            
        self.total_cars_label       = card(srow,"XE ĐANG ĐỖ",  CYAN, "dashboard_car", "🚗")
        self.total_today_cars_label = card(srow,"LƯỢT HÔM NAY", PURP, "dashboard_today", "📋")
        self.total_revenue_label    = card(srow,"DOANH THU",    GRN,  "dashboard_revenue", "💰")
        self.available_slots_label  = card(srow,"CHỖ TRỐNG",    AMB,  "dashboard_slots", "🅿")

        # ── FORM ──
        fcard = tk.Frame(center, bg=PANEL, highlightbackground=BDR, highlightthickness=1)
        fcard.pack(fill="x", padx=14, pady=(0,8))
        fhdr = tk.Frame(fcard, bg=ELEV); fhdr.pack(fill="x")
        tk.Label(fhdr, text="✏  Nhập Thông Tin Xe", font=("Arial",9,"bold"),
                 bg=ELEV, fg=T1, padx=14, pady=7).pack(side="left")
        ff = tk.Frame(fcard, bg=PANEL); ff.pack(fill="x", padx=14, pady=10)
        ff.columnconfigure(1, weight=1); ff.columnconfigure(3, weight=1)

        def flbl(t, r, c): tk.Label(ff, text=t, font=("Arial",9), bg=PANEL, fg=T2).grid(
                row=r, column=c, sticky="w", padx=(0,6), pady=3)
        def fent(r, c):
            fr = tk.Frame(ff, bg=BDR); fr.grid(row=r, column=c, sticky="ew", padx=(0,10), pady=3)
            e = tk.Entry(fr, font=("Consolas",10), bg=ELEV, fg=T1,
                         insertbackground=CYAN, bd=0, relief="flat")
            e.pack(fill="x", padx=1, pady=1, ipady=5); return e

        flbl("🔢 Biển số xe", 0, 0)
        bs_fr = tk.Frame(ff, bg=BDR)
        bs_fr.grid(row=0, column=1, sticky="ew", padx=(0,10), pady=3)
        self.bien_so_entry = tk.Entry(bs_fr, font=("Consolas",10), bg=ELEV, fg=T1, insertbackground=CYAN, bd=0, relief="flat")
        self.bien_so_entry.pack(side="left", fill="x", expand=True, padx=(1,0), pady=1, ipady=5)
        
        def simulate_ai_scan():
            import random, string
            prefixes = ['29', '30', '51', '43', '65', '15']
            series = random.choice(string.ascii_uppercase)
            if random.random() > 0.5: series += random.choice(string.ascii_uppercase)
            else: series += str(random.randint(1, 9))
            number = f"{random.randint(100, 999)}.{random.randint(10, 99)}"
            plate = f"{random.choice(prefixes)}{series}-{number}"
            self.bien_so_entry.delete(0, tk.END)
            self.bien_so_entry.insert(0, plate)
            self.loai_xe_combobox.set(random.choice(list(parking_rates.keys())))
            
        scan_btn = tk.Button(bs_fr, text="📷 ALPR", command=simulate_ai_scan, font=("Arial",8,"bold"), bg="#8B5CF6", fg="white", relief="flat", cursor="hand2")
        scan_btn.pack(side="right", padx=1, pady=1, ipady=3)
        flbl("🚙 Loại xe",   0, 2)
        cf = tk.Frame(ff, bg=BDR); cf.grid(row=0, column=3, sticky="ew", pady=3)
        self.loai_xe_combobox = ttk.Combobox(cf, values=list(parking_rates.keys()),
                                             state="readonly", font=("Arial",10))
        self.loai_xe_combobox.pack(fill="x", padx=1, pady=1, ipady=3)
        self.loai_xe_combobox.set("Ô tô 4 chỗ")

        flbl("🕐 Thời gian vào", 1, 0); self.time_in_entry  = fent(1,1)
        self.time_in_entry.insert(0, datetime.datetime.now().strftime("%d/%m/%Y %H:%M"))
        flbl("🚪 Thời gian ra",  1, 2); self.time_out_entry = fent(1,3)

        brow = tk.Frame(fcard, bg=PANEL); brow.pack(fill="x", padx=14, pady=(0,12))
        def abtn(par, txt, cmd, bg, hv):
            b = tk.Button(par, text=txt, command=cmd, font=("Arial",9,"bold"),
                          bg=bg, fg="white", relief="flat", bd=0, cursor="hand2",
                          activebackground=hv, activeforeground="white", padx=14, pady=6)
            b.bind("<Enter>", lambda e,b=b,h=hv: b.config(bg=h))
            b.bind("<Leave>", lambda e,b=b,c=bg: b.config(bg=c))
            b.pack(side="left", padx=(0,5)); return b
        abtn(brow,"＋ Thêm xe",  self.add_car_from_main_form, "#238636","#2EA043")
        abtn(brow,"✎ Cập nhật", self.update_car,              "#1F6FEB","#388BFD")
        abtn(brow,"↗ Rời bãi",  self.exit_car,                "#9E6A03","#BB8009")
        abtn(brow,"✕ Xóa",      self.delete_car,              "#B62324","#DA3633")

        # ── FILTER BAR ──
        fbar = tk.Frame(center, bg=PANEL, highlightbackground=BDR, highlightthickness=1)
        fbar.pack(fill="x", padx=14, pady=(0,6))
        fi = tk.Frame(fbar, bg=PANEL); fi.pack(fill="x", padx=12, pady=7)
        tk.Label(fi, text="Lọc:", font=("Arial",9), bg=PANEL, fg=T2).pack(side="left")
        self.status_filter_combobox = ttk.Combobox(
            fi, values=["Tất cả","Đang đỗ","Đã rời bãi"], width=11, state="readonly")
        self.status_filter_combobox.set("Tất cả")
        self.status_filter_combobox.pack(side="left", padx=5)
        self.status_filter_combobox.bind("<<ComboboxSelected>>", self.apply_treeview_filter)
        sf = tk.Frame(fi, bg=BDR); sf.pack(side="left", padx=5)
        self.search_entry = tk.Entry(sf, font=("Consolas",9), bg=ELEV, fg=T1,
                                     insertbackground=CYAN, bd=0, relief="flat", width=20)
        self.search_entry.pack(padx=1, pady=1, ipady=4)
        self.search_entry.bind("<Return>", lambda e: self.search_car())
        abtn(fi,"🔍 Tìm",   self.search_car,   "#1F6FEB","#388BFD")
        abtn(fi,"↺ Reset",  self.clear_entries, ELEV,     BDR)

        # ── TABLE ──
        tc = tk.Frame(center, bg=PANEL, highlightbackground=BDR, highlightthickness=1)
        tc.pack(fill="both", expand=True, padx=14, pady=(0,12))
        thdr = tk.Frame(tc, bg=ELEV); thdr.pack(fill="x")
        tk.Label(thdr, text="📋  Danh Sách Xe Trong Bãi", font=("Arial",9,"bold"),
                 bg=ELEV, fg=T1, padx=14, pady=7).pack(side="left")
        cols = ("ID","Biển số","Loại xe","Thời gian vào","Thời gian ra",
                "Số giờ đỗ","Thành tiền (VNĐ)","Trạng thái")
        tg = tk.Frame(tc, bg=PANEL); tg.pack(fill="both", expand=True)
        self.car_tree = ttk.Treeview(tg, columns=cols, show="headings")
        cw = {"ID":38,"Biển số":105,"Loại xe":95,"Thời gian vào":125,
              "Thời gian ra":125,"Số giờ đỗ":72,"Thành tiền (VNĐ)":115,"Trạng thái":88}
        for c in cols:
            self.car_tree.heading(c, text=c)
            self.car_tree.column(c, width=cw.get(c,90), anchor="center")
        self.car_tree.tag_configure("park", foreground=CYAN)
        self.car_tree.tag_configure("exit", foreground=GRN)
        vsb = ttk.Scrollbar(tg, orient="vertical",   command=self.car_tree.yview)
        hsb = ttk.Scrollbar(tg, orient="horizontal", command=self.car_tree.xview)
        self.car_tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        self.car_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        tg.rowconfigure(0, weight=1); tg.columnconfigure(0, weight=1)
        self.car_tree.bind("<<TreeviewSelect>>", self.load_selected_car_to_entries)

        # ── RIGHT PANEL ──
        rphdr = tk.Frame(rp, bg=ELEV, height=62); rphdr.pack(fill="x")
        rphdr.pack_propagate(False)
        tk.Label(rphdr, text="⚡  Chức Năng", font=("Arial",11,"bold"),
                 bg=ELEV, fg=T1).pack(expand=True)
        tk.Frame(rp, bg=BDR, height=1).pack(fill="x")
        ff2 = tk.Frame(rp, bg=PANEL); ff2.pack(fill="x", padx=6, pady=6)
        self.add_function_buttons(ff2)

        # Clock box
        ck = tk.Frame(rp, bg="#0D1117", highlightbackground=BDR, highlightthickness=1)
        ck.pack(fill="x", padx=8, pady=(6,0))
        tk.Label(ck, text="HỆ THỐNG SMART PARKING", font=("Arial",8,"bold"),
                 bg="#0D1117", fg=T2).pack(pady=(8,2))
        self.clock_label = tk.Label(ck, text="", font=("Arial",30,"bold"),
                                    bg="#0D1117", fg="#FF6B35")
        self.clock_label.pack()
        self.date_label  = tk.Label(ck, text="", font=("Arial",13,"bold"),
                                    bg="#0D1117", fg="#FF6B35")
        self.date_label.pack()
        tk.Label(ck, text="● Đang hoạt động ổn định", font=("Arial",8),
                 bg="#0D1117", fg="#3FB950").pack(pady=(4,2))
        tk.Label(ck, text="Phiên bản 2.0.1 PRO\n© 2026 Bản quyền thuộc về Bạn",
                 font=("Arial",7), bg="#0D1117", fg=T2).pack(pady=(0,8))

        # Mini Map
        self.map_frame = tk.Frame(rp, bg=ELEV, highlightbackground=BDR, highlightthickness=1)
        self.map_frame.pack(fill="both", expand=True, padx=8, pady=(12, 8))
        tk.Label(self.map_frame, text="🗺  SƠ ĐỒ BÃI ĐỖ", font=("Arial",9,"bold"), bg=ELEV, fg=T2).pack(pady=5)
        self.map_canvas = tk.Canvas(self.map_frame, bg=PANEL, bd=0, highlightthickness=0)
        self.map_canvas.pack(fill="both", expand=True, padx=5, pady=(0,5))

        self.user_manager_window = None
        self.update_clock()
        self.refresh_all_data(show_msg=False)

    def draw_parking_map(self):
        if not hasattr(self, 'map_canvas'): return
        self.map_canvas.delete("all")
        self.map_canvas.update_idletasks()
        w = self.map_canvas.winfo_width()
        h = self.map_canvas.winfo_height()
        if w < 10 or h < 10:
            self.master.after(200, self.draw_parking_map)
            return

        total_slots = sum(parking_slots.values())
        occupied = sum(occupied_slots.values())
        if total_slots == 0: total_slots = 1
        
        cols = 5
        rows = max(2, (total_slots + cols - 1) // cols)
        
        slot_w = w / cols
        slot_h = h / rows
        
        slots_states = ["occupied"] * occupied + ["free"] * (total_slots - occupied)
        
        for i in range(total_slots):
            r = i // cols
            c = i % cols
            x1 = c * slot_w + 2
            y1 = r * slot_h + 2
            x2 = (c + 1) * slot_w - 2
            y2 = (r + 1) * slot_h - 2
            
            if slots_states[i] == "occupied":
                color = "#1F3A5F"
                border = "#1F6FEB"
            else:
                color = "#21262D"
                border = "#30363D"
            
            self.map_canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline=border, width=1, tags="slot")
            
            if slots_states[i] == "occupied":
                self.map_canvas.create_text((x1+x2)/2, (y1+y2)/2, text="🚗", fill="white", font=("Arial", int(slot_h/2.5)))
            else:
                self.map_canvas.create_text((x1+x2)/2, (y1+y2)/2, text=str(i+1), fill="#8B949E", font=("Arial", int(slot_h/4)))

    def update_clock(self):
        now = datetime.datetime.now()
        self.clock_label.config(text=now.strftime("%H:%M:%S"))
        self.date_label.config(text=now.strftime("%d/%m/%Y"))
        self.master.after(1000, self.update_clock)


    def add_car_from_main_form(self):
        global next_car_id
        bien_so = self.bien_so_entry.get().strip().upper()
        loai_xe = self.loai_xe_combobox.get()
        time_in_str = self.time_in_entry.get().strip()

        if not all([bien_so, loai_xe, time_in_str]):
            messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ thông tin.")
            return

        if not re.match(r'^[A-Z0-9-]+$', bien_so):
            messagebox.showerror("Lỗi", "Biển số chỉ được chứa chữ cái, số và dấu gạch ngang.")
            return

        try:
            datetime.datetime.strptime(time_in_str, "%d/%m/%Y %H:%M")
        except ValueError:
            messagebox.showerror("Lỗi định dạng", "Thời gian phải là DD/MM/YYYY HH:MM.")
            return

        if loai_xe not in parking_slots or loai_xe not in occupied_slots:
            messagebox.showerror("Lỗi", "Loại xe không hợp lệ. Vui lòng kiểm tra lại cấu hình.")
            return

        if occupied_slots[loai_xe] >= parking_slots[loai_xe]:
            messagebox.showwarning("Hết chỗ", f"Không còn chỗ trống cho loại xe '{loai_xe}'.")
            return

        for car in car_data:
            if car['bien_so'] == bien_so and car.get('thoi_gian_ra') == '':
                messagebox.showwarning("Xe đã tồn tại", f"Xe {bien_so} đang đỗ trong bãi. Vui lòng kiểm tra lại.")
                return

        new_car = {
            'id': next_car_id,
            'bien_so': bien_so,
            'loai_xe': loai_xe,
            'thoi_gian_vao': time_in_str,
            'thoi_gian_ra': '',
            'tg_do': '',
            'thanh_tien': ''
        }
        car_data.append(new_car)
        occupied_slots[loai_xe] += 1
        next_car_id += 1
        messagebox.showinfo("Thành công", f"Xe {bien_so} đã vào bãi lúc {time_in_str}.")
        self.update_stats()
        self.refresh_treeview()
        self.save_car_data()
        self.clear_entries()


    def add_function_buttons(self, parent_frame):
        # Header Tabs
        tab_header = tk.Frame(parent_frame, bg="#0D1117")
        tab_header.pack(fill="x", padx=10, pady=(5, 0))
        
        # Content Area
        tab_content = tk.Frame(parent_frame, bg="#161B22", highlightbackground="#30363D", highlightthickness=1)
        tab_content.pack(fill="both", expand=True, padx=10, pady=(0, 5))
        
        self.frames = {}
        self.tab_btns = []
        
        def show_tab(tab_name, btn):
            for f in self.frames.values():
                f.pack_forget()
            self.frames[tab_name].pack(fill="both", expand=True, pady=5)
            for b in self.tab_btns:
                b.config(bg="#0D1117", fg="#8B949E")
            btn.config(bg="#161B22", fg="#22D3EE")
            
        for t_name in ["Quản lý", "Báo cáo", "Hệ thống"]:
            self.frames[t_name] = tk.Frame(tab_content, bg="#161B22")
            
        def make_tab_btn(text, tab_name):
            b = tk.Button(tab_header, text=text, font=("Arial", 9, "bold"), bg="#0D1117", fg="#8B949E", relief="flat", bd=0, cursor="hand2")
            b.config(command=lambda tn=tab_name, btn=b: show_tab(tn, btn))
            b.pack(side="left", fill="x", expand=True, ipady=6)
            self.tab_btns.append(b)
            return b

        t1 = make_tab_btn("🚗 Quản lý", "Quản lý")
        t2 = make_tab_btn("💰 Báo cáo", "Báo cáo")
        t3 = make_tab_btn("⚙️ Cài đặt", "Hệ thống")

        def add_buttons_to_tab(tab, buttons):
            # 1 column layout
            for text, cmd in buttons:
                btn = tk.Button(tab, text=text, command=cmd, bg="#21262D", fg="#E6EDF3", font=("Arial", 9), relief="flat", bd=0, cursor="hand2", anchor="w", padx=15)
                btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#30363D", fg="#22D3EE"))
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#21262D", fg="#E6EDF3"))
                btn.pack(fill="x", padx=10, pady=3, ipady=5)

        tab1_btns = [
            ("Thêm xe vào bãi", self.open_add_car_window),
            ("Ghi nhận xe ra bãi", self.exit_car),
            ("Cập nhật thông tin xe", self.update_car),
            ("Tìm kiếm (Biển số)", self.search_car_window),
            ("Xem DS xe đang đỗ", lambda: self.status_filter_combobox.set("Đang đỗ") or self.apply_treeview_filter()),
            ("QL số lượng chỗ trống", self.manage_parking_slots),
            ("Xóa toàn bộ dữ liệu xe", self.delete_all_cars),
        ]
        add_buttons_to_tab(self.frames["Quản lý"], tab1_btns)
        
        tab2_btns = [
            ("Xem lịch sử giao dịch", self.show_history_window),
            ("Báo cáo doanh thu", self.generate_revenue_report_text),
            ("Nhắc nhở thanh toán", self.send_payment_reminder),
            ("Xuất dữ liệu CSV", self.export_to_csv),
        ]
        add_buttons_to_tab(self.frames["Báo cáo"], tab2_btns)
        
        tab3_btns = [
            ("Cấu hình biểu phí", self.open_rate_config),
            ("Quản lý người dùng", self.manage_users),
            ("Xóa dữ liệu ngày", self.reset_daily_data),
            ("Đăng xuất hệ thống", self.logout),
        ]
        add_buttons_to_tab(self.frames["Hệ thống"], tab3_btns)

        # Nút Refresh nổi bật dưới cùng
        btn_refresh = tk.Button(parent_frame, text="🔄 LÀM MỚI DỮ LIỆU", command=self.refresh_all_data, font=("Arial", 10, "bold"), bg="#1F6FEB", fg="white", relief="flat", bd=0, cursor="hand2")
        btn_refresh.bind("<Enter>", lambda e, b=btn_refresh: b.config(bg="#388BFD"))
        btn_refresh.bind("<Leave>", lambda e, b=btn_refresh: b.config(bg="#1F6FEB"))
        btn_refresh.pack(pady=(5, 10), fill="x", padx=10, side="bottom", ipady=8)
        
        # Mở tab mặc định
        show_tab("Quản lý", t1)

    def open_add_car_window(self):
        add_car_window = tk.Toplevel(self.master)
        add_car_window.title("Thêm Xe Vào Bãi")
        add_car_window.geometry("400x300")
        add_car_window.configure(bg="#F0F0F0")

        tk.Label(add_car_window, text="THÊM XE VÀO BÃI", font=("Arial", 14, "bold"), bg="#E0F2F7", fg="#1976D2").pack(pady=10, fill="x")

        form_frame = tk.Frame(add_car_window, bg="#FFFFFF", bd=2, relief="groove")
        form_frame.pack(pady=10, padx=10, fill="both", expand=True)
        form_frame.grid_columnconfigure(1, weight=1)

        tk.Label(form_frame, text="Biển số xe:", font=("Arial", 10), bg="#FFFFFF").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        bien_so_entry = tk.Entry(form_frame, width=30, font=("Arial", 10), bd=1, relief="solid")
        bien_so_entry.grid(row=0, column=1, padx=10, pady=5, sticky="ew")

        tk.Label(form_frame, text="Loại xe:", font=("Arial", 10), bg="#FFFFFF").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        loai_xe_combobox = ttk.Combobox(form_frame, values=list(parking_rates.keys()), width=27, font=("Arial", 10))
        loai_xe_combobox.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        loai_xe_combobox.set("Ô tô 4 chỗ")

        tk.Label(form_frame, text="Thời gian vào:", font=("Arial", 10), bg="#FFFFFF").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        time_in_entry = tk.Entry(form_frame, width=30, font=("Arial", 10), bd=1, relief="solid")
        time_in_entry.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
        time_in_entry.insert(0, datetime.datetime.now().strftime("%d/%m/%Y %H:%M"))

        button_frame = tk.Frame(form_frame, bg="#FFFFFF")
        button_frame.grid(row=3, column=0, columnspan=2, pady=10)

        def add_new_car():
            global next_car_id
            bien_so = bien_so_entry.get().strip().upper()
            loai_xe = loai_xe_combobox.get()
            time_in_str = time_in_entry.get().strip()

            if not all([bien_so, loai_xe, time_in_str]):
                messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ thông tin.")
                return

            if not re.match(r'^[A-Z0-9-]+$', bien_so):
                messagebox.showerror("Lỗi", "Biển số chỉ được chứa chữ cái, số và dấu gạch ngang.")
                return

            try:
                datetime.datetime.strptime(time_in_str, "%d/%m/%Y %H:%M")
            except ValueError:
                messagebox.showerror("Lỗi định dạng", "Thời gian phải là DD/MM/YYYY HH:MM.")
                return

            if loai_xe not in parking_slots or loai_xe not in occupied_slots:
                messagebox.showerror("Lỗi", "Loại xe không hợp lệ. Vui lòng kiểm tra lại cấu hình.")
                return

            if occupied_slots[loai_xe] >= parking_slots[loai_xe]:
                messagebox.showwarning("Hết chỗ", f"Không còn chỗ trống cho loại xe '{loai_xe}'.")
                return

            for car in car_data:
                if car['bien_so'] == bien_so and car.get('thoi_gian_ra') == '':
                    messagebox.showwarning("Xe đã tồn tại", f"Xe {bien_so} đang đỗ trong bãi. Vui lòng kiểm tra lại.")
                    return

            new_car = {
                'id': next_car_id,
                'bien_so': bien_so,
                'loai_xe': loai_xe,
                'thoi_gian_vao': time_in_str,
                'thoi_gian_ra': '',
                'tg_do': '',
                'thanh_tien': ''
            }
            car_data.append(new_car)
            occupied_slots[loai_xe] += 1
            next_car_id += 1
            messagebox.showinfo("Thành công", f"Xe {bien_so} đã vào bãi lúc {time_in_str}.")
            self.update_stats()
            self.refresh_treeview()
            self.save_car_data()
            add_car_window.destroy()

        tk.Button(button_frame, text="Thêm", command=add_new_car, width=12, font=("Arial", 10, "bold"), bg="#00C853", fg="white", relief="raised", bd=2).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Đóng", command=add_car_window.destroy, width=12, font=("Arial", 10, "bold"), bg="#F44336", fg="white", relief="raised", bd=2).pack(side=tk.LEFT, padx=10)

    def refresh_all_data(self, show_msg=True):
        self.load_car_data()
        self.load_parking_config()
        self.update_stats()
        self.refresh_treeview()
        self.clear_entries()
        if show_msg:
            messagebox.showinfo("Làm mới", "Tất cả dữ liệu đã được làm mới.")

    def load_car_data(self):
        global car_data, next_car_id, occupied_slots
        car_data.clear()
        occupied_slots = {key: 0 for key in occupied_slots}  # Reset occupied slots
        try:
            if os.path.exists('car_data.csv'):
                with open('car_data.csv', 'r', encoding='utf-8') as csvfile:
                    reader = csv.DictReader(csvfile)
                    for row in reader:
                        car = {
                            'id': int(row['id']),
                            'bien_so': row['bien_so'],
                            'loai_xe': row['loai_xe'],
                            'thoi_gian_vao': row['thoi_gian_vao'],
                            'thoi_gian_ra': row['thoi_gian_ra'] if row['thoi_gian_ra'] else '',
                            'tg_do': float(row['tg_do']) if row['tg_do'] else '',
                            'thanh_tien': int(row['thanh_tien']) if row['thanh_tien'] else ''
                        }
                        car_data.append(car)
                        if car['thoi_gian_ra'] == '' and car['loai_xe'] in occupied_slots:
                            occupied_slots[car['loai_xe']] += 1
                next_car_id = max([car['id'] for car in car_data], default=0) + 1
            else:
                # Dữ liệu mẫu
                car_data.extend([
                    {'id': 1, 'bien_so': '29A-123.45', 'loai_xe': 'Ô tô 4 chỗ', 'thoi_gian_vao': '01/08/2025 08:00', 'thoi_gian_ra': '', 'tg_do': '', 'thanh_tien': ''},
                    {'id': 2, 'bien_so': '30B-678.90', 'loai_xe': 'Xe máy', 'thoi_gian_vao': '01/08/2025 09:30', 'thoi_gian_ra': '', 'tg_do': '', 'thanh_tien': ''},
                    {'id': 3, 'bien_so': '34C-111.22', 'loai_xe': 'Ô tô 7 chỗ', 'thoi_gian_vao': '01/08/2025 14:00', 'thoi_gian_ra': '01/08/2025 16:00', 'tg_do': 2.0, 'thanh_tien': 24000},
                    {'id': 4, 'bien_so': '51D-333.44', 'loai_xe': 'Xe tải nhỏ', 'thoi_gian_vao': '01/08/2025 10:00', 'thoi_gian_ra': '', 'tg_do': '', 'thanh_tien': ''},
                ])
                for car in car_data:
                    if car['thoi_gian_ra'] == '':
                        if car['loai_xe'] in occupied_slots:
                            occupied_slots[car['loai_xe']] += 1
                next_car_id = len(car_data) + 1
            self.refresh_treeview()
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải dữ liệu xe: {e}")

    def save_car_data(self):
        try:
            with open('car_data.csv', 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=['id', 'bien_so', 'loai_xe', 'thoi_gian_vao', 'thoi_gian_ra', 'tg_do', 'thanh_tien'])
                writer.writeheader()
                for car in car_data:
                    car_copy = car.copy()
                    car_copy['tg_do'] = str(car_copy.get('tg_do', '')) if car_copy.get('tg_do', '') != '' else ''
                    car_copy['thanh_tien'] = str(car_copy.get('thanh_tien', '')) if car_copy.get('thanh_tien', '') != '' else ''
                    writer.writerow(car_copy)
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu dữ liệu xe: {e}")

    def exit_car(self):
        selected_item = self.car_tree.focus()
        if not selected_item:
            messagebox.showwarning("Chưa chọn xe", "Vui lòng chọn xe cần tính tiền.")
            return

        selected_car_id = self.car_tree.item(selected_item, 'values')[0]
        if not selected_car_id:
            messagebox.showwarning("Lỗi", "ID xe không hợp lệ. Vui lòng chọn lại.")
            return

        selected_car_index = -1
        for i, car in enumerate(car_data):
            if str(car['id']) == str(selected_car_id):
                selected_car_index = i
                break

        if selected_car_index == -1:
            messagebox.showwarning("Lỗi", "Không tìm thấy xe này trong dữ liệu. Vui lòng kiểm tra lại hoặc làm mới danh sách.")
            return

        car_record = car_data[selected_car_index]

        if car_record.get('thoi_gian_ra') != '':
            messagebox.showwarning("Trạng thái", f"Xe {car_record['bien_so']} đã rời bãi rồi.")
            return

        thoi_gian_ra = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

        try:
            thoi_gian_vao_dt = datetime.datetime.strptime(car_record['thoi_gian_vao'], "%d/%m/%Y %H:%M")
            thoi_gian_ra_dt = datetime.datetime.strptime(thoi_gian_ra, "%d/%m/%Y %H:%M")

            if thoi_gian_ra_dt < thoi_gian_vao_dt:
                messagebox.showerror("Lỗi thời gian", "Thời gian ra không thể nhỏ hơn thời gian vào.")
                return

            duration = thoi_gian_ra_dt - thoi_gian_vao_dt
            hours_parked = duration.total_seconds() / 3600

            if hours_parked < 0:
                messagebox.showerror("Lỗi thời gian", "Thời gian đỗ không hợp lệ.")
                return

            loai_xe = car_record['loai_xe']
            price_per_hour = parking_rates.get(loai_xe, parking_rates["Khác"])
            billed_hours = max(1, int(hours_parked + 0.99))
            thanh_tien = billed_hours * price_per_hour

            car_record['thoi_gian_ra'] = thoi_gian_ra
            car_record['tg_do'] = round(hours_parked, 2)
            car_record['thanh_tien'] = thanh_tien
            if loai_xe in occupied_slots and occupied_slots[loai_xe] > 0:
                occupied_slots[loai_xe] -= 1

            # Tạo Hóa Đơn (Receipt) chuyên nghiệp
            receipt = tk.Toplevel(self.master)
            receipt.title("Hóa Đơn Thanh Toán")
            receipt.geometry("350x450")
            receipt.configure(bg="#F9FAFB")
            
            # Header
            tk.Label(receipt, text="HÓA ĐƠN ĐỖ XE", font=("Arial", 16, "bold"), bg="#F9FAFB", fg="#111827").pack(pady=(20, 5))
            tk.Label(receipt, text="Smart Parking System PRO", font=("Arial", 9), bg="#F9FAFB", fg="#6B7280").pack(pady=(0, 15))
            tk.Frame(receipt, bg="#D1D5DB", height=1).pack(fill="x", padx=20)
            
            # Details
            details_frame = tk.Frame(receipt, bg="#F9FAFB")
            details_frame.pack(fill="both", expand=True, padx=30, pady=15)
            
            def add_row(lbl, val, bold=False):
                f = tk.Frame(details_frame, bg="#F9FAFB")
                f.pack(fill="x", pady=4)
                tk.Label(f, text=lbl, font=("Arial", 10), bg="#F9FAFB", fg="#4B5563").pack(side="left")
                font_val = ("Arial", 10, "bold") if bold else ("Arial", 10)
                tk.Label(f, text=val, font=font_val, bg="#F9FAFB", fg="#111827").pack(side="right")

            add_row("Biển số xe:", car_record['bien_so'], True)
            add_row("Loại xe:", car_record['loai_xe'])
            add_row("Giờ vào:", car_record['thoi_gian_vao'])
            add_row("Giờ ra:", car_record['thoi_gian_ra'])
            add_row("Thời gian đỗ:", f"{car_record['tg_do']:.2f} giờ")
            
            tk.Frame(receipt, bg="#D1D5DB", height=1).pack(fill="x", padx=20)
            
            # Total
            total_frame = tk.Frame(receipt, bg="#F9FAFB")
            total_frame.pack(fill="x", padx=30, pady=15)
            tk.Label(total_frame, text="TỔNG TIỀN:", font=("Arial", 12, "bold"), bg="#F9FAFB", fg="#111827").pack(side="left")
            tk.Label(total_frame, text=f"{int(thanh_tien):,.0f} VNĐ", font=("Arial", 16, "bold"), bg="#F9FAFB", fg="#10B981").pack(side="right")
            
            # Button
            btn_close = tk.Button(receipt, text="🖨️ IN HÓA ĐƠN & ĐÓNG", command=receipt.destroy, font=("Arial", 10, "bold"), bg="#3B82F6", fg="white", relief="flat", cursor="hand2")
            btn_close.pack(fill="x", padx=30, pady=(0, 20), ipady=8)

            self.clear_entries()
            self.update_stats()
            self.save_car_data()
            self.refresh_treeview()

        except ValueError as e:
            messagebox.showerror("Lỗi định dạng", f"Lỗi định dạng thời gian: {e}.")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {e}")

    def update_car(self):
        selected_item = self.car_tree.focus()
        if not selected_item:
            messagebox.showwarning("Chưa chọn xe", "Vui lòng chọn xe cần cập nhật.")
            return

        selected_car_id = self.car_tree.item(selected_item, 'values')[0]

        selected_car_index = -1
        for i, car in enumerate(car_data):
            if str(car['id']) == str(selected_car_id):
                selected_car_index = i
                break

        if selected_car_index == -1:
            messagebox.showwarning("Lỗi", "Không tìm thấy xe để cập nhật.")
            return

        car_record = car_data[selected_car_index]
        old_loai_xe = car_record['loai_xe']
        new_bien_so = self.bien_so_entry.get().strip().upper()
        new_loai_xe = self.loai_xe_combobox.get()
        new_thoi_gian_vao = self.time_in_entry.get().strip()
        new_thoi_gian_ra = self.time_out_entry.get().strip()

        # Bổ sung logic kiểm tra biển số trùng lặp
        if new_bien_so and new_bien_so != car_record['bien_so']:
            for car in car_data:
                if car['bien_so'] == new_bien_so and car.get('thoi_gian_ra') == '':
                    messagebox.showwarning("Trùng biển số", f"Biển số '{new_bien_so}' đã được sử dụng bởi một xe đang đỗ khác.")
                    return

        # Bổ sung logic kiểm tra chỗ trống khi đổi loại xe
        if new_loai_xe != old_loai_xe and car_record.get('thoi_gian_ra') == '':
            if occupied_slots[new_loai_xe] >= parking_slots[new_loai_xe]:
                messagebox.showwarning("Hết chỗ", f"Không còn chỗ trống cho loại xe '{new_loai_xe}'.")
                return
            if occupied_slots[old_loai_xe] > 0:
                occupied_slots[old_loai_xe] -= 1
            occupied_slots[new_loai_xe] += 1

        if new_bien_so: car_record['bien_so'] = new_bien_so
        if new_loai_xe: car_record['loai_xe'] = new_loai_xe
        if new_thoi_gian_vao and new_thoi_gian_vao != car_record['thoi_gian_vao']:
            try:
                datetime.datetime.strptime(new_thoi_gian_vao, "%d/%m/%Y %H:%M")
                car_record['thoi_gian_vao'] = new_thoi_gian_vao
            except ValueError:
                messagebox.showwarning("Cập nhật thất bại", "Thời gian vào không hợp lệ. Định dạng phải là DD/MM/YYYY HH:MM.")
                return

        # Cập nhật thời gian ra
        if new_thoi_gian_ra and new_thoi_gian_ra != car_record['thoi_gian_ra']:
            if new_thoi_gian_ra.lower() in ('chưa ra', ''):
                if car_record['thoi_gian_ra'] != '': # Nếu xe đang có thời gian ra mà muốn chuyển về trạng thái 'đang đỗ'
                    car_record['thoi_gian_ra'] = ''
                    car_record['tg_do'] = ''
                    car_record['thanh_tien'] = ''
                    occupied_slots[new_loai_xe] += 1
            else:
                try:
                    datetime.datetime.strptime(new_thoi_gian_ra, "%d/%m/%Y %H:%M")
                    car_record['thoi_gian_ra'] = new_thoi_gian_ra
                    # Cập nhật thời gian đỗ và thành tiền
                    thoi_gian_vao_dt = datetime.datetime.strptime(car_record['thoi_gian_vao'], "%d/%m/%Y %H:%M")
                    thoi_gian_ra_dt = datetime.datetime.strptime(new_thoi_gian_ra, "%d/%m/%Y %H:%M")
                    duration = thoi_gian_ra_dt - thoi_gian_vao_dt
                    hours_parked = duration.total_seconds() / 3600
                    price_per_hour = parking_rates.get(new_loai_xe, parking_rates["Khác"])
                    billed_hours = max(1, int(hours_parked + 0.99))
                    thanh_tien = billed_hours * price_per_hour
                    car_record['tg_do'] = round(hours_parked, 2)
                    car_record['thanh_tien'] = thanh_tien
                    if car_record['thoi_gian_ra'] == '':
                        if occupied_slots[new_loai_xe] > 0:
                            occupied_slots[new_loai_xe] -= 1

                except ValueError:
                    messagebox.showwarning("Cập nhật thất bại", "Thời gian ra không hợp lệ. Định dạng phải là DD/MM/YYYY HH:MM.")
                    return

        messagebox.showinfo("Cập nhật", "Thông tin xe đã được cập nhật thành công.")
        self.save_car_data()
        self.refresh_treeview()
        self.update_stats()
        self.clear_entries()

    def delete_car(self):
        selected_item = self.car_tree.focus()
        if not selected_item:
            messagebox.showwarning("Chưa chọn xe", "Vui lòng chọn xe cần xóa.")
            return

        selected_car_id = self.car_tree.item(selected_item, 'values')[0]

        if messagebox.askyesno("Xác nhận xóa", f"Bạn có chắc chắn muốn xóa xe ID {selected_car_id} không?"):
            selected_car_index = -1
            for i, car in enumerate(car_data):
                if str(car['id']) == str(selected_car_id):
                    selected_car_index = i
                    break

            if selected_car_index != -1:
                removed_car = car_data.pop(selected_car_index)
                if removed_car['thoi_gian_ra'] == '' and removed_car['loai_xe'] in occupied_slots and occupied_slots[removed_car['loai_xe']] > 0:
                    occupied_slots[removed_car['loai_xe']] -= 1
                self.save_car_data()
                self.refresh_treeview()
                self.update_stats()
                self.clear_entries()
                messagebox.showinfo("Thành công", f"Xe ID {selected_car_id} đã được xóa.")
            else:
                messagebox.showerror("Lỗi", "Không tìm thấy xe để xóa.")

    def delete_all_cars(self):
        if messagebox.askyesno("Xác nhận xóa", "Bạn có chắc chắn muốn xóa TẤT CẢ dữ liệu xe không? Thao tác này không thể hoàn tác."):
            global car_data, next_car_id, occupied_slots
            car_data.clear()
            next_car_id = 1
            occupied_slots = {key: 0 for key in occupied_slots}
            self.save_car_data()
            self.refresh_treeview()
            self.update_stats()
            self.clear_entries()
            messagebox.showinfo("Thành công", "Đã xóa toàn bộ dữ liệu xe.")

    def show_history_window(self):
        history_window = tk.Toplevel(self.master)
        history_window.title("Lịch sử giao dịch")
        history_window.geometry("800x600")

        history_tree = ttk.Treeview(history_window, columns=("ID", "Biển số", "Loại xe", "Thời gian vào", "Thời gian ra", "Thành tiền (VNĐ)"), show="headings")
        history_tree.pack(fill="both", expand=True)

        history_tree.heading("ID", text="ID")
        history_tree.heading("Biển số", text="Biển số")
        history_tree.heading("Loại xe", text="Loại xe")
        history_tree.heading("Thời gian vào", text="Thời gian vào")
        history_tree.heading("Thời gian ra", text="Thời gian ra")
        history_tree.heading("Thành tiền (VNĐ)", text="Thành tiền (VNĐ)")

        # Thêm dữ liệu vào treeview
        sorted_history = sorted([car for car in car_data if car['thoi_gian_ra'] != ''], key=lambda x: datetime.datetime.strptime(x['thoi_gian_ra'], "%d/%m/%Y %H:%M"), reverse=True)
        for car in sorted_history:
            thanh_tien_formatted = f"{int(car['thanh_tien']):,.0f}" if car['thanh_tien'] else ''
            history_tree.insert("", "end", values=(car['id'], car['bien_so'], car['loai_xe'], car['thoi_gian_vao'], car['thoi_gian_ra'], thanh_tien_formatted))


    def manage_parking_slots(self):
        manage_slots_window = tk.Toplevel(self.master)
        manage_slots_window.title("Quản lý số lượng chỗ đỗ")
        manage_slots_window.geometry("350x300")
        manage_slots_window.configure(bg="#F0F0F0")

        tk.Label(manage_slots_window, text="QUẢN LÝ CHỖ ĐỖ", font=("Arial", 14, "bold"), bg="#E0F2F7", fg="#1976D2").pack(pady=10, fill="x")

        form_frame = tk.Frame(manage_slots_window, bg="#FFFFFF", bd=2, relief="groove")
        form_frame.pack(pady=10, padx=10, fill="both", expand=True)
        form_frame.grid_columnconfigure(1, weight=1)

        entries = {}
        for i, (loai_xe, so_cho) in enumerate(parking_slots.items()):
            tk.Label(form_frame, text=f"{loai_xe}:", font=("Arial", 10), bg="#FFFFFF").grid(row=i, column=0, padx=10, pady=5, sticky="w")
            entry = tk.Entry(form_frame, width=10, font=("Arial", 10))
            entry.insert(0, str(so_cho))
            entry.grid(row=i, column=1, padx=10, pady=5, sticky="ew")
            entries[loai_xe] = entry

        def save_slots():
            for loai_xe, entry in entries.items():
                try:
                    new_slots = int(entry.get())
                    if new_slots < occupied_slots[loai_xe]:
                        messagebox.showwarning("Lỗi", f"Số chỗ mới của {loai_xe} không thể nhỏ hơn số xe đang đỗ ({occupied_slots[loai_xe]}).")
                        return
                    parking_slots[loai_xe] = new_slots
                except ValueError:
                    messagebox.showerror("Lỗi", "Số chỗ phải là một số nguyên.")
                    return
            self.save_parking_config()
            self.update_stats()
            manage_slots_window.destroy()
            messagebox.showinfo("Thành công", "Đã cập nhật số chỗ đỗ xe.")
            self.refresh_treeview()

    def view_parking_slot_status(self):
        status_window = tk.Toplevel(self.master)
        status_window.title("Thống kê số lượng xe đang đỗ")
        status_window.geometry("450x300")
        status_window.configure(bg="#F0F0F0")

        tk.Label(status_window, text="THỐNG KÊ SỐ LƯỢNG XE ĐANG ĐỖ", font=("Arial", 14, "bold"), bg="#E0F2F7", fg="#1976D2").pack(pady=10, fill="x")

        status_frame = tk.Frame(status_window, bg="#FFFFFF", bd=2, relief="groove")
        status_frame.pack(pady=10, padx=10, fill="both", expand=True)

        tk.Label(status_frame, text="Tổng số chỗ đỗ: ", font=("Arial", 12, "bold"), bg="#FFFFFF").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        tk.Label(status_frame, text=f"{sum(parking_slots.values())}", font=("Arial", 12, "bold"), bg="#FFFFFF").grid(row=0, column=1, padx=10, pady=5, sticky="ew")

        tk.Label(status_frame, text="Tổng số xe đang đỗ: ", font=("Arial", 12, "bold"), bg="#FFFFFF").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        tk.Label(status_frame, text=f"{sum(occupied_slots.values())}", font=("Arial", 12, "bold"), bg="#FFFFFF").grid(row=1, column=1, padx=10, pady=5, sticky="ew")

        tk.Label(status_frame, text="Số chỗ trống: ", font=("Arial", 12, "bold"), bg="#FFFFFF").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        tk.Label(status_frame, text=f"{sum(parking_slots.values()) - sum(occupied_slots.values())}", font=("Arial", 12, "bold"), bg="#FFFFFF").grid(row=2, column=1, padx=10, pady=5, sticky="ew")

        tk.Label(status_frame, text="Chi tiết theo loại xe:", font=("Arial", 12, "italic"), bg="#FFFFFF").grid(row=3, column=0, columnspan=2, padx=10, pady=(15, 5), sticky="w")

        for i, (loai_xe, total_slots) in enumerate(parking_slots.items()):
            occupied = occupied_slots.get(loai_xe, 0)
            available = total_slots - occupied
            tk.Label(status_frame, text=f" - {loai_xe}:", font=("Arial", 10), bg="#FFFFFF").grid(row=i + 4, column=0, padx=20, pady=2, sticky="w")
            tk.Label(status_frame, text=f"Đã đỗ: {occupied}/{total_slots} | Trống: {available}", font=("Arial", 10), bg="#FFFFFF").grid(row=i + 4, column=1, padx=10, pady=2, sticky="ew")


    def search_car_window(self):
        search_window = tk.Toplevel(self.master)
        search_window.title("Tìm kiếm xe")
        search_window.geometry("600x400")
        search_window.configure(bg="#F0F0F0")

        tk.Label(search_window, text="TÌM KIẾM XE THEO BIỂN SỐ", font=("Arial", 14, "bold"), bg="#E0F2F7", fg="#1976D2").pack(pady=10, fill="x")

        search_frame = tk.Frame(search_window, bg="#F0F0F0")
        search_frame.pack(pady=10)

        tk.Label(search_frame, text="Nhập biển số:", font=("Arial", 10), bg="#F0F0F0").pack(side=tk.LEFT, padx=5)
        bien_so_search_entry = tk.Entry(search_frame, width=25, font=("Arial", 10), bd=1, relief="solid")
        bien_so_search_entry.pack(side=tk.LEFT, padx=5)

        search_tree = ttk.Treeview(search_window, columns=("ID", "Biển số", "Loại xe", "Thời gian vào", "Thời gian ra", "Thành tiền (VNĐ)", "Trạng thái"), show="headings")
        search_tree.pack(fill="both", expand=True, padx=10, pady=10)

        search_tree.heading("ID", text="ID")
        search_tree.heading("Biển số", text="Biển số")
        search_tree.heading("Loại xe", text="Loại xe")
        search_tree.heading("Thời gian vào", text="Thời gian vào")
        search_tree.heading("Thời gian ra", text="Thời gian ra")
        search_tree.heading("Thành tiền (VNĐ)", text="Thành tiền (VNĐ)")
        search_tree.heading("Trạng thái", text="Trạng thái")

        search_tree.column("ID", width=50, anchor="center")
        search_tree.column("Biển số", width=100, anchor="center")
        search_tree.column("Loại xe", width=80, anchor="center")
        search_tree.column("Thời gian vào", width=120, anchor="center")
        search_tree.column("Thời gian ra", width=120, anchor="center")
        search_tree.column("Thành tiền (VNĐ)", width=100, anchor="center")
        search_tree.column("Trạng thái", width=80, anchor="center")

        def perform_search(event=None):
            search_term = bien_so_search_entry.get().strip().upper()
            search_tree.delete(*search_tree.get_children())
            if not search_term:
                return

            found_cars = [car for car in car_data if search_term in car['bien_so']]

            if not found_cars:
                messagebox.showinfo("Không tìm thấy", "Không tìm thấy xe nào có biển số khớp với tìm kiếm.")
                return

            for car in found_cars:
                thanh_tien_formatted = f"{int(car['thanh_tien']):,.0f}" if car.get('thanh_tien') else ''
                trang_thai = "Đang đỗ" if car['thoi_gian_ra'] == '' else "Đã rời bãi"
                search_tree.insert("", "end", values=(car['id'], car['bien_so'], car['loai_xe'], car['thoi_gian_vao'], car['thoi_gian_ra'], thanh_tien_formatted, trang_thai))

        search_button = tk.Button(search_frame, text="Tìm kiếm", command=perform_search, font=("Arial", 10, "bold"), bg="#607D8B", fg="white")
        search_button.pack(side=tk.LEFT, padx=5)
        bien_so_search_entry.bind("<Return>", perform_search)

    def search_car(self):
        search_term = self.search_entry.get().strip().upper()
        if not search_term:
            self.refresh_treeview()
            return

        self.car_tree.delete(*self.car_tree.get_children())
        found_cars = [car for car in car_data if search_term in car['bien_so']]

        for car in found_cars:
            self.insert_car_into_treeview(car)

    def open_rate_config(self):
        rate_config_window = tk.Toplevel(self.master)
        rate_config_window.title("Cấu hình biểu phí")
        rate_config_window.geometry("350x300")
        rate_config_window.configure(bg="#F0F0F0")

        tk.Label(rate_config_window, text="CẤU HÌNH BIỂU PHÍ", font=("Arial", 14, "bold"), bg="#E0F2F7", fg="#1976D2").pack(pady=10, fill="x")

        form_frame = tk.Frame(rate_config_window, bg="#FFFFFF", bd=2, relief="groove")
        form_frame.pack(pady=10, padx=10, fill="both", expand=True)
        form_frame.grid_columnconfigure(1, weight=1)

        entries = {}
        for i, (loai_xe, rate) in enumerate(parking_rates.items()):
            tk.Label(form_frame, text=f"{loai_xe}:", font=("Arial", 10), bg="#FFFFFF").grid(row=i, column=0, padx=10, pady=5, sticky="w")
            entry = tk.Entry(form_frame, width=15, font=("Arial", 10))
            entry.insert(0, str(rate))
            entry.grid(row=i, column=1, padx=10, pady=5, sticky="ew")
            entries[loai_xe] = entry

        def save_rates():
            for loai_xe, entry in entries.items():
                try:
                    new_rate = int(entry.get())
                    parking_rates[loai_xe] = new_rate
                except ValueError:
                    messagebox.showerror("Lỗi", "Mức phí phải là một số nguyên.")
                    return
            self.save_parking_config()
            rate_config_window.destroy()
            messagebox.showinfo("Thành công", "Đã cập nhật biểu phí đỗ xe.")

        tk.Button(rate_config_window, text="Lưu", command=save_rates, width=12, font=("Arial", 10, "bold"), bg="#00C853", fg="white", relief="raised", bd=2).pack(pady=10)

    def send_payment_reminder(self):
        # Đây là một chức năng giả định, vì không có hệ thống gửi thông báo thực tế
        parking_cars = [car for car in car_data if car.get('thoi_gian_ra') == '']
        if not parking_cars:
            messagebox.showinfo("Thông báo", "Không có xe nào đang đỗ.")
            return

        message = "Danh sách các xe đang đỗ cần thanh toán:\n"
        for car in parking_cars:
            message += f"- Biển số: {car['bien_so']}, Loại xe: {car['loai_xe']}, Thời gian vào: {car['thoi_gian_vao']}\n"

        messagebox.showinfo("Gửi nhắc nhở thanh toán", message)

    def generate_revenue_report_text(self):
        report_window = tk.Toplevel(self.master)
        report_window.title("Báo cáo doanh thu")
        report_window.geometry("800x700")

        tk.Label(report_window, text="BÁO CÁO DOANH THU & BIỂU ĐỒ", font=("Arial", 14, "bold"), bg="#E0F2F7", fg="#1976D2").pack(pady=10, fill="x")

        # Khung chứa bộ lọc ngày tháng và nút
        filter_frame = tk.Frame(report_window, bg="#F0F0F0")
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Từ ngày:", font=("Arial", 10), bg="#F0F0F0").pack(side=tk.LEFT, padx=5)
        from_date_entry = tk.Entry(filter_frame, width=15, font=("Arial", 10))
        from_date_entry.pack(side=tk.LEFT, padx=5)

        tk.Label(filter_frame, text="Đến ngày:", font=("Arial", 10), bg="#F0F0F0").pack(side=tk.LEFT, padx=5)
        to_date_entry = tk.Entry(filter_frame, width=15, font=("Arial", 10))
        to_date_entry.pack(side=tk.LEFT, padx=5)

        # Canvas for Line Chart
        chart_canvas = tk.Canvas(report_window, width=760, height=250, bg="white", bd=2, relief="sunken")
        chart_canvas.pack(pady=10, padx=10)

        report_text = tk.Text(report_window, wrap="word", font=("Arial", 10), state="disabled", bd=2, relief="sunken")
        report_text.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        def generate_report():
            try:
                start_date_str = from_date_entry.get()
                end_date_str = to_date_entry.get()

                if not start_date_str or not end_date_str:
                    messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập đầy đủ ngày bắt đầu và ngày kết thúc.")
                    return

                start_date = datetime.datetime.strptime(start_date_str, "%d/%m/%Y").date()
                end_date = datetime.datetime.strptime(end_date_str, "%d/%m/%Y").date()

                if start_date > end_date:
                    messagebox.showerror("Lỗi", "Ngày bắt đầu không thể lớn hơn ngày kết thúc.")
                    return

                report_text.config(state="normal")
                report_text.delete("1.0", tk.END)
                report_text.insert(tk.END, f"--- BÁO CÁO DOANH THU TỪ NGÀY {start_date_str} ĐẾN NGÀY {end_date_str} ---\n\n")

                total_revenue_range = 0
                total_cars_range = 0

                date_range = [start_date + datetime.timedelta(days=i) for i in range((end_date - start_date).days + 1)]
                daily_revenues = []

                for date in date_range:
                    date_str = date.strftime("%d/%m/%Y")
                    daily_cars = [car for car in car_data if car['thoi_gian_ra'] and car['thoi_gian_ra'].startswith(date_str)]
                    
                    daily_revenue = 0
                    if daily_cars:
                        daily_revenue = sum(int(car['thanh_tien']) for car in daily_cars)
                        total_revenue_range += daily_revenue
                        total_cars_range += len(daily_cars)

                        report_text.insert(tk.END, f"Ngày {date_str}:\n")
                        report_text.insert(tk.END, f"  - Số lượng xe đã rời bãi: {len(daily_cars)}\n")
                        report_text.insert(tk.END, f"  - Tổng doanh thu: {daily_revenue:,.0f} VNĐ\n\n")
                    
                    daily_revenues.append(daily_revenue)

                report_text.insert(tk.END, f"--- TỔNG KẾT ---\n")
                report_text.insert(tk.END, f"  - Tổng số xe đã rời bãi trong kỳ: {total_cars_range} xe\n")
                report_text.insert(tk.END, f"  - Tổng doanh thu trong kỳ: {total_revenue_range:,.0f} VNĐ\n")

                report_text.config(state="disabled")

                # Vẽ biểu đồ đường
                chart_canvas.delete("all")
                width = 760
                height = 250
                pad_x = 50
                pad_y = 30
                
                max_rev = max(daily_revenues) if daily_revenues else 0
                max_rev_scale = max_rev if max_rev > 0 else 1

                # Trục X và Y
                chart_canvas.create_line(pad_x, height - pad_y, width - 20, height - pad_y, width=2)
                chart_canvas.create_line(pad_x, 20, pad_x, height - pad_y, width=2)
                
                # Cột mốc Y (Doanh thu)
                chart_canvas.create_text(pad_x - 5, 20, text=f"{max_rev:,.0f}", anchor="e", font=("Arial", 8))
                chart_canvas.create_text(pad_x - 5, height - pad_y, text="0", anchor="e", font=("Arial", 8))

                num_points = len(daily_revenues)
                if num_points > 1:
                    x_step = (width - pad_x - 40) / (num_points - 1)
                else:
                    x_step = 0

                points = []
                for i, rev in enumerate(daily_revenues):
                    x = pad_x + i * x_step
                    y = (height - pad_y) - (rev / max_rev_scale) * (height - pad_y - 30)
                    points.append((x, y))
                    
                    # Điểm
                    chart_canvas.create_oval(x-4, y-4, x+4, y+4, fill="#1F6FEB", outline="white")
                    
                    # Hiển thị số nếu ít điểm hoặc nếu khác 0
                    if num_points <= 7 or rev > 0:
                        chart_canvas.create_text(x, y - 10, text=f"{rev/1000:,.0f}k", font=("Arial", 8), fill="#555")
                    
                    # Nhãn ngày (trục X)
                    date_label = date_range[i].strftime("%d/%m")
                    chart_canvas.create_text(x, height - pad_y + 15, text=date_label, font=("Arial", 8))

                # Đường nối
                if len(points) > 1:
                    for i in range(len(points)-1):
                        chart_canvas.create_line(points[i][0], points[i][1], points[i+1][0], points[i+1][1], fill="#3FB950", width=2, smooth=True)

            except ValueError:
                messagebox.showerror("Lỗi định dạng", "Ngày tháng không hợp lệ. Vui lòng nhập theo định dạng DD/MM/YYYY.")

        generate_button = tk.Button(filter_frame, text="Tạo báo cáo", command=generate_report, font=("Arial", 10, "bold"), bg="#2196F3", fg="white")
        generate_button.pack(side=tk.LEFT, padx=10)

        from_date_entry.insert(0, (datetime.datetime.now() - datetime.timedelta(days=6)).strftime("%d/%m/%Y"))
        to_date_entry.insert(0, datetime.datetime.now().strftime("%d/%m/%Y"))
        generate_report()

    def export_to_csv(self):
        try:
            with open('car_data_export.csv', 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=['id', 'bien_so', 'loai_xe', 'thoi_gian_vao', 'thoi_gian_ra', 'tg_do', 'thanh_tien'])
                writer.writeheader()
                for car in car_data:
                    writer.writerow(car)
            messagebox.showinfo("Thành công", "Xuất dữ liệu ra 'car_data_export.csv' thành công.")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xuất dữ liệu: {e}")

    def manage_users(self):
        manage_users_window = tk.Toplevel(self.master)
        manage_users_window.title("Quản lý người dùng")
        manage_users_window.geometry("600x400")
        manage_users_window.configure(bg="#F0F0F0")

        tk.Label(manage_users_window, text="QUẢN LÝ NGƯỜI DÙNG", font=("Arial", 14, "bold"), bg="#E0F2F7", fg="#1976D2").pack(pady=10, fill="x")

        users_frame = tk.Frame(manage_users_window, bg="#FFFFFF")
        users_frame.pack(fill="both", expand=True, padx=10, pady=10)

        users_tree = ttk.Treeview(users_frame, columns=("username", "password"), show="headings")
        users_tree.pack(fill="both", expand=True)
        users_tree.heading("username", text="Tên đăng nhập")
        users_tree.heading("password", text="Mật khẩu")
        users_tree.column("username", width=200, anchor="center")
        users_tree.column("password", width=300, anchor="w")

        password_vars = {}

        def refresh_users_tree():
            users_tree.delete(*users_tree.get_children())
            for user, password in users.items():
                password_vars[user] = tk.StringVar(value=password)

                # Tạo frame để chứa mật khẩu và nút ẩn/hiện
                item_id = users_tree.insert("", "end", values=(user, password), tags=(user,))

                pass_frame = tk.Frame(users_tree)

                password_entry = ttk.Entry(pass_frame, width=30, show='*')
                password_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
                password_entry.insert(0, password)

                def toggle_password_visibility(entry, btn):
                    if entry.cget('show') == '':
                        entry.config(show='*')
                        btn.config(text="👁️")
                    else:
                        entry.config(show='')
                        btn.config(text="🔒")

                show_hide_btn = ttk.Button(pass_frame, text="👁️", command=lambda e=password_entry: toggle_password_visibility(password_entry, show_hide_btn), width=3)
                show_hide_btn.pack(side=tk.RIGHT)

                users_tree.set(item_id, "password", "")

                def on_item_configure(event):
                    users_tree.item(item_id, values=(user, password))

                users_tree.tag_bind(user, '<Button-1>', on_item_configure)

        def delete_user():
            selected_user = users_tree.focus()
            if not selected_user:
                messagebox.showwarning("Chưa chọn", "Vui lòng chọn người dùng cần xóa.")
                return

            username = users_tree.item(selected_user, 'values')[0]
            if username == 'admin':
                messagebox.showwarning("Lỗi", "Không thể xóa tài khoản 'admin'.")
                return

            if messagebox.askyesno("Xác nhận xóa", f"Bạn có chắc chắn muốn xóa người dùng '{username}' không?"):
                del users[username]
                LoginRegisterApp.save_users(self)
                refresh_users_tree()
                messagebox.showinfo("Thành công", f"Người dùng '{username}' đã được xóa.")

        self.user_manager_window = manage_users_window
        manage_users_window.refresh_users_tree = refresh_users_tree
        refresh_users_tree()

        delete_button = tk.Button(manage_users_window, text="Xóa người dùng đã chọn", command=delete_user, font=("Arial", 10, "bold"), bg="#F44336", fg="white", relief="raised", bd=2)
        delete_button.pack(pady=10)


    def reset_daily_data(self):
        today = datetime.datetime.now().strftime("%d/%m/%Y")

        # Lọc ra các xe đã rời bãi trong ngày hôm nay
        daily_exited_cars = [car for car in car_data if car.get('thoi_gian_ra') != '' and car['thoi_gian_ra'].split(' ')[0] == today]

        if not daily_exited_cars:
            messagebox.showinfo("Không có dữ liệu", "Không có dữ liệu xe đã rời bãi trong hôm nay để xóa.")
            return

        if messagebox.askyesno("Xác nhận xóa dữ liệu ngày", f"Bạn có chắc chắn muốn xóa dữ liệu của {len(daily_exited_cars)} xe đã rời bãi trong ngày hôm nay không?"):
            for car in daily_exited_cars:
                car_data.remove(car)

            self.save_car_data()
            self.refresh_treeview()
            self.update_stats()
            messagebox.showinfo("Thành công", f"Đã xóa dữ liệu của {len(daily_exited_cars)} xe đã rời bãi trong ngày hôm nay.")

    def logout(self):
        global current_user
        if messagebox.askyesno("Đăng xuất", "Bạn có chắc chắn muốn đăng xuất không?"):
            self.master.destroy()
            current_user = None
            root = tk.Tk()
            app = LoginRegisterApp(root)
            root.mainloop()

    def update_stats(self):
        total_cars_in_parking = 0
        total_today_cars = 0
        total_revenue_today = 0
        today_str = datetime.datetime.now().strftime("%d/%m/%Y")

        for car in car_data:
            # Xe đang đỗ
            if car['thoi_gian_ra'] == '':
                total_cars_in_parking += 1

            # Xe đã rời bãi và thuộc ngày hôm nay
            if car['thoi_gian_ra'] != '' and car['thoi_gian_ra'].startswith(today_str):
                total_today_cars += 1
                total_revenue_today += int(car['thanh_tien'])

        total_available_slots = sum(parking_slots.values()) - sum(occupied_slots.values())

        self.total_cars_label.config(text=f"{total_cars_in_parking} xe")
        self.total_today_cars_label.config(text=f"{total_today_cars} xe")
        self.total_revenue_label.config(text=f"{total_revenue_today:,.0f} VNĐ")
        self.available_slots_label.config(text=f"{total_available_slots} chỗ")
        
        self.draw_parking_map()

    def apply_treeview_filter(self, event=None):
        selected_status = self.status_filter_combobox.get()
        self.car_tree.delete(*self.car_tree.get_children())

        filtered_cars = []
        for car in car_data:
            if selected_status == "Tất cả":
                filtered_cars.append(car)
            elif selected_status == "Đang đỗ" and car['thoi_gian_ra'] == '':
                filtered_cars.append(car)
            elif selected_status == "Đã rời bãi" and car['thoi_gian_ra'] != '':
                filtered_cars.append(car)

        for car in filtered_cars:
            self.insert_car_into_treeview(car)

    def refresh_treeview(self):
        self.car_tree.delete(*self.car_tree.get_children())
        for car in car_data:
            self.insert_car_into_treeview(car)

    def insert_car_into_treeview(self, car):
        thanh_tien_formatted = f"{int(car['thanh_tien']):,.0f}" if car.get('thanh_tien') else ''
        trang_thai = "Đang đỗ" if car['thoi_gian_ra'] == '' else "Đã rời bãi"
        values = (car['id'], car['bien_so'], car['loai_xe'], car['thoi_gian_vao'], car['thoi_gian_ra'], car['tg_do'], thanh_tien_formatted, trang_thai)
        self.car_tree.insert("", "end", values=values)

    def load_selected_car_to_entries(self, event):
        selected_item = self.car_tree.focus()
        if not selected_item:
            self.clear_entries()
            return

        values = self.car_tree.item(selected_item, 'values')
        if not values:
            return

        self.bien_so_entry.delete(0, tk.END)
        self.bien_so_entry.insert(0, values[1])

        self.loai_xe_combobox.set(values[2])

        self.time_in_entry.delete(0, tk.END)
        self.time_in_entry.insert(0, values[3])

        self.time_out_entry.delete(0, tk.END)
        self.time_out_entry.insert(0, values[4])
        if not values[4]:
            self.time_out_entry.insert(0, 'chưa ra')

    def clear_entries(self):
        self.bien_so_entry.delete(0, tk.END)
        self.loai_xe_combobox.set("Ô tô 4 chỗ")
        self.time_in_entry.delete(0, tk.END)
        self.time_in_entry.insert(0, datetime.datetime.now().strftime("%d/%m/%Y %H:%M"))
        self.time_out_entry.delete(0, tk.END)
        self.search_entry.delete(0, tk.END)
        self.car_tree.selection_remove(self.car_tree.selection())

    def save_parking_config(self):
        # Lưu cả parking_rates và parking_slots vào cùng một file cấu hình
        try:
            with open('parking_config.csv', 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['type', 'value'])
                for loai_xe, rate in parking_rates.items():
                    writer.writerow([f'rate_{loai_xe}', rate])
                for loai_xe, slots in parking_slots.items():
                    writer.writerow([f'slots_{loai_xe}', slots])
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể lưu cấu hình bãi đỗ xe: {e}")

    def load_parking_config(self):
        global parking_rates, parking_slots
        try:
            if os.path.exists('parking_config.csv'):
                with open('parking_config.csv', 'r', encoding='utf-8') as csvfile:
                    reader = csv.reader(csvfile)
                    next(reader) # Bỏ qua header
                    for row in reader:
                        if len(row) == 2:
                            key, value = row
                            if key.startswith('rate_'):
                                loai_xe = key.replace('rate_', '')
                                parking_rates[loai_xe] = int(value)
                            elif key.startswith('slots_'):
                                loai_xe = key.replace('slots_', '')
                                parking_slots[loai_xe] = int(value)
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể tải cấu hình bãi đỗ xe: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginRegisterApp(root)
    root.mainloop()


# In[ ]:





# In[ ]:




