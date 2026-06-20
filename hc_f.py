import tkinter
from tkinter import *
import tkinter
from tkinter import messagebox
from PIL import Image , ImageTk
import tkinter as tk
from tkinter import ttk

def hc_main():
    
    hcn = {1 :'مت',
        2 :'ات',
        3 :'پروپ',
        4 :'بوت',
        5 :'پنت',
        6 :'هگز',
        7 :'هپت',
        8 :'اکت',
        9 :'نون',
        10 :'دک',
        11 :'آندک',
        12 :'دودک',
        13 :'تریدک',
        14 :'تترادک',
        15 :'پنتادک',
        16 :'هگزادک',
        17 :'هپتادک',
        18 :'اکتادک',
        19 :'نونادک',
        20 :'ایکوز',
        21 :'هنیکوس',
        22 :'دوکوز',
        23 :'تریکوز',
        24 :'تترکوز',
        25 :'پنتاکوز',
        26 :'هگزاکوز',
        27 :'هپتاکوز',
        28 :'اکتاکوز',
        29 :'نوناکوز'}

    root1 = Toplevel()
    root1.title('School 9th Grade Help')
    root1.configure(bg="#D6D6D6")
    root1.geometry('500x800')
    root1.resizable(False,False)

    
    image1 = Image.open('images\\gbg.jpeg')
    image1 = image1.resize((500,800))
    bg_image1 = ImageTk.PhotoImage(image1)

    bg_lbl1 = Label(root1, image=bg_image1)
    bg_lbl1.place(relheight=1,relwidth=1)
    
    opt= ['آلکان','آلکن','آلکین']
    lbl1 = Label(master=root1,font=('Segoe Print',20,'bold'),text = 'بسازید میخواهید هیدروکربنی نوع چه',bg = 'light green',fg ='dark green')
    lbl1.pack()
    drop = ttk.Combobox(root1, values=opt, font=("Arial", 16))
    drop.pack(padx=20, pady=10, ipadx=10, ipady=5)
    
    
    opt1= [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29]
    lbl11 = Label(master=root1,font=('Segoe Print',20,'bold'),text = 'دارید کربن چند',bg = 'light green',fg ='dark green')
    lbl11.pack()
    drop1 = ttk.Combobox(root1, values=opt1, font=("Arial", 16))
    drop1.pack(padx=20, pady=10, ipadx=10, ipady=5)
    
    def select():
        select_opt = drop.get()
        select_opt1 = int(drop1.get())
        if str(select_opt) == str(opt[0]):
            hc_txt = f'{hcn[select_opt1]}ان\n C{select_opt1}H{(int(select_opt1)*2)+2}'
            res = Label(master=root1,font=('Segoe Print',20,'bold'),text = hc_txt ,bg = 'light blue',fg ='dark blue')
            res.pack()
            
        if str(select_opt) == str(opt[1]):
            hc_txt = f'{hcn[select_opt1]}ن\n C{select_opt1}H{(int(select_opt1)*2)}'
            res = Label(master=root1,font=('Segoe Print',20,'bold'),text = hc_txt ,bg = 'light blue',fg ='dark blue')
            res.pack()
            
        if str(select_opt) == str(opt[2]):
            hc_txt = f'{hcn[select_opt1]}ین\n C{select_opt1}H{(int(select_opt1)*2)-2}'
            res = Label(master=root1,font=('Segoe Print',20,'bold'),text = hc_txt ,bg = 'light blue',fg ='dark blue')
            res.pack()
        
    
    
    
    admit = Button(root1,text='تایید',font = ('Segoe print',22,'bold'), command=select,border=False, bg='#54CF88'
                        , activeforeground='#54CF88',fg='#1E4B31', activebackground='#1E4B31').place(x=0,y=380)


    
   
    

        
    
    
    
    
    
    root1.mainloop()