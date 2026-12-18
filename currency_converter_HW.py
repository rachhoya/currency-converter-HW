from tkinter import *

window=Tk()
window.geometry("400x350")
window.config(background="steelblue1")
window.title("Currency converter")

def convert():
    answer=float(entry1.get())
    rupees=float(answer*83)

    t1.delete("1.0",END)
    t1.insert(END,rupees)



dollars=Label(window,text="Enter US dollars:",font=("Arial",13))
dollars.grid(row=0,column=0,pady=20)

entry1=Entry(window,width=15,font=("Arial",13))
entry1.grid(row=0,column=1)

convert=Button(window,relief="raised",text="Convert to rupees",command=convert)
convert.grid(row=1,column=0)

t1=Text(window,height=1,width=20,font=("Arial",13))
t1.grid(row=2,column=0,pady=20,padx=20)


window.mainloop()