import tkinter as tk

def click():
    print("hello")

root = tk.Tk()
root.title("main")
root.geometry("300x150")

knopka1= tk.Button(root, text="1",command=click)
knopka1.pack()

root.mainloop()     