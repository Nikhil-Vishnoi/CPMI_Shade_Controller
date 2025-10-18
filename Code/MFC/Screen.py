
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

import json


def file_read(fname):
    content_array = []
    with open(fname) as f:
        #Content_list is the list that contains the read lines.
        for line in f:
            content_array.append(line)
        return content_array

configurations = file_read('Comunications/MFC/Input/Using.txt')
arg = False
ni = False
for line in configurations:
    if "MFC_LABELED:A" in line:
        arg = True
    if "MFC_LABELED:B" in line:
        ni = True
# Var to hold whether the program should end or not
END_PROG = 0
# Colors for the Screen!
# Light yellow
bg_main = '#f2eccf'   #'#f2f2f2' <-- this one is light gray
# Dark Blue
bg_complem = '#486b8a'

# Creates the Screen
win= Tk()
win.title("Main Screen")
win.configure(background=bg_main)

argsetpoint = tk.StringVar()
argsetpoint.set("0")
nisetpoint  = tk.StringVar()
nisetpoint.set("0")
oldnisetpoint = 0
oldargsetpoint = 0
# win.geometry("550x140")
win.geometry("710x140+300+460")

if arg:
    argtext = tk.StringVar()
    argtext.set(("Argon SetPoint Currently: "+str(oldargsetpoint)))
    label=Label(win, text="", font=("Courier 8 bold"), fg = bg_complem, bg = bg_main)
    label.configure(text=argtext.get())
    label.pack()
    #Create an Entry widget to accept User Input
    arg= Entry(win, width= 40, textvariable = argsetpoint, fg = bg_complem, bg = bg_main)
    arg.focus_set()
    arg.pack()
if ni:
    nitext = tk.StringVar()
    nitext.set(("Argon SetPoint Currently: "+str(oldnisetpoint)))
    label2=Label(win, text="", font=("Courier 8 bold"), fg = bg_complem, bg = bg_main)
    label2.configure(text=nitext.get())
    label2.pack()
    #Create an Entry widget to accept User Input
    ni= Entry(win, width= 40, textvariable = nisetpoint, fg = bg_complem, bg = bg_main)
    ni.focus_set()
    ni.pack()


def update():
    print("Trying to send out new information")
    global oldnisetpoint
    global oldargsetpoint
    # First our inputs are only valid if they are floats
    f = open('Comunications/MFC/Input/usrcommands.txt','w')

    currargsetpoint = 0
    currnisetpoint  = 0
    if arg:
        try:
            currargsetpoint = float(arg.get())
            argvalid = True
        except:
            argvalid = False
            argsetpoint.set("Invalid Input")
        if argvalid == True and currargsetpoint != oldargsetpoint:
            f.write("Ar,")
            f.write(str(currargsetpoint))
            f.write("\n")
    if ni:
        try:
            currnisetpoint = float(ni.get())
            nivalid = True
        except:
            nivalid = False
            nisetpoint.set("Invalid Input")

        if nivalid == True and currnisetpoint != oldnisetpoint:
            f.write("Ni,")
            f.write(str(currnisetpoint))
            f.write("\n")
    # oldnisetpoint = currnisetpoint
    # oldargsetpoint = currargsetpoint
    f.close()

tk.Button(win, text= "Update",width= 20, command=update).place(x=200,y=120)


###############################################################################
# Overiding the x button so when the Oscilliscope view is closesd everything stops
###############################################################################
def exitOveride():
    print("Exitting from x button ")
    f = open('Comunications\ThreadManager\Input\commands.txt','w')
    f.write('KILL')
    f.close()
    win.destroy()
    END_PROG = 1

win.protocol('WM_DELETE_WINDOW', exitOveride)
###############################################################################
# Creating the Buttons on the Button Canvas
###############################################################################
while(True):
    win.update()

    # Read the input data from the mfc
    statuses = file_read('Comunications/MFC/Output/status.txt')
    for status in statuses:
        status = status.replace("\'","\"")

        dict = json.loads(status)
        if dict['gas'] == 'Ar':
            oldargsetpoint = dict['setpoint']
        if dict['gas'] == 'N2':
            oldnisetpoint = dict['setpoint']
    if arg:
        argtext.set(("Argon SetPoint Currently: "+str(oldargsetpoint)))
        label.config(text = argtext.get())
    if ni:
        nitext.set(("Nitrogen SetPoint Currently: "+str(oldnisetpoint)))
        label2.config(text = nitext.get())



    if END_PROG == 1:
        exit(0)
