import tkinter as tk
import sys
from tkinter import messagebox as msg
def vern():
    lib.otchist(1)
    output.pack_forget()
    entry.pack_forget() 
    btn1.pack_forget()
    btn2.pack_forget()
    btn3.pack_forget()
    btn4.pack_forget()
    btn5.pack_forget()
    btn6.pack_forget()
    btn7.pack_forget()

    label.config(text="Какую библиотеку вы хотите подключить?")
    pyt.pack()
    si_stl.pack()
    si.pack()


 
    root.update()



def pyth():
    global lib,entry,label
    si.pack_forget()
    si_stl.pack_forget()
    pyt.pack_forget()
    label.config(text="Изучите дек на Python")
    
    import lib
    output.config(text='')
    output.pack()
    entry.pack() 
    btn1.pack()
    btn2.pack()
    btn3.pack()
    btn4.pack()
    btn5.pack()
    btn6.pack()
    btn7.pack()
    root.update()

def si_plus():
    try:
        del sys.modules['lib']
    except: 
        sfoe=0
    si.pack_forget()
    si_stl.pack_forget()
    pyt.pack_forget()
    global ctypes,lib,entry,label

    label.config(text="Изучите дек на C++")
    output.config(text='')
    output.pack()
    entry.pack() 
    btn1.pack()
    btn2.pack()
    btn3.pack()
    btn4.pack()
    btn5.pack()
    btn6.pack()
    btn7.pack()
    
    import ctypes 
    lib = ctypes.CDLL('./proverka3.dll')
    lib.kolvo.restype = ctypes.c_int
    lib.dobav.argtypes = [ctypes.c_int,ctypes.c_int]
    lib.elem.argtypes = [ctypes.c_int]
    lib.otchist.argtypes = [ctypes.c_int]
    lib.elem.restype = ctypes.c_int
    root.update()

def si_plus_stl():
    try:
        del sys.modules['lib']
    except: 
        sfoe=0
    si.pack_forget()
    si_stl.pack_forget()
    pyt.pack_forget()
    global ctypes,lib,entry,label

    label.config(text="Изучите дек на C++ STL")
    output.config(text='')
    output.pack()
    entry.pack() 
    btn1.pack()
    btn2.pack()
    btn3.pack()
    btn4.pack()
    btn5.pack()
    btn6.pack()
    btn7.pack()
    
    import ctypes 
    lib = ctypes.CDLL('./proverka2.so')
    lib.kolvo.restype = ctypes.c_int
    lib.dobav.argtypes = [ctypes.c_int,ctypes.c_int]
    lib.elem.argtypes = [ctypes.c_int]
    lib.otchist.argtypes = [ctypes.c_int]
    lib.elem.restype = ctypes.c_int
    root.update()



root = tk.Tk()
root.title("Лабораторная работа 4_2")
root.geometry("600x500") 

label = tk.Label(text="Какую библиотеку вы хотите подключить?")
label.pack()

pyt = tk.Button(text="Python",command= lambda: pyth())
pyt.pack() 
si_stl = tk.Button(text="C++ STL",command= lambda: si_plus_stl())
si_stl.pack() 
si = tk.Button(text="C++",command= lambda: si_plus())
si.pack() 

def dob(pos):
    val = entry.get()
    if val.isdigit():
        lib.dobav(int(val),pos)
        entry.delete(0, tk.END)
        pokaz()
    else:
        msg.showerror("Ошибка","Введите целое число")
    root.update()
def pokaz():
    count = lib.kolvo()
    if count == 0:
        output.config(text="Дек пуст")
        return
        
    items = [str(lib.elem(int(i))) for i in range(count)]
    output.config(text="  ".join(items))
    root.update()
def pokaz_kolvo():
    count = lib.kolvo()
    msg.showerror("Количество ",f"Количество элементов: {count}")
def ud(op):
    lib.otchist(int(op))
    pokaz()


entry = tk.Entry(root, 
    highlightthickness=2,           
    highlightbackground="blue",     
    highlightcolor="green",           
    bd=0)
entry.pack() 
   

btn1 = tk.Button(text="Добавить в начало",command= lambda: dob(2))
btn1.pack() 

btn2 = tk.Button(text="Добавить в конец",command= lambda: dob(1))
btn2.pack() 

btn3 = tk.Button(text="Показать количество",command = pokaz_kolvo)
btn3.pack() 

btn4 = tk.Button(text="Удалить элемент слева",command = lambda: ud(2))
btn4.pack()

btn5 = tk.Button(text="Удалить элемент справа",command = lambda: ud(3))
btn5.pack()

btn6 = tk.Button(text="Удалить дек",command = lambda: ud(1))
btn6.pack() 

btn7 = tk.Button(text="Сменить библиотеку",command = vern)
btn7.pack()

output = tk.Label(root, text="", wraplength=350)
output.pack(pady=30)
btn1.pack_forget()
btn2.pack_forget()
btn3.pack_forget()
btn4.pack_forget()
btn5.pack_forget()
btn6.pack_forget()
btn7.pack_forget()
entry.pack_forget()

root.mainloop()