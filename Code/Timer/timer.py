# Uses Tkinter to create a timer to help with running trials
#

###############################################################################
# Importing Packages
###############################################################################

# Gui Software
from tkinter import *
# Time Management Software
import time
# Sound Management Software
import winsound
# File Management Software
import os

###############################################################################
# Start of Program
###############################################################################

#Create an instance of tkinter frame
win = Tk()
# This makes the screen pop up in the taskbar until the user selects it
win.focus_force()
# Screen size will be 300 x 300 and have the top left pixel start at point 0,0
# of the computer screen
win.geometry('300x300+0+0')
# No Resizing
win.resizable(False,False)
# Create Entry Widgets for HH MM SS
sec = StringVar()
Entry(win, textvariable=sec, width = 2, font = 'Helvetica 14').place(x=180, y=120)
sec.set('00')
mins = StringVar()
Entry(win, textvariable = mins, width =2, font = 'Helvetica 14').place(x=140, y=120)
mins.set('00')
hrs = StringVar()
Entry(win, textvariable = hrs, width =2, font = 'Helvetica 14').place(x=102, y=120)
hrs.set('00')

###############################################################################
# Helper function to open files
###############################################################################
def file_read(fname):
    content_array = []
    with open(fname) as f:
        #Content_list is the list that contains the read lines.
        for line in f:
            content_array.append(line)
        return content_array

###############################################################################
#Define the function for the timer
###############################################################################
def countdowntimer():
   times = int(hrs.get())*3600+ int(mins.get())*60 + int(sec.get())
   while times > -1:
      # Reading from the commands file incase the user wants to quit while the
      # program is stuck running the timer
      lines = file_read('Comunications\Timer\Input\commands.txt')
      os.remove('Comunications\Timer\Input\commands.txt')
      f = open('Comunications\Timer\Input\commands.txt','w')
      f.close()
      for line in lines:
          if 'KILL' in line:
              exit(0)
      minute,second = (times // 60 , times % 60)
      hour =0
      if minute > 60:
         hour , minute = (minute // 60 , minute % 60)
      sec.set(second)
      mins.set(minute)
      hrs.set(hour)
      #Update the time
      win.update()
      time.sleep(1)
      if(times == 0):
         # End of the timer
         # Call for attention
         winsound.Beep(432,2000)
         sec.set('00')
         mins.set('00')
         hrs.set('00')
      times -= 1

###############################################################################
# Code for the exit button
###############################################################################
def endprog():
    f = open('Comunications\ThreadManager\Input\commands.txt','w')
    f.write('KILL')
    f.close()

###############################################################################
# Overiding what happens when the x button is clicked
###############################################################################
def exitOveride():
    f = open('Comunications\ThreadManager\Input\commands.txt','w')
    f.write('KILL')
    f.close()
    root.destroy()

win.protocol('WM_DELETE_WINDOW', exitOveride)  # root is your root window

# Placing the buttons for conrtoling the timer starting and stopping
Label(win, font =('Helvetica bold',22), text = 'Timer').place(x=105,y=70)
Button(win, text='Start', bd ='2', command = countdowntimer).place(x=107, y=165)
Button(win, text="Exit", bd='2', command = endprog).place(x=167, y = 165)

# Locks the program in a loop until some button is clicked 
win.mainloop()
