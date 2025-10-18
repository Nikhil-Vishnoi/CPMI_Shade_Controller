# Uses Tkinter to ask user for expirement details before a run begins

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
win.geometry("1200x400")

###############################################################################
# Updates the information about the run in the text files where instruments
# need to know what the expirement name is
###############################################################################
def update():
   global entry
   string= entry.get()
   f = open('Comunications/Oscilliscope/Input/NameToSaveUnder.txt','w')
   f.write(string)
   f.close()
   f = open('Comunications/PressureGauge/Input/NameToSaveUnder.txt','w')
   f.write(string)
   f.close()

   f = open('Comunications\ThreadManager\Input\commands.txt','w')
   if (osc.get()  == 1):
       f.write("RUNOSC\n")
   if (timer.get()  == 1):
       f.write("RUNTIMER\n")
   if (gauge.get()  == 1):
       f.write("RUNGAUGE\n")
   if (lp.get() == 1):
       f.write("RUNLP\n")

   # Always make this last because runmfc has its own stall state for another user input
   # in the future if we have two devices that need to take user input make a threadmanager
   # for them and have them house the userinput screen and talker and run in its own thread
   if (mfc.get()  == 1):
       f.write("RUNMFC\n")
   f.close()
   exit(0)
#Initialize a Label to display the User Input
label=Label(win, text="", font=("Courier 22 bold"))
label.configure(text='Enter Experiment Details. \n \'-\' is a restricted character for experiment names')
label.pack()
#Create an Entry widget to accept User Input
entry= Entry(win, width= 40)
entry.focus_set()
entry.pack()


#    f = open('Comunications/MFC/Input/Using.txt','w')
#    if var1.get() == 1:
#        f.write("Using MFC_LABELED:A\n")
#    if var2.get() == 1:
#        f.write("Using MFC_LABELED:B\n")
#    f.close()
#    exit(0)
#
# var1 = IntVar()
# var2 = IntVar()
# c1 = ttk.Checkbutton(win, text='MFC A (Argon)',variable=var1, onvalue=1, offvalue=0)
# c1.pack()
# c2 = ttk.Checkbutton(win, text='MFC B (Nitrogen)',variable=var2, onvalue=1, offvalue=0)
# c2.pack()


#Create a Button to validate Entry Widget
ttk.Button(win, text= "Okay",width= 20, command=update).pack(pady=20)

# Allow user to chose which devices they want to control
osc = IntVar(value=1)
timer = IntVar(value=1)
mfc = IntVar(value=1)
gauge = IntVar(value=1)
lp = IntVar(value=1)
c1 = ttk.Checkbutton(win, text='Oscilliscope (ethernet:169.254.240.17, ONLY saves locally on Oscilliscope Make sure there is a USB connected to oscilliscope)',variable=osc, onvalue=1, offvalue=0)
c1.pack()
c2 = ttk.Checkbutton(win, text='Timer',variable=timer, onvalue=1, offvalue=0)
c2.pack()
c3 = ttk.Checkbutton(win, text='MFC (usb:COM3)',variable=mfc, onvalue=1, offvalue=0)
c3.pack()
c4 = ttk.Checkbutton(win, text='PressureGauge (usb:COM1)',variable=gauge, onvalue=1, offvalue=0)
c4.pack()
c5 = ttk.Checkbutton(win, text='Langmuir Probe (usb:COM6)',variable=lp, onvalue=1, offvalue=0)
c5.pack()
# Locks the program in a infinite loop until a button is pressed
win.mainloop()
