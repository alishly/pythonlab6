# from tkinter import *
#
# def dobavit():
#     for i in reversed(lis1.curselection()):
#         lis2.insert(END, lis1.get(i))
#         lis1.selection_clear(i)
#
# def udalit():
#     for i in reversed(lis2.curselection()):
#         lis2.delete(i)
#
# root = Tk()
# root.geometry("500x350")
#
# r = ["Хлеб", "Молоко", "Сыр", "Колбаса", "Сок",
#      "Масло", "Яблоки", "Конфеты", "Печенье"]
#
# lis1 = Listbox(root, selectmode=MULTIPLE, height=10)
# lis1.grid(row=0, column=0, padx=10, pady=10)
#
# lis2 = Listbox(root, selectmode=MULTIPLE, height=10)
# lis2.grid(row=0, column=2, padx=10, pady=10)
#
# for i in r:
#     lis1.insert(END, i)
#
# but1 = Button(root, text="Добавить в корзину",
#               command=dobavit)
# but1.grid(row=1, column=0, pady=10)
#
# but2 = Button(root, text="Удалить из корзины",
#               command=udalit)
# but2.grid(row=1, column=2, pady=10)
#
# root.mainloop()

from tkinter import *

def itog():
    s = 0

    if like1.get():
        a = int(txt1.get())
        s = s + a
        if a > 40:
            txt1["fg"] = "green"
        else:
            txt1["fg"] = "red"

    if like2.get():
        b = int(txt2.get())
        s = s + b
        if b > 40:
            txt2["fg"] = "green"
        else:
            txt2["fg"] = "red"

    if like3.get():
        c = int(txt3.get())
        s = s + c
        if c > 40:
            txt3["fg"] = "green"
        else:
            txt3["fg"] = "red"

    if like4.get():
        d = int(txt4.get())
        s = s + d
        if d > 40:
            txt4["fg"] = "green"
        else:
            txt4["fg"] = "red"

    if like5.get():
        e = int(txt5.get())
        s = s + e
        if e > 40:
            txt5["fg"] = "green"
        else:
            txt5["fg"] = "red"

    lbl["text"] = "Итоговая сумма: " + str(s)


root = Tk()
root.geometry("400x450")

like1 = BooleanVar()
like2 = BooleanVar()
like3 = BooleanVar()
like4 = BooleanVar()
like5 = BooleanVar()

film1 = Checkbutton(root, text="Математика", variable=like1)
film1.grid(row=0, column=0)

txt1 = Entry(root)
txt1.grid(row=0, column=1)

film2 = Checkbutton(root, text="Русский язык", variable=like2)
film2.grid(row=1, column=0)

txt2 = Entry(root)
txt2.grid(row=1, column=1)

film3 = Checkbutton(root, text="Информатика", variable=like3)
film3.grid(row=2, column=0)

txt3 = Entry(root)
txt3.grid(row=2, column=1)

film4 = Checkbutton(root, text="Физика", variable=like4)
film4.grid(row=3, column=0)

txt4 = Entry(root)
txt4.grid(row=3, column=1)

film5 = Checkbutton(root, text="Обществознание", variable=like5)
film5.grid(row=4, column=0)

txt5 = Entry(root)
txt5.grid(row=4, column=1)

but = Button(root, text="Итоговая сумма", command=itog)
but.grid(row=5, column=0, columnspan=2)

lbl = Label(root)
lbl.grid(row=6, column=0, columnspan=2)

root.mainloop()

