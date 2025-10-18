# Ask User which MFC are going to be used for the current expirement
###############################################################################
# Importing packages
###############################################################################

#Import the required Libraries
from tkinter import *
from tkinter import ttk
###############################################################################
# Start of program
###############################################################################
#Create an instance of Tkinter frame
win= Tk()
win.title("Main Screen")

#Set the geometry of Tkinter frame
win.geometry("710x140+300+460")
# root.geometry("710x430+300+0")

###############################################################################
# Updates the information about the run in the text files where instruments
# need to know what the expirement name is
###############################################################################
def start():
   f = open('Comunications/MFC/Input/Using.txt','w')
   if var1.get() == 1:
       f.write("Using MFC_LABELED:A\n")
   if var2.get() == 1:
       f.write("Using MFC_LABELED:B\n")
   f.close()
   exit(0)

var1 = IntVar()
var2 = IntVar()
c1 = ttk.Checkbutton(win, text='MFC A (Argon)',variable=var1, onvalue=1, offvalue=0)
c1.pack()
c2 = ttk.Checkbutton(win, text='MFC B (Nitrogen, Currently not working need to work with ALICAT to fix the COM connection)',variable=var2, onvalue=1, offvalue=0)
c2.pack()
#Create a Button to validate Entry Widget
ttk.Button(win, text= "Start",width= 20, command=start).pack(pady=20)

# Locks the program in a infinite loop until a button is pressed
win.mainloop()
