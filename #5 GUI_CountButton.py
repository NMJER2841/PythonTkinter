from tkinter import *
c=0
def count():
    global c
    c+=1
    l.config(text=c)
w=Tk()
w.config(bg='#c9c59f')
b=Button(w,text='Click')
b.config(command=count)
b.config(font=('Edwardian Script ITC',45))
b.config(bg='#9fc2c7')
b.config(fg='#dbdbdb')
b.config(activebackground='#c9c59f')
b.config(activeforeground='#1c1c1c')
v=PhotoImage(file=r"C:\Users\srevi\OneDrive\Pictures\WALLPAPER\Kitty Profile.png")
b.config(image=v)
b.config(compound='bottom')
l=Label(w,text=c)
l.config(font=('Berlin Sans FB',30))
l.config(bg='#c9c59f')
l.config(fg='#1c1c1c')
l.pack()
b.pack()
w.mainloop()
