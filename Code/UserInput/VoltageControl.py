# Voltage Controller for the Langmuir Probe scan

# If any connection errors check with device manager that the
# Power source is actually connected to COM
port = "COM6"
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
import pyvisa
import time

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


commport = "Comunications/LP/Input/VC.txt"


# Open the serial port
rm = pyvisa.ResourceManager()
instrument = rm.open_resource(port)

# Configure the serial port (optional)
instrument.baud_rate = 9600  # Set the baud rate
instrument.timeout = 5000  # Set the timeout (in milliseconds)
current_lim = .3 # Amps
# Send a command to the instrument
# instrument.write("V<2><1>")
# osc.query('TIME_DIV?')
print(instrument.query('*IDN?'))
instrument.write(("V1 "+str(0)))
instrument.write(("I1 "+str(current_lim)))
print("Entering Loop")
file = open(commport,'w')
file.close()
while(1):
    commands = file_read(commport)
    # print(commands)
    # Clear File
    file = open(commport,'w')
    file.close()
    for command in commands:
        print(command)
        if ("RUNLP" in command):
            # RUNLP, %f, %f, %f
            list = command.split(",")[1:]
            print(list[0])
            print(list[1])
            print(list[2])

            i = float(list[0])
            while i < float(list[1]):
                print(i)
                i = i + float(list[2])
                # Set the voltage power
                instrument.write(("V1 "+str(i)))
                V = instrument.query("V1?")
                print(V)
                print("Voltage Just set Now trying to save with the oscillscope")
                
                done = False
                while(done == False):
                    # Going to stay here until command tells me done
                    commands = file_read(commport)
                    # print(commands)
                    # Clear File
                    file = open(commport,'w')
                    file.close()
                    for command in commands:
                        if "SAVED" in command:
                            done = True


                time.sleep(.5)
                # Need to wait for the OK signal from the oscilliscope save
            instrument.write(("V1 "+str(0)))



#
# instrument.write(("V1V "+str(0)))
#
# i = 1
# while i < 10:
#     instrument.write(("V1V "+str(i)))
#     i = i + 1
# instrument.write(("V1V "+str(i)))
# Read the response from the instrument
# response = instrument.read()
# print(response)
