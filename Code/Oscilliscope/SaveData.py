# Program that creates the figures from the channel data of the oscilliscope
# After creating figures also creates a csv to store the data for analysis
#

###############################################################################
# Importing packages
###############################################################################

# Graphing Software
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Data Manipulation Software
import numpy as np
from numpy import load

# File management Software
import os

# Intelligent String Parsing Software
import re

###############################################################################
# Helper function to open files
###############################################################################
#
# def file_read(fname):
#     content_array = []
#     with open(fname) as f:
#         #Content_list is the list that contains the read lines.
#         for line in f:
#             content_array.append(line)
#         return content_array

###############################################################################
# Getting basic data about what the Oscilliscope's state is
# Which channels are on
###############################################################################
ch1 = False
ch2 = False
ch3 = False
ch4 = False
f = open('Comunications/Oscilliscope/Input/config.txt','r')
config = f.readline()
if "CH1" in config:
    ch1 = True
if "CH2" in config:
    ch2 = True
if "CH3" in config:
    ch3 = True
if "CH4" in config:
    ch4 = True
f.close()
f = open('Comunications/Oscilliscope/Input/NameToSaveUnder.txt','r')
name_to_save_under = f.readline().replace('\n','') + "/Osc"
f.close()
quick_read = open('Comunications/Oscilliscope/Input/information.txt','r')
line = quick_read.readline()
print("LP:",line)
if "Probe" in line:
    print("Probe in line\n")
    name_to_save_under = name_to_save_under + "/"+line.replace('\n','')
quick_read.close()
# f = open()
# Where everything gets dumped
bigoutputdir = 'Output/'+name_to_save_under
# try:
#     os.mkdir(bigoutputdir)
# except:
#     i = 1 + 1
outputdir = bigoutputdir
# try:
#     os.mkdir(outputdir)
# except:
    # i = 1 + 1

###############################################################################
# Load in the data
###############################################################################

if ch1:
    ch1data = load('Comunications/Oscilliscope/Input/CH1.npy') * 10**-6
if ch2:
    ch2data = load('Comunications/Oscilliscope/Input/CH2.npy') * 10**-6
if ch3:
    ch3data = load('Comunications/Oscilliscope/Input/CH3.npy') * 10**-6
if ch4:
    ch4data = load('Comunications/Oscilliscope/Input/CH4.npy') * 10**-6
x_axis  = load('Comunications/Oscilliscope/Input/time.npy')

print(ch1data)

# Inside Comunications/Oscilliscope/Input/timeDescription.txt
# is a description of the timescale
f = open('Comunications/Oscilliscope/Input/timeDescription.txt','r')
timescale = f.readline().replace('\n','')
f.close()
# Scaling the time to be nice numbers
if 'us' in timescale:
    x_axis = x_axis * 10**6
if 'ns' in timescale:
    x_axis = x_axis * 10**9

###############################################################################
#  Creating the first figure for the Oscilliscope View
#  This one will have four subplots seperate for easy viewing
###############################################################################
screen, axises = plt.subplots(2,2,figsize=(10,10))

if ch1:
    try:
        axises[0][0].plot(x_axis,ch1data, color='tab:orange')
    except ValueError:
        print('There is some issue with inconsistancy of data sizes')
        axises[0][0].plot(np.linspace(0,1,np.size(ch1data)),ch1data, color='tab:orange')
    axises[0][0].set_xlabel(timescale)#'Time(us)')
    axises[0][0].set_ylabel('Current(Amp)')
    axises[0][0].set_title('Channel 1')
if ch2:
    axises[1][0].plot(x_axis,ch2data)
    axises[1][0].set_xlabel(timescale)#'Time(us)')
    axises[1][0].set_ylabel('Voltage(V)')
    axises[1][0].set_title('Channel 2')
if ch3:
    axises[0][1].plot(x_axis,ch3data)
    axises[0][1].set_xlabel(timescale)#'Time(us)')
    axises[0][1].set_ylabel('Current(A)')
    axises[0][1].set_title('Channel 3')
if ch4:
    try:
        axises[1][1].plot(x_axis,ch4data, color='tab:blue')
    except ValueError:
        print('There is some issue with inconsistancy of data sizes')
        axises[1][1].plot(np.linspace(0,1,np.size(ch4data)),ch4data, color='tab:orange')

    axises[1][1].set_xlabel(timescale)#'Time(us)')
    axises[1][1].set_ylabel('Voltage(V)')
    axises[1][1].set_title('Channel 4')

