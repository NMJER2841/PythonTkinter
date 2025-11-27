from tkinter import *

def click():
    print('Clicked')
w=Tk()
b=Button(w,text='Click me')
b.config(command=click)
b.config(font=('Bell MT',40))
b.config(bg='#9fc2c7')
b.config(fg='#dbdbdb')
b.config(activebackground='#c9c59f')
b.config(activeforeground='#1c1c1c')
i=PhotoImage(file=r"C:\Users\srevi\OneDrive\Pictures\WALLPAPER\Kitty Profile.png")
b.config(image=i)
b.config(compound='bottom')
b.pack()
w.mainloop()
