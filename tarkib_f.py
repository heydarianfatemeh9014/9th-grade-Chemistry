import tkinter
from tkinter import *
import tkinter
from tkinter import messagebox
from PIL import Image , ImageTk


def tarkib_main():
    root1 = Toplevel()
    root1.title('School 9th Grade Help')
    root1.configure(bg="#D6D6D6")
    root1.geometry('500x800')
    root1.resizable(False,False)
    
    onsor_met = {
    "Li": 1,
    "Na": 1,
    "K": 1,
    "Mg": 2,
    "Ca": 2
}
    onsor_nmet = {
    "N": 5,
    "O": 6,
    "P": 5,
    "S": 6,
    "F": 7,
    "Cl": 7,
    "Br": 7,
    "I": 7}

    
    image1 = Image.open('images\\bpg.jpeg')
    image1 = image1.resize((500,800))
    bg_image1 = ImageTk.PhotoImage(image1)

    bg_lbl1 = Label(root1, image=bg_image1)
    bg_lbl1.place(relheight=1,relwidth=1)
    
    def admit_def():
        met =str(met_name_ent.get())
        nmet = str(nmet_name_ent.get())
        if met in onsor_met:
            elec_met = onsor_met[met]
        else:
            messagebox.showerror(message='همچین فلزی یا وجود ندارد و یا نمیتواند ترکیب یونی بسازد')
            
        if nmet in onsor_nmet:
            elec_nmet = onsor_nmet[nmet]
        else:
            messagebox.showerror(message='همچین نافلزی یا وجود ندارد و یا نمیتواند ترکیب یونی بسازد')
        
        bar_nmet = int(elec_met)
        bar_met = int(8 - (int(elec_nmet)))
        if bar_nmet == 1:
            txtt = (f'{met}{bar_met}{nmet}')

            if bar_met ==1:
                txtt = (f'{met}{nmet}')
            

            txtt = (f'{met}{bar_met}{nmet}')
        elif bar_met == 1:
            if bar_nmet ==1:
                txtt = (f'{met}{nmet}')
        
            txtt = (f'{met}{nmet}{bar_nmet}')
        elif int(bar_met)==int(bar_nmet):
                txtt = (f'{met}{nmet}')
        else:
            txtt = (f'{met}{bar_met}{nmet}{bar_nmet}')

        
        
        

        
            
        txttt = Label(master=root1,font=('Segoe Print',20,'bold'),text =txtt,bg = 'light blue',fg ='dark blue')
        txttt.place(x=200,y=400)
        
            
        

            
        
        
    
    
    
    
    met_name_ent = Entry(master=root1,font=('Segoe Print',20,'bold'),fg ='dark blue')
    met_name_ent.place(x=50,y=100)
    
    met_name_lbl = Label(master=root1,font=('Segoe Print',20,'bold'),text='فلز نماد',bg = 'light blue',fg ='dark blue')
    met_name_lbl.place(x=200,y=0)
    
    nmet_name_lbl = Label(master=root1,font=('Segoe Print',20,'bold'),text = 'نافلز نماد',bg = 'light blue',fg ='dark blue')
    nmet_name_lbl.place(x=200,y=200)
    
    nmet_name_ent = Entry(master=root1,font=('Segoe Print',20,'bold'),fg ='dark blue')
    nmet_name_ent.place(x=50,y=300)
    
    admit = Button(root1,text='تایید',font = ('Segoe print',22,'bold'), command=admit_def,border=False, bg='#54CF88'
                        , activeforeground='#54CF88',fg='#1E4B31', activebackground='#1E4B31').place(x=0,y=380)

    
    
    
    
    
    
    root1.mainloop()