# Uses Tkinter to create a view of the Pressure
# Guage Pressures and allow to user to save the
# Data from a run and also reset the counter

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

# Time management software
import time

###############################################################################
# Constants for the Screen of the Pressure Guage
###############################################################################
# Light yellow
bg_main = '#f2eccf'   #'#f2f2f2' <-- this one is light gray
# Dark Blue
bg_complem = '#486b8a'
# Where the PressureGauge will dump data to
doname = "Comunications/PressureGauge/Output/"
# Where the PressureGuage will recieve commands from other threads
diname = "Comunications/PressureGauge/Input/"

###############################################################################
# Start of Program Creating the Screen
###############################################################################

root = Tk()
root.title("PressureGuage View")

# 300x300 represents the widthxheight of the box
# 0+330 represents the location it spawns on the screen
root.geometry("300x300+0+330")
root.configure(background=bg_main)
# root.geometry("800x800+0+0")

# So that the image of the Graph does not take up the whole screen
# No Resizing
# root.resizable(False,False)
# Split the screen into two segments
root.grid_columnconfigure(1, weight = 1)
root.grid_rowconfigure(1, weight = 1)
# Point of forcing focus is so the gui pops up in the task bar
root.focus_force()
# Creates a Canvas Widget to draw onto
canvas=Canvas(width=350, height=350)
# canvas=Canvas(width=500, height=500)
canvas.grid(row = 0, column = 0)
canvas.configure(background=bg_complem)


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
root.protocol('WM_DELETE_WINDOW', exitOveride)

###############################################################################
# Buttons for User Input resetting and all
###############################################################################
def reset():
    print("trying to reset\n")
    fw = open(diname+'commands.txt','w')
    fw.write("RESET")
    fw.close()


reset_button = Button(root, text='Reset', bg = bg_main, fg = bg_complem, command = reset).place(x=0,y=280,width=150, height = 20)

def save():
    print("trying to save\n")
    fw = open(diname+'commands.txt','w')
    fw.write("SAVE")
    fw.close()
save_button  = Button(root, text='Save',  bg = bg_main, fg = bg_complem, command = save ).place(x=150,y = 280,width=150,height=20)
###############################################################################
# Infinite Loop while constatly getting the main image
###############################################################################
i = 0
while True:
    try:
        root.update()
        img = Image.open('Comunications/PressureGauge/Output/screen.png') #ImageTk.PhotoImage(file='Screen/screen.png')
        img = img.resize((300,280)) #5/3 Ratio of width to height
        img = ImageTk.PhotoImage(img)
        # Getting the screen image
        if i == 0:
            imageContainer = canvas.create_image(150,140,image=img)#255,155,image=img)
            i = 1
        else:
            canvas.itemconfig(imageContainer,image=img)
        time.sleep(1)
    except Exception as inst:
        # print("*************************")
        # print("Error From PressureGuage/Screen.py")
        # print(type(inst))
        # print(inst)
        # print("Resolution: Ignoring Current Screen Update")
        # print("*************************")
        # # exit(0)
        continue
