import tkinter as tk
from tkinter import ttk

class RefillBoard:
    STATES=["Needs refill","Filling","Stored","In use"]
    COLORS={"Needs refill":"#f3d9d4","Filling":"#f6e7b5","Stored":"#d8ead8","In use":"#d8e8f2"}
    def __init__(self,root):
        self.root=root;root.title("Refill Rotation Token Board");root.geometry("760x520")
        self.tokens=[{"name":f"Container {i+1}","state":self.STATES[i%4]} for i in range(6)]
        self.build();self.refresh()
    def build(self):
        f=ttk.Frame(self.root,padding=22);f.pack(fill="both",expand=True)
        ttk.Label(f,text="Refill Rotation Token Board",font=("Segoe UI",17,"bold")).pack(anchor="w")
        ttk.Label(f,text="Move each water-container token through the refill and storage cycle.").pack(anchor="w",pady=7)
        self.board=ttk.Frame(f);self.board.pack(fill="both",expand=True,pady=10)
        lanes=ttk.Frame(f);lanes.pack(fill="x",pady=5)
        self.counter=tk.StringVar();ttk.Label(lanes,textvariable=self.counter,font=("Segoe UI",11,"bold")).pack(side="left")
        ttk.Button(lanes,text="Rotate selected",command=self.rotate).pack(side="right",padx=5)
        ttk.Button(lanes,text="Reset",command=self.reset).pack(side="right")
        self.status=tk.StringVar(value="Select a container token and rotate its status.")
        ttk.Label(f,textvariable=self.status).pack(anchor="w",pady=8)
    def refresh(self):
        for w in self.board.winfo_children():w.destroy()
        self.buttons=[]
        for i,t in enumerate(self.tokens):
            card=tk.Frame(self.board,bg=self.COLORS[t["state"]],bd=2 if i==getattr(self,"selected",None) else 1,relief="solid",padx=12,pady=12)
            card.grid(row=i//3,column=i%3,padx=8,pady=8,sticky="nsew")
            b=tk.Button(card,text=f"♧\\n{t['name']}\\n{t['state']}",bg=self.COLORS[t["state"]],relief="flat",font=("Segoe UI",11,"bold"),command=lambda n=i:self.select(n))
            b.pack();self.buttons.append(b)
        for col in range(3):self.board.columnconfigure(col,weight=1)
        full=sum(t["state"]=="Stored" for t in self.tokens)
        self.counter.set(f"Containers in stored/full state: {full} / {len(self.tokens)}")
    def select(self,i):self.selected=i;self.status.set(f"Selected {self.tokens[i]['name']}.");self.refresh()
    def rotate(self):
        if getattr(self,"selected",None) is None:self.status.set("Select a container token first.");return
        t=self.tokens[self.selected];idx=self.STATES.index(t["state"]);t["state"]=self.STATES[(idx+1)%len(self.STATES)]
        self.status.set(f"{t['name']} moved to {t['state']}.");self.refresh()
    def reset(self):
        self.tokens=[{"name":f"Container {i+1}","state":self.STATES[i%4]} for i in range(6)]
        self.selected=None;self.status.set("Board reset.");self.refresh()
if __name__=="__main__":
    root=tk.Tk();RefillBoard(root);root.mainloop()
