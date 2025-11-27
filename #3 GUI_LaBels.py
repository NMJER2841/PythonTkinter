from tkinter import *

w = Tk()

v = PhotoImage(file=r"C:\Users\srevi\OneDrive\Pictures\WALLPAPER\Kitty Profile.png")

l = Label(
    w,
    text='Are we out of the woods?',
    font=('Berlin Sans FB', 40),
    fg='#7f449c',
    bg='#c5b8cc',
    relief=RAISED,
    bd=5,
    padx=20,
    pady=20,
    image=v,
    compound='bottom'
)

l.pack()

w.mainloop()
