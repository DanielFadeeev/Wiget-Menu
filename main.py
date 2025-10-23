from tkinter import *
from tkinter import messagebox as mb
from tkinter import filedialog as fd

def insert_text():
    try:
        name = fd.askopenfilename()
        f = open(name)
        s = f.read()
        text.insert(1.0, s)
        f.close()
    except:
        mb.showinfo("Информация", "Файл не загружен")

def extract_text():
    try:
        name = fd.asksaveasfilename()
        f = open(name, 'w')
        s = text.get(1.0, END)
        f.write(s)
        f.close()
    except:
        mb.showinfo("Информация", "Файл не сохранен")

def clear_text():
    if mb.askyesno("Вопрос", "Очистить текст?"):
        text.delete(1.0, END)

def popup(event):
    menu_popup.post(event.x_root, event.y_root)

root = Tk()

text = Text(width=50, height=25)
text.grid(row=0, column=0)
text.bind("<Button-3>", popup)

mainmenu = Menu(root)
root.config(menu=mainmenu)

filemenu = Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Открыть", command=insert_text)
filemenu.add_command(label="Сохранить", command=extract_text)
mainmenu.add_cascade(label="Файл", menu=filemenu)

menu_popup = Menu(tearoff=0)
menu_popup.add_command(label="Очистить", command=clear_text)

root.mainloop()