screen.savefig((outputdir+'/screen.png'),dpi = 100)
plt.close()
################################################################################
#  Creating the second figure for the Oscilliscope View
#  This one will have one plot with all channels for analysis
###############################################################################
fig, ax = plt.subplots(figsize=(10,6))

ax.set_xlabel(timescale)#'Time(us)')
first = False
if ch1:
    try:
        ax.plot(x_axis,ch1data,label='Channel 1',color = 'tab:orange')
    except ValueError:
        print('There is some issue with inconsistancy of data sizes')
        ax.plot(np.linspace(0,1,np.size(ch1data)),ch1data,label='Channel 1', color = 'tab:orange')
    ax.set_ylabel('Voltage(V)', fontsize=12)
    ax.yaxis.label.set_color('tab:orange')
    ax.tick_params(axis='y', colors='tab:orange')
    first = True
if ch2:
    if first == True:
        axis2 = ax.twinx()
    else:
        axis2 = ax
        axis2.spines.right.set_position(("axes", 1.2))
    axis2.plot(x_axis,ch2data,label='Channel 2', color = 'tab:purple')
    axis2.set_ylabel('Voltage(V)', fontsize=12)
    axis2.yaxis.label.set_color('tab:purple')
    axis2.tick_params(axis='y', colors='tab:purple')
    first = True
if ch4:
    if first == True:
        axis4 = ax.twinx()
        axis4.spines.right.set_position(("axes", 1.4))
    else:
        axis4 = ax

    try:
        axis4.plot(x_axis,ch4data,label='Voltage(CH4)', color = 'tab:blue')
    except ValueError:
        print('There is some issue with inconsistancy of data sizes')
        axis4.plot(np.linspace(0,1,np.size(ch4data)),ch4data,label='Channel 4', color = 'tab:blue')
    axis4.set_ylabel('Voltage (Amps)', fontsize=12)
    axis4.yaxis.label.set_color('tab:blue')
    axis4.tick_params(axis='y', colors='tab:blue')
    first = True

if ch3:
    axis3 = ax.twinx()
    axis3.plot(x_axis,ch3data,label='Current(CH3)',color = 'tab:green')
    axis3.set_ylabel('Current(v)', fontsize=12)
    axis3.yaxis.label.set_color('tab:green')
    axis3.tick_params(axis='y', colors='tab:green')


plt.title('Screen View Compiled', fontsize=20)
lines_labels = [ax.get_legend_handles_labels() for ax in fig.axes]
lines, labels = [sum(lol, []) for lol in zip(*lines_labels)]
fig.legend(lines, labels,fontsize = 'small', fancybox = True, prop = { "size": 10 })
# Tight layout so that everything is visible
fig.tight_layout()
fig.savefig((outputdir+'/screenMerged.png'),dpi = 100);
# Close the figure to preserve RAM
plt.close()

###############################################################################
# Dumping each channel into its own csv
###############################################################################
max = 0
if ch1:
    ch1writer = open((outputdir+'CH1.csv'),'w')
    max = np.size(ch1data)
if ch2:
    ch2writer = open((outputdir+'CH2.csv'),'w')
    max = np.size(ch2data)
if ch3:
    ch3writer = open((outputdir+'CH3.csv'),'w')
    max = np.size(ch3data)
if ch4:
    ch4writer = open((outputdir+'CH4.csv'),'w')
    max = np.size(ch4data)
i = 0
# print(np.size(ch1data))
while i < max:
    if ch1 and i < np.size(ch1data):
        ch1writer.write(str(x_axis[i]).rstrip('\x00').strip())
        ch1writer.write(',')
        ch1writer.write(str(ch1data[i]).rstrip('\x00').strip())
        if i+1 < max:
            ch1writer.write('\n')

    if ch2:
        ch2writer.write(str(x_axis[i]).rstrip('\x00').strip())
        ch2writer.write(',')
        ch2writer.write(str(ch2data[i]).rstrip('\x00').strip())
        if i+1 < max:
            ch2writer.write('\n')
    if ch3:
        ch3writer.write(str(x_axis[i]).rstrip('\x00').strip())
        ch3writer.write(',')
        ch3writer.write(str(ch3data[i]).rstrip('\x00').strip())
        if i+1 < max:
            ch3writer.write('\n')

    if ch4 and i < np.size(ch4data):
        ch4writer.write(str(x_axis[i]).rstrip('\x00').strip())
        ch4writer.write(',')
        ch4writer.write(str(ch4data[i]).rstrip('\x00').strip())
        if i+1 < max:
            ch4writer.write('\n')
    i = i + 1


f = open('Comunications/Oscilliscope/Output/SaveDataStatus.txt','w')
f.write('DONE')
f.close()
