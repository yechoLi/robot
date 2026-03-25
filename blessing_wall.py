import tkinter as tk
import json
from datetime import datetime
import random

class Wall:
    def __init__(self, root):
        root.title("祝福墙")
        root.geometry("600x400")
        root.config(bg="#2c3e50")
        
        self.data = self.load()
        self.i = 0
        
        # 展示区
        self.t = tk.Label(root, text="祝福墙", font=("微软雅黑", 18, "bold"),
                         bg="#34495e", fg="white", wraplength=500, height=6)
        self.t.pack(padx=20, pady=10, fill="both", expand=True)
        
        self.a = tk.Label(root, text="", font=("微软雅黑", 10), bg="#2c3e50", fg="#f1c40f")
        self.a.pack()
        
        # 输入
        f = tk.Frame(root, bg="#2c3e50")
        f.pack(pady=10)
        self.e1 = tk.Entry(f, width=35, font=("微软雅黑", 12))
        self.e2 = tk.Entry(f, width=12, font=("微软雅黑", 12))
        self.e1.pack(side="left", padx=5)
        self.e2.pack(side="left", padx=5)
        tk.Button(f, text="贴上", command=self.add, bg="#e74c3c", fg="white").pack(side="left")
        
        # 按钮
        b = tk.Frame(root, bg="#2c3e50")
        b.pack(pady=5)
        for text, cmd in [("◀", self.prev), ("▶", self.next), ("随机", self.rnd)]:
            tk.Button(b, text=text, command=cmd, bg="#3498db", fg="white", width=6).pack(side="left", padx=5)
        
        self.show()
    
    def show(self):
        if self.data:
            x = self.data[self.i]
            self.t.config(text=x["t"])
            self.a.config(text=f"—— {x['n']} {x['d']}")
    
    def add(self):
        t, n = self.e1.get(), self.e2.get()
        if t:
            self.data.append({"t": t, "n": n or "匿名", "d": datetime.now().strftime("%m-%d %H:%M")})
            self.save()
            self.i = len(self.data) - 1
            self.show()
            self.e1.delete(0, "end")
            self.e2.delete(0, "end")
    
    def prev(self):
        self.i = (self.i - 1) % len(self.data)
        self.show()
    
    def next(self):
        self.i = (self.i + 1) % len(self.data)
        self.show()
    
    def rnd(self):
        self.i = random.randint(0, len(self.data)-1)
        self.show()
    
    def save(self):
        with open("w.json", "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False)
    
    def load(self):
        try:
            with open("w.json", "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return [{"t": "欢迎来到祝福墙！", "n": "系统", "d": "03-24"}]

tk.Tk().withdraw()
Wall(tk.Tk())
tk.mainloop()
