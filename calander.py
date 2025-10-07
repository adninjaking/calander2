from tkinter import *
import calendar

def showcal():
    root = Tk()
    root.title("calendar")
    root.geometry("600x600")
    year = int(yearinput.get())

    calcontent= calendar.calendar(year)

    calendaryear = Label(root,text = calcontent,font = ("courier",10),justify = LEFT)
    calendaryear.pack(padx=10,pady = 10)
 

    root.mainloop()



    

window = Tk()
window.title("calender app")
window.geometry("600x400")
window.config(background="light blue")

caltitle = Label(window,text="Calendar",bg = "light blue",fg="black",font=("Arial",30))
caltitle.pack()

yeartitle = Label(window,text="Enter year",bg = "light blue",fg="black",font=("Arial",20))
yeartitle.pack()

yearinput = Entry(window,width=50)
yearinput.pack()

showbutton = Button(window,text="show calendar", bg = "light blue",command= showcal)
showbutton.pack()

exitbutton = Button(window,text="exit", bg = "light blue",command = window.destroy)
exitbutton.pack()



window.mainloop()






