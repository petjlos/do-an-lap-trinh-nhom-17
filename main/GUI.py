from tkinter import *

ptrinh = ""
def show(x):
    global ptrinh
    ptrinh += str(x)
    lb.config(text=ptrinh)

def bang():
    global ptrinh
    result =""
    if ptrinh != "":
        try: # nhung doan loi trong chuong trinh
            result = eval(ptrinh)
        except: #hanh dong xay ra khi loi
            result = "Loi"
    ptrinh = ""
    lb.config(text=result)

def xoa():
    global ptrinh
    ptrinh = ""
    lb.config(text=ptrinh)

root = Tk()
root.title("GUI")
root.geometry("300x350+1000+50")
root.resizable(False, False)
root.config(bg="black")

lb = Label(root, width=12, height=2,text="",font="arial 30", bg="white")
lb.place(x= 8 , y = 5)

btn_1 = Button(root, text = "1", command = lambda:show(1), width=5, font=("Arial", 14), fg = "white",bg = "#444444",activebackground="#33CC33")
btn_1.place(x = 10, y = 255)
btn_2 = Button(root, text = "2", command = lambda:show(2), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_2.place(x = 80, y = 255)
btn_3 = Button(root, text = "3", command = lambda:show(3), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_3.place(x = 150, y = 255)
btn_4 = Button(root, text = "4", command = lambda:show(4), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_4.place(x = 10, y = 205)
btn_5 = Button(root, text = "5", command = lambda:show(5), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_5.place(x = 80, y = 205)
btn_6 = Button(root, text = "6", command = lambda:show(6), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_6.place(x = 150, y = 205)
btn_7 = Button(root, text = "7", command = lambda:show(7), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_7.place(x = 10, y = 155)
btn_8 = Button(root, text = "8", command = lambda:show(8), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_8.place(x = 80, y = 155)
btn_9 = Button(root, text = "9", command = lambda:show(9), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_9.place(x = 150, y = 155)
btn_0 = Button(root, text = "0", command = lambda:show(0), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_0.place(x = 80, y = 305)
btn_cong = Button(root, text = "+", command = lambda:show("+"), width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#3366CC")
btn_cong.place(x = 220, y = 255)
btn_tru = Button(root, text = "-", command = lambda:show("-"), width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#3366CC")
btn_tru.place(x = 220, y = 205)
btn_nhan = Button(root, text = "*", command = lambda:show("*"), width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#3366CC")
btn_nhan.place(x = 220, y = 155)
btn_chia = Button(root, text = "/", command = lambda:show("/"), width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#3366CC")
btn_chia.place(x = 220, y = 105)
btn_open = Button(root, text = "(", command = lambda:show("("), width=5, font=("Arial", 14),fg = "black",bg = "#999999",activebackground="#3366CC")
btn_open.place(x = 80, y = 105)
btn_close = Button(root, text = ")", command = lambda:show(")"), width=5, font=("Arial", 14),fg = "black",bg = "#999999",activebackground="#3366CC")
btn_close.place(x = 150, y = 105)
btn_bang = Button(root, text = "=", command = bang, width=5, font=("Arial", 14),fg = "white",bg = "#FFCC00",activebackground="#3366CC")
btn_bang.place(x = 220, y = 305)
btn_xoa = Button(root, text = "AC", command =xoa, width=5, font=("Arial", 14),fg = "black",bg = "#999999",activebackground="#3366CC")
btn_xoa.place(x = 10, y = 105)
btn_mod = Button(root, text = "Mod", command =lambda:show("%"), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_mod.place(x = 10, y = 305)
btn_xoa = Button(root, text = ".", command =lambda:show("."), width=5, font=("Arial", 14),fg = "white",bg = "#444444",activebackground="#33CC33")
btn_xoa.place(x = 150, y = 305)

root.mainloop()


