#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ⏰ 时间戳转换工具 - Unix/日期互转

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timezone

class App:
    def __init__(self, root):
        root.title("TimeStamp - 时间戳转换")
        root.geometry("500x300")
        root.configure(bg="#0d1117")
        style = ttk.Style(); style.theme_use("clam")
        for w in ["TLabel","TButton","TFrame"]:
            style.configure(w, background="#0d1117", foreground="#c9d1d9")
        style.configure("TButton", background="#21262d")
        style.map("TButton", background=[("active","#30363d")])

        ttk.Label(root, text="⏰ TimeStamp", font=("",16,"bold")).pack(pady=10)
        f = ttk.Frame(root); f.pack(pady=10)
        ttk.Button(f, text="当前时间戳", command=self.now).pack(side="left",padx=5)
        ttk.Button(f, text="时间戳→日期", command=self.ts2dt).pack(side="left",padx=5)
        ttk.Button(f, text="日期→时间戳", command=self.dt2ts).pack(side="left",padx=5)
        self.input = tk.Text(root, height=3, bg="#161b22", fg="#c9d1d9", insertbackground="#58a6ff")
        self.input.pack(fill="x",padx=20,pady=5)
        self.input.insert(1.0, str(int(datetime.now().timestamp())))
        self.output = tk.Text(root, height=3, bg="#161b22", fg="#c9d1d9")
        self.output.pack(fill="x",padx=20,pady=5)
        self.status = ttk.Label(root, text="就绪"); self.status.pack()

    def now(self):
        ts = int(datetime.now().timestamp())
        self.input.delete(1.0,tk.END); self.input.insert(1.0,str(ts))
        self.ts2dt()
    def ts2dt(self):
        try:
            ts = float(self.input.get(1.0,tk.END).strip())
            dt = datetime.fromtimestamp(ts)
            self.output.delete(1.0,tk.END)
            self.output.insert(1.0, f"Unix: {int(ts)}\n本地: {dt.strftime('%Y-%m-%d %H:%M:%S')}\nUTC: {datetime.utcfromtimestamp(ts).strftime('%Y-%m-%d %H:%M:%S')}")
            self.status.config(text="转换完成")
        except Exception as e:
            messagebox.showerror("错误",str(e))
    def dt2ts(self):
        try:
            s = self.input.get(1.0,tk.END).strip()
            for fmt in ["%Y-%m-%d %H:%M:%S","%Y-%m-%d","%Y/%m/%d %H:%M:%S","%Y/%m/%d"]:
                try:
                    dt = datetime.strptime(s,fmt)
                    self.output.delete(1.0,tk.END)
                    self.output.insert(1.0, f"时间戳: {int(dt.timestamp())}\n格式: {fmt}\n毫秒: {int(dt.timestamp()*1000)}")
                    self.status.config(text="转换完成")
                    return
                except: pass
            messagebox.showerror("错误","无法解析日期格式")
        except Exception as e:
            messagebox.showerror("错误",str(e))

if __name__ == "__main__":
    root = tk.Tk(); App(root); root.mainloop()
