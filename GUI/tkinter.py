#TKINTER----------------------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#CODE-1
import tkinter as tk
root=tk.Tk()
root.title("my first GUI")
root.geometry("400x400")
label=tk.Label(root,text="hello")
label.pack(pady=10)
root.mainloop()


#CODE-2
#Detailed Programm
import tkinter as gk
from tkinter import messagebox

#Creating main window
root=gk.Tk()
root.title("GUI Example")
root.geometry("400x400")

#Text box
gk.Label(root,text="Enter Nmae:").pack()
textbox=gk.Entry(root,width=20)
textbox.pack()

#Listbox
gk.Label(root,text="Select a fruit:").pack()
listbox=gk.Listbox(root,width=20)
for fruit in ["Apple","Banana","Mango","Orange"]:
    listbox.insert(gk.END,fruit)
listbox.pack()

#Option Button (Radio Button)
gk.Label(root,text="Select a Gender").pack()
gender=gk.StringVar()
gk.Radiobutton(root,text="Male",variable=gender,value="Male").pack()
gk.Radiobutton(root,text="Female",variable=gender,value="Female").pack()

#Menu
menubar=gk.Menu(root)
filemenu=gk.Menu(menubar,tearoff=0)
filemenu.add_command(label="New")
filemenu.add_command(label="Open")
filemenu.add_command(label="Opening")
filemenu.add_separator()
filemenu.add_command(label="Exit",command=root.quit)
menubar.add_cascade(label="File",menu=filemenu)

#Message Box Button
def show_message():
    name=textbox.get()
    fruit=listbox.get(gk.ACTIVE)
    gen=gender.get()
    messagebox.showinfo("Details",f"Name:{name}\nFruit:{fruit}\nGender:{gen}")
gk.Button(root,text="Show Message",command=show_message).pack(pady=10)
root.mainloop()