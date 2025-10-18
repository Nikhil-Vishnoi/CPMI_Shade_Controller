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
# Function to tell OscilliscopeData.py to save the waveform data
###############################################################################
def save():
    f = open('Comunications/Oscilliscope/Input/commands.txt','a')
    f.write('SAVEWAVEFORM\n')
    f.close()

# Creates the Screen
root = Tk()

root.title("Oscilliscope View")
# 710x430 represents the widthxheight of the box
# 300+0 represents the location it spawns on the screen
root.geometry("710x430+300+0")
root.configure(background=bg_main)

# No Resizing
root.resizable(False,False)
# Split the screen into two segments
root.grid_columnconfigure(1, weight = 1)
root.grid_rowconfigure(1, weight = 1)
# Point of forcing focus is so the gui pops up in the task bar
root.focus_force()
# Creates a Canvas Widget to draw onto
canvas=Canvas(width=500, height=300)
canvas.grid(row = 0, column = 0)
###############################################################################
# Creating the Buttons on the Button Canvas
###############################################################################

button = Button(root, text='Save Waveform',bg = bg_main, fg = bg_complem, command = save).place(x=100,y=350,width=350, height = 50)
ch1 = IntVar()
ch2 = IntVar()
ch3 = IntVar()
ch4 = IntVar()
ch1val = False
ch2val = False
ch3val = False
ch4val = False

###############################################################################
# Code for turning channels on or off when using the check buttons
###############################################################################

def channel1():
    global ch1val
    ch1val = operator.not_(ch1val)
    f = open('Comunications/Oscilliscope/Input/commands.txt','a')
    f.write('CH1')
    if ch1val:
        f.write("ON\n")
    else:
        f.write("OFF\n")
    f.close()

def channel2():
    global ch2val
    ch2val = operator.not_(ch2val)
    f = open('Comunications/Oscilliscope/Input/commands.txt','a')
    f.write('CH2')
    if ch2val:
        f.write("ON\n")
    else:
        f.write("OFF\n")
    f.close()
def channel3():
    global ch3val
    ch3val = operator.not_(ch3val)
    f = open('Comunications/Oscilliscope/Input/commands.txt','a')
    f.write('CH3')
    if ch3val:
        f.write("ON\n")
    else:
        f.write("OFF\n")
    f.close()
def channel4():
    global ch4val
    ch4val = operator.not_(ch4val)
    f = open('Comunications/Oscilliscope/Input/commands.txt','a')
    f.write('CH4')
    if ch4val:
        f.write("ON\n")
    else:
        f.write("OFF\n")
    f.close()
var1 = 1
c1 = tk.Checkbutton(root,text='CH1',variable=ch1, bg = bg_main, fg = bg_complem, onvalue=1, offvalue=0, command=channel1).place(x=100,y=315)
c2 = tk.Checkbutton(root,text='CH2',variable=ch2, bg = bg_main, fg = bg_complem, onvalue=1, offvalue=0, command=channel2).place(x=200,y=315)
c3 = tk.Checkbutton(root,text='CH3',variable=ch3, bg = bg_main, fg = bg_complem, onvalue=1, offvalue=0, command=channel3).place(x=300,y=315)
c4 = tk.Checkbutton(root,text='CH4',variable=ch4, bg = bg_main, fg = bg_complem, onvalue=1, offvalue=0, command=channel4).place(x=400,y=315)


###############################################################################
# Unused but the original code for the exit button
###############################################################################
def stop():
    global END_PROG
    print("Attempting to exit from button")
    f = open('Comunications/ThreadManager/Input/commands.txt','w')
    # Write the Command SAVEWAVEFORM to the OscilliscopeData.py thats running
    f.write('KILL\n')
    f.close()
    END_PROG = 1
#exbutton = tk.Button(buttoncanvas, text='Exit', command = stop).place(x=300,y=0)




###############################################################################
# Takes the values in the userinterface area of offsets and scales and then
# sends the data to the Oscilliscope to set it up
###############################################################################
def setSettings():
    global ch1scale
    global ch1offset
    global ch2scale
    global ch2offset
    global ch3scale
    global ch3offset
    global ch4scale
    global ch4offset
    global timebase
    global timeoffset
    f = open('Comunications/Oscilliscope/Input/commands.txt','w')
    f.write(('TIMESCALE,'+timebase.get()+'\n'))
    f.write(('TIMEOFFSET,'+timeoffset.get()+'\n'))
    if ch1val:
        f.write(('CH1SCALE,'+ch1scale.get()+'\n'))
        f.write(('CH1OFFSET,'+ch1offset.get()+'\n'))
    else:
        ch1scale.set('OFF')
        ch1offset.set('OFF')
    if ch2val:
        f.write(('CH2SCALE,'+ch2scale.get()+'\n'))
        f.write(('CH2OFFSET,'+ch2offset.get()+'\n'))
    else:
        ch2scale.set('OFF')
        ch2offset.set('OFF')

    if ch3val:
        f.write(('CH3SCALE,'+ch3scale.get()+'\n'))
        f.write(('CH3OFFSET,'+ch3offset.get()+'\n'))
    else:
        ch3scale.set('OFF')
        ch3offset.set('OFF')

    if ch4val:
        f.write(('CH4SCALE,'+ch4scale.get()+'\n'))
        f.write(('CH4OFFSET,'+ch4offset.get()+'\n'))
    else:
        ch4scale.set('OFF')
        ch4offset.set('OFF')

    # After fiddling with the settings need to send messages to return on all
    # the channels
    if ch1val:
        f.write('CH1ON\n')
    if ch2val:
        f.write('CH2ON\n')
    if ch3val:
        f.write('CH3ON\n')
    if ch4val:
        f.write('CH4ON\n')
    f.close()
###############################################################################
# Updates the settings of the Oscilliscope offsets and what not
###############################################################################
def refreshSettings():
    global ch1scale
    global ch1offset
    global ch2scale
    global ch2offset
    global ch3scale
    global ch3offset
    global ch4scale
    global ch4offset
    global timebase
    global timeoffset
    settings = np.loadtxt('Comunications/Oscilliscope/Input/Settings.csv',delimiter=",", dtype=str)
    print(settings)
    ch1scale.set(settings[1,1])
    ch1offset.set(settings[1,2])
    ch2scale.set(settings[2,1])
    ch2offset.set(settings[2,2])
    ch3scale.set(settings[3,1])
    ch3offset.set(settings[3,2])
    ch4scale.set(settings[4,1])
    ch4offset.set(settings[4,2])
    timebase.set(settings[5,1])
    timeoffset.set(settings[5,2])

###############################################################################
# Text boxes to set up and change to time offset, time scale, channel offset and
# channel scale
###############################################################################
button2 = tk.Button(root, text='Save Changes', bg = bg_main, fg = bg_complem, command = setSettings).place(x=520,y=0)
button3 = tk.Button(root, text='Refresh', bg = bg_main, fg = bg_complem, command = refreshSettings).place(x=620,y=0)
ch1scale = StringVar()
ch1offset = StringVar()
Entry(root, textvariable = ch1scale, width =5, bg = bg_main, fg = bg_complem, font = 'Helvetica',bd = 2).place(x=620, y=30, width = 70)
Label(root, font =('Helvetica',12),bg = bg_main, fg = bg_complem, text = 'Ch1Scale').place(x=520,y=30)
Entry(root, textvariable = ch1offset, bg = bg_main, fg = bg_complem, width =5, font = 'Helvetica',bd = 2).place(x=620, y=70, width = 70)
Label(root, font =('Helvetica',12), bg = bg_main, fg = bg_complem, text = 'Ch1Offset').place(x=520,y=70)

ch2scale = StringVar()
ch2offset = StringVar()
Entry(root, textvariable = ch2scale, bg = bg_main, fg = bg_complem, width =5, font = 'Helvetica',bd = 2).place(x=620, y=110, width = 70)
Label(root, font =('Helvetica',12), bg = bg_main, fg = bg_complem, text = 'Ch2Scale').place(x=520,y=110)
Entry(root, textvariable = ch2offset, bg = bg_main, fg = bg_complem, width =5, font = 'Helvetica',bd = 2).place(x=620, y=150, width = 70)
Label(root, font =('Helvetica',12), bg = bg_main, fg = bg_complem, text = 'Ch2Offset').place(x=520,y=150)

