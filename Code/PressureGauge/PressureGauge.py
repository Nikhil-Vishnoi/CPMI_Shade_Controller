# Pyvisa Controlller for the Ebera Pressure Guage
# Will constantly update what the Pressure reading is and graph it

######################################################################
# Importing Packages
######################################################################
# Used to connect to the Pressure Gauge
import serial
# Intelligent String Parsing Software
import re
# numpy for arrays
import numpy as np
from numpy import save
# Matplotlib for visual
import matplotlib.pyplot as plt
# For lagging the code
import time

import subprocess
###############################################################################
# Constants for Connecting to the Pressure Guage
###############################################################################
# The RS232 port that the EBERA Pressure Guage is connected to on the Computer
pname = "COM1"
# Where the PressureGauge will dump data to
doname = "Comunications/PressureGauge/Output/"
# Where the PressureGuage will recieve commands from other threads
diname = "Comunications/PressureGauge/Input/"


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
# Establishing a Connection with the Pressure Guage
###############################################################################

ser = serial.Serial(
 # RS232 is connected to COM1 of the computer
 port = pname,
 baudrate = 9600,
 parity = serial.PARITY_NONE, # Not using just need to declare
 stopbits = serial.STOPBITS_ONE, # 9th bit is irreleivant
 bytesize = serial.EIGHTBITS, # 7 bits of Data
 timeout = 3 # Time out so it is not stuck constantly reading
)



y = np.array([])
x = np.array([])
i = 0
# Every cycle get a new reading from the pressure guage
while(True):
    starttime = time.time()
    commands = file_read(diname+'commands.txt')
    reseted = False
    for command in commands:
        if (command == "RESET"):
            y = np.array([])
            x = np.array([])
            i = 0
            reseted = True
            print("RESETTING")
        if (command == "KILL"):
            exit(0)
        if (command == "SAVE"):
            np.save(diname+'x.npy',x)
            np.save(diname+'y.npy',y)
            subprocess.Popen(["python","Code/PressureGauge/SaveData.py"])

    # Reset the file
    fw = open(diname+'commands.txt','w')
    fw.close()

    if reseted:
        plt.plot(x,y)
        plt.xlabel("Time(s)")
        plt.ylabel("Pressure(torr)")
        plt.title("Just Restted")
        # plt.draw()
        plt.savefig((doname+'screen.png'))
        plt.close() # (doname+'View')
        continue

    s = ser.readline()
    # print("Time to Read from Guage")
    # print(time.time()-starttime)
    # starttime = time.time()
    # print(s)
    # s looks like b'0, 7.4200E+02,5, 7.5000E+02,5, 7.5000E+02\r\n'
    # print(s)
    s = str(s)
    # Use regex to pull the first scientific number from the string
    # because that is the pressure in torr.
    # print(s)
    match = re.findall(r"\d*\.\d\d\d\dE[+,-]\d\d",s)#*\.\d+",s)# "[0-9].[0-9][0-9][0-9][0-9]E[0-9]",s)
    # print(match)
    try:
        # Cut it off at 6 significant digits
        pressure = float("{:.6f}".format(float(match[0])*10**3))

        # pressure = pressure * 10**3
        # print(pressure)
    except Exception as inst:
        print("*************************")
        print("Error From PressureGuage.py")
        print(type(inst))
        print(inst)
        print("Message Read:",s)
        print("Resolution: Ignoring Message From Pressure Guage:",s)
        print("*************************")
        continue
    # print("Time to Analyze from Guage")
    # print(time.time()-starttime)
    # starttime = time.time()
    # Throw Away Garbage Pressure when x = 750 mtorr
    # if ( pressure == 750):
    #     continue
    # print(pressure)
    y = np.append(y,pressure) #y.append(match)
    # print(y)
    x = np.append(x,i)
    # print(x)
    # x = np.linspace(0,1,np.size(y))
    plt.plot(x,y)
    plt.xlabel("Time(s)")
    plt.ylabel("Pressure(mtorr)")
    # plt.draw()
    plt.savefig((doname+'screen.png'))
    plt.close() # (doname+'View')

    # plt.pause(10**-9)
    # print("Time to Produce Figure")
    # print(time.time()-starttime)

    i = i + 1

    # Quick Save the X and Y incase need to do some debugging
    # exit(0)
