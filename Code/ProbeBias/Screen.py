# Uses Tkinter to create the Oscilliscope View
# Comunicates with OscilliscopeData.py in two ways
# Gets Oscilliscope Screen dump everytime its updated to display
# Sends commands to Oscilliscope for configurations and commands to save waveform
#

###############################################################################
# Importing Packages
###############################################################################

# Screen Graphics Software
from tkinter import *
import tkinter as tk

# Image Loading Software
from PIL import Image, ImageTk
import PIL

# Time management Software
import time

# File System Management Software
import os

# Array and Data software
import numpy as np
from numpy import load

# Time management software
import time

# Software used to use the ! operator
import operator

# Var to hold whether the program should end or not
END_PROG = 0
# Colors for the Screen!
# Light yellow
bg_main = '#f2eccf'   #'#f2f2f2' <-- this one is light gray
# Dark Blue
bg_complem = '#486b8a'
###############################################################################
# Function to tell VoltageControl.py to save the run through the LP data
###############################################################################
def run():
    f = open('Comunications/LP/Input/VC.txt','a')
    f.write(('RUNLP,'+str(startingvoltage.get())+','+str(endingvoltage.get())+','+str(voltagestep.get())+'\n'))
    f.close()

# Creates the Screen
root = Tk()

root.title("Probe Bias")
# 710x430 represents the widthxheight of the box
# 300+0 represents the location it spawns on the screen
root.geometry("200x200+1020+0")
root.configure(background=bg_main)

# No Resizing
root.resizable(False,False)
# Point of forcing focus is so the gui pops up in the task bar
root.focus_force()
startingvoltage = StringVar()
startingvoltage.set(0)
endingvoltage = StringVar()
endingvoltage.set(0)
voltagestep = StringVar()
voltagestep.set(0)
Entry(root, textvariable = startingvoltage, width =5, fg = bg_complem, font = 'Helvetica',bd = 2).place(x=50, y=20, width = 70)
Label(root, font =('Helvetica',12),bg = bg_main, fg = bg_complem, text = 'Starting Voltage (V)').place(x=0,y=0)

Entry(root, textvariable = endingvoltage, width =5, fg = bg_complem, font = 'Helvetica',bd = 2).place(x=50, y=60, width = 70)
Label(root, font =('Helvetica',12),bg = bg_main, fg = bg_complem, text = 'Ending Voltage (V)').place(x=0,y=40)

Entry(root, textvariable = voltagestep, width =5, fg = bg_complem, font = 'Helvetica',bd = 2).place(x=50, y=100, width = 70)
Label(root, font =('Helvetica',12),bg = bg_main, fg = bg_complem, text = 'Voltage Step (V)').place(x=0,y=80)

button2 = tk.Button(root, text='Run LP traces', fg = bg_complem, command = run).place(x=50,y=120)

while(1):
    root.update()
