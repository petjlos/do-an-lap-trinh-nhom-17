from tkinter import *
from math import *

ptrinh = ""
def show(x):
    global ptrinh
    ptrinh += str(x)
    lb.config(text=ptrinh)

def bang():
    global ptrinh
    result = ""
    if ptrinh != "":
        try:
            result = eval(ptrinh, {'sqrt': sqrt, 'abs': abs})
        except:
            result = "Loi"
    try:
        with open("sv.txt", "a", encoding="utf-8") as f:
            f.write(f"{ptrinh} = {result}\n")
    except:
        pass
    box.insert(END, f"{ptrinh} = {result}")
    ptrinh = str(result)
    lb.config(text=result)

def xoa():
    global ptrinh
    ptrinh = ""
    lb.config(text=ptrinh)

def xoa1():
    global ptrinh
    if ptrinh != "":
        ptrinh = ptrinh[:-1]     # cắt bỏ ký tự cuối
        lb.config(text=ptrinh)

def doi_dau():
    global ptrinh
    if ptrinh == "":
        return
    elif ptrinh[0] == "-":
        ptrinh = ptrinh[1:]
    else:
        ptrinh = "-" + ptrinh
    lb.config(text=ptrinh)

def chon(y):
    global ptrinh
    selected = box.curselection()
    line = box.get(selected[0])
    parts = line.split("=")
    result = parts[1].strip()
    ptrinh = result
    lb.config(text=ptrinh)

root = Tk()
root.title("GUI")
 
root.geometry("600x400+100+50")
root.resizable(False, False)
root.config(bg="black")

box = Listbox(root, width=25, height=12, font=("Arial", 14))
box.place(x=300, y=105)
box.bind('<Double-Button-1>', chon)

lb = Label(root, width= 25, height=2,text="",font="Arial 30", bg="white")
lb.place(x= 8 , y = 5)

btn_1 = Button(root, text = "1", command = lambda:show(1), width=5, font=("Arial", 14), fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_1.place(x = 20, y = 255)
btn_2 = Button(root, text = "2", command = lambda:show(2), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_2.place(x = 90, y = 255)
btn_3 = Button(root, text = "3", command = lambda:show(3), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_3.place(x = 160, y = 255)
btn_cong = Button(root, text = "+", command = lambda:show("+"), width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#5D6278")
btn_cong.place(x = 230, y = 255)

btn_4 = Button(root, text = "4", command = lambda:show(4), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_4.place(x = 20, y = 205)
btn_5 = Button(root, text = "5", command = lambda:show(5), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_5.place(x = 90, y = 205)
btn_6 = Button(root, text = "6", command = lambda:show(6), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_6.place(x = 160, y = 205)
btn_tru = Button(root, text = "-", command = lambda:show("-"), width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#5D6278")
btn_tru.place(x = 230, y = 205)

btn_7 = Button(root, text = "7", command = lambda:show(7), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_7.place(x = 20, y = 155)
btn_8 = Button(root, text = "8", command = lambda:show(8), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_8.place(x = 90, y = 155)
btn_9 = Button(root, text = "9", command = lambda:show(9), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_9.place(x = 160, y = 155)
btn_nhan = Button(root, text = "*", command = lambda:show("*"), width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#5D6278")
btn_nhan.place(x = 230, y = 155)

btn_mod = Button(root, text = "Mod", command =lambda:show("%"), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#AB0545")
btn_mod.place(x = 20, y = 305)
btn_0 = Button(root, text = "0", command = lambda:show(0), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#5C2B44")
btn_0.place(x = 90, y = 305)
btn_xoa = Button(root, text = ".", command =lambda:show("."), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#AB0545")
btn_xoa.place(x = 160, y = 305)
btn_bang = Button(root, text = "=", command = bang, width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#5D6278")
btn_bang.place(x = 230, y = 305)

btn_xoa = Button(root, text = "AC", command =xoa, width=5, font=("Arial", 14),fg = "orange",bg = "#30244C",activebackground="#746965")
btn_xoa.place(x = 20, y = 105)
btn_xoa = Button(root, text = "⌫", command =xoa1, width=5, font=("Arial", 14),fg = "orange",bg = "#30244C",activebackground="#746965")
btn_xoa.place(x = 90, y = 105)
btn_dd = Button(root, text = "+/-", command =doi_dau, width=5, font=("Arial", 14),fg = "orange",bg = "#30244C",activebackground="#746965")
btn_dd.place(x = 160, y = 105)
btn_chia = Button(root, text = "/", command = lambda:show("/"), width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#5D6278")
btn_chia.place(x = 230, y = 105)

btn_abs = Button(root, text = "|x|", command =lambda :show("abs("), width=5, font=("Arial", 14),fg = "black",bg = "#F2BC98",activebackground="#D54581")
btn_abs.place(x = 20, y = 350)
btn_sqrt = Button(root, text = "√", command =lambda :show("sqrt("), width=5, font=("Arial", 14),fg = "black",bg = "#F2BC98",activebackground="#D54581")
btn_sqrt.place(x = 90, y = 350)
btn_open = Button(root, text = "(", command = lambda:show("("), width=5, font=("Arial", 14),fg = "black",bg = "#F2BC98",activebackground="#D54581")
btn_open.place(x = 160, y = 350)
btn_close = Button(root, text = ")", command = lambda:show(")"), width=5, font=("Arial", 14),fg = "black",bg = "#F2BC98",activebackground="#D54581")
btn_close.place(x = 230, y = 350)

root.mainloop()


