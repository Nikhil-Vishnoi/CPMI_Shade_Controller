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
            instrument.write("OP1 1")
            # RUNLP, %f, %f, %f
            list = command.split(",")[1:]

            i = float(list[0])
            while i <= float(list[1]):
                # Set the voltage power
                instrument.write(("V1 "+str(i)))

                V = instrument.query("V1?")
                V = float(V[V.find(' '):])
                print(("Voltage Just set to "+str(V)))
                file = open('Comunications/Oscilliscope/Output/SaveDataStatus.txt','w')
                file.close()
                f = open('Comunications/Oscilliscope/Input/commands.txt','a')
                f.write(('SAVEWAVEFORM_LP,'+str(V)+'\n'))
                f.close()
                f = open('Comunications/Oscilliscope/Input/information.txt','w')
                f.write(('Probe_'+str(V).replace('V','')+'V\n'))
                f.close()
                done = False
                while(done == False):
                    # Going to stay here until command tells me done
                        commands = file_read('Comunications/Oscilliscope/Output/SaveDataStatus.txt')
                        # print(commands)
                        # Clear File
                        for command in commands:
                            if "DONE" in command:
                                done = True
                file = open('Comunications/Oscilliscope/Output/SaveDataStatus.txt','w')
                file.close()
                file = open('Comunications/Oscilliscope/Input/information.txt','w')
                file.close()
                i = i + float(list[2])
                # Need to wait for the OK signal from the oscilliscope save
            # Reset back to zero
            instrument.write(("V1 "+str(0)))
            instrument.write("OP1 0")