ch3scale = StringVar()
ch3offset = StringVar()
Entry(root, textvariable = ch3scale, bg = bg_main, fg = bg_complem, width =5, font = 'Helvetica',bd = 2).place(x=620, y=190, width = 70)
Label(root, font =('Helvetica',12), bg = bg_main, fg = bg_complem, text = 'Ch3Scale').place(x=520,y=190)
Entry(root, textvariable = ch3offset, bg = bg_main, fg = bg_complem, width =5, font = 'Helvetica',bd = 2).place(x=620, y=230, width = 70)
Label(root, font =('Helvetica',12), bg = bg_main, fg = bg_complem, text = 'Ch3Offset').place(x=520,y=230)


ch4scale = StringVar()
ch4offset = StringVar()
Entry(root, textvariable = ch4scale, bg = bg_main, fg = bg_complem, width =5, font = 'Helvetica',bd = 2).place(x=620, y=270, width = 70)
Label(root, font =('Helvetica',12), bg = bg_main, fg = bg_complem, text = 'Ch4Scale').place(x=520,y=270)
Entry(root, textvariable = ch4offset, bg = bg_main, fg = bg_complem, width =5, font = 'Helvetica',bd = 2).place(x=620, y=310, width = 70)
Label(root, font =('Helvetica',12), bg = bg_main, fg = bg_complem, text = 'Ch4Offset').place(x=520,y=310)

timebase = StringVar()
timeoffset = StringVar()
Entry(root, textvariable = timebase, bg = bg_main, fg = bg_complem, width =5, font = 'Helvetica',bd = 2).place(x=620, y=350, width = 70)
Label(root, font =('Helvetica',12), bg = bg_main, fg = bg_complem, text = 'timebase').place(x=520,y=350)
Entry(root, textvariable = timeoffset, bg = bg_main, fg = bg_complem, width =5, font = 'Helvetica',bd = 2).place(x=620, y=390, width = 70)
Label(root, font =('Helvetica',12), bg = bg_main, fg = bg_complem, text = 'timeoffset').place(x=520,y=390)

###############################################################################
# Loading up starting data
# Default have Channel 1 and 4 on. Channel 2 and 3 off.
###############################################################################
refreshSettings()
f = open('Comunications/Oscilliscope/Input/config.txt','r')
config = f.readline()
f.close()
print(config)
if "CH1" in config:
    ch1val = True
    ch1.set(1)

if "CH2" in config:
    ch2val = True
    ch2.set(1)

if "CH3" in config:
    ch3val = True
    ch3.set(1)

if "CH4" in config:
    ch4val = True
    ch4.set(1)

###############################################################################
# Overiding the x button so when the Oscilliscope view is closesd everything stops
###############################################################################
def exitOveride():
    print("Exitting from x button ")
    f = open('Comunications\ThreadManager\Input\commands.txt','w')
    f.write('KILL')
    f.close()
    root.destroy()
    END_PROG = 1
root.protocol('WM_DELETE_WINDOW', exitOveride)  # root is your root window

###############################################################################
# Infinite loop that continously updates the screen view of the Oscilliscope that
# is given by the OscilliscopeData.py
###############################################################################
i = 0
# The point of the image container is to save RAM because its a alternative to
# continously stacking new images on top of each other.
imageContainer = 0
while True:
    if END_PROG == 1:
        exit(0)
    # Updating Screen
    try:
        root.update()
        img = Image.open('Comunications/Oscilliscope/Output/screen.png') #ImageTk.PhotoImage(file='Screen/screen.png')
        img = img.resize((500,300)) #5/3 Ratio of width to height
        img = ImageTk.PhotoImage(img)
        # Getting the screen image
        if i == 0:
            imageContainer = canvas.create_image(255,155,image=img)#255,155,image=img)
        else:
            canvas.itemconfig(imageContainer,image=img)
        time.sleep(.2)
    except Exception as inst:
        # print("*************************")
        # print("Error From Oscilliscpe/Screen.py")
        # print(type(inst))
        # print(inst)
        # print("Resolution: Ignoring Current Screen Update")
        # print("*************************")
        #print("Some image error")
        continue
    i = i + 1
