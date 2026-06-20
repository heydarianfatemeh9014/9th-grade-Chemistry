import tkinter
from tkinter import *
import tkinter
from PIL import Image , ImageTk
from PIL import *
from tarkib_f import *
from tana_f import *
from hc_f import*
def main():
    import tkinter

    root = Tk()
    root.title('School 9th Grade Help')
    root.configure(bg="#D6D6D6")
    root.geometry('500x800')
    root.resizable(False,False)
    
    image = Image.open('images\\pbg.jpeg')
    image = image.resize((800,800))
    bg_image = ImageTk.PhotoImage(image)

    bg_lbl = Label(root, image=bg_image)
    bg_lbl.place(relheight=1,relwidth=1)
    
    

    def tarkib_def():
        tarkib_main()
    def tana_def():
        tana_main()
    def hc_def():
        hc_main()

    tarkib_btn = Button(root,text='یونی ترکیبات',font = ('Segoe print',22,'bold'), command=tarkib_def,border=False, bg='#D0AAE0'
                        , activeforeground='#D0AAE0',fg='#6F3B82', activebackground='#6F3B82').place(x=80,y=120)

    tana_btn = Button(root,text='تناوبی جدول',font = ('Segoe print',22,'bold'), command=tana_def,border=False, bg='#D0AAE0'
                        , activeforeground='#D0AAE0',fg='#6F3B82', activebackground='#6F3B82').place(x=80,y=230)
    hc_btn = Button(root,text='ها هیدروکربن',font = ('Segoe print',22,'bold'), command=hc_def,border=False, bg='#D0AAE0'
                        , activeforeground='#D0AAE0',fg='#6F3B82', activebackground='#6F3B82').place(x=80,y=340)

    root.mainloop()


if __name__ == '__main__':
    main()


