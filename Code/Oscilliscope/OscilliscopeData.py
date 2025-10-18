# Where pyvisa is used to connect to Oscilliscope(Rigol SDS 2204X HD)
# after connecting to oscilliscope constantly dumsp the screen as a png for
# display and also constantly reads the text file called commands.txt which
# interfaces with the Oscilliscope.
#
# Commands used from the following control manual
# https://siglentna.com/wp-content/uploads/dlm_uploads/2017/10/ProgrammingGuide_forSDS-1-1.pdf

###############################################################################
# Importing packages
###############################################################################

# Uses Pyvisa to query waveforms from the Oscilliscope
import pyvisa as visa

# Data Manipulation Software
import numpy as np
from numpy import save

# File and System Manipulation Software
import os

# Time Managing Software
import time

# subproccess managment Software
import subprocess

###############################################################################
# Setting up to run by clearing command queue and setting up default settings
###############################################################################
# Clear the commands.txt for a fresh run
f = open('Comunications/Oscilliscope/Input/commands.txt','w')
f.close()

# Booleans to represent which channels are known to be on and off
# Defualt everything is off
ch1 = False
ch2 = False
ch3 = False
ch4 = False
# Ip address of the Oscilliscope to be used when connecting with Pyvisa
# If there is a error about the ip not working this is because the Oscilliscope
# has a dynamic ip so try to do something with the physical location
#   Internet Address      Physical Address      Type
#   169.254.240.17        74-5b-c5-21-dc-9d     dynamic
# To find this type ipconfig /all in the powershell
# Find the Ip address for the ethernet connection
# If you are going to change this also update line 87 of UserInput/UserInput.py
ip = '169.254.240.17'#'169.254.240.17'
instrumentid = 'inst0'
pyVisaSetup = 'TCPIP0::'+ip+'::'+instrumentid+'::INSTR'
print("Trying to connect to oscilliscope: ",pyVisaSetup,"\n")
osc = visa.ResourceManager().open_resource(pyVisaSetup)
print('Connected to oscillsicope')
# Setup a timeout to be big so it doesnt fail when it is working
osc.timeout = 500000000

NORMALIZE = False
###############################################################################
# Code for the save waveform function
# Uses pyvisa to query the data from the oscilliscope and then
# runs a subproccess SaveData.py to analyze the data and create figures
###############################################################################
def saveWaveform(osc, LP = False, V = 0):
    # Currently this will save data in on the UDSK connected to the Oscilloscope
    # And it will try to collect the data and store it locally on the computer

    global ch1,ch2,ch3,ch4
    if ch1 == False and ch2 == False and ch3 == False and ch4 == False:
        print("Need to specify to program which channels are turned on \n")
        return
    length = 0
    if LP == False:
        f = open('Comunications/Oscilliscope/Input/information.txt','w')
        f.write(('FALSE\n'))
        f.close()

    if ch1:
        # Get the channels volt scale and the volt offset
        voltscale = float(osc.query(':CHAN1:SCAL?'))
        voltoffset = float(osc.query(':CHAN1:OFFS?'))
        ch1data = np.array(osc.query_binary_values('C1:WF? DAT2',datatype='i',is_big_endian=True))
        ch1data = (ch1data-128) * voltscale / 500 - voltoffset
        if NORMALIZE:
            ch1data = ch1data-ch1data[0]
        osc.write('WFSU SP, 1,NP, 0, FP, 0')
        time.sleep(.1)
        save('Comunications\\Oscilliscope\\Input\\CH1.npy',ch1data)
        length = len(ch1data)
    if ch2:
        voltscale = float(osc.query(':CHAN2:SCAL?'))
        voltoffset = float(osc.query(':CHAN2:OFFS?'))
        ch2data = np.array(osc.query_binary_values('C2:WF? DAT2',datatype='i',is_big_endian=True))
        ch2data = (ch2data-128) * voltscale / 500 - voltoffset
        if NORMALIZE:
            ch2data = ch2data-ch2data[0]
        osc.write('WFSU SP, 1,NP, 0, FP, 0')
        time.sleep(.1)
        save('Comunications\\Oscilliscope\\Input\\CH2.npy',ch2data)
        length = len(ch2data)
    if ch3:
        voltscale = float(osc.query(':CHAN3:SCAL?'))
        voltoffset = float(osc.query(':CHAN3:OFFS?'))
        ch3data = np.array(osc.query_binary_values('C3:WF? DAT2',datatype='i',is_big_endian=True))
        ch3data = (ch3data-128) * voltscale / 500 - voltoffset
        if NORMALIZE:
            ch3data = ch3data-ch3data[0]
        osc.write('WFSU SP, 1,NP, 0, FP, 0')
        time.sleep(.1)
        save('Comunications\\Oscilliscope\\Input\\CH3.npy',ch3data)
        length = len(ch3data)
    if ch4:
        voltscale = float(osc.query(':CHAN4:SCAL?'))
        voltoffset = float(osc.query(':CHAN4:OFFS?'))
        print('channel4 offset:',voltoffset)
        print('channel4 voltscale:',voltscale)
        osc.write('WFSU SP, 1,NP, 0, FP, 0')
        time.sleep(.1)
        ch4data = np.array(osc.query_binary_values('C4:WF? DAT2',datatype='i',is_big_endian=True))
        ch4data = (ch4data-128) * voltscale / 500 - voltoffset
        if NORMALIZE:
            ch4data = ch4data-ch4data[0]
        save('Comunications\\Oscilliscope\\Input\\CH4.npy',ch4data)
        length = len(ch4data)

    # Save this as meta data
    f = open('Comunications/Oscilliscope/Input/NameToSaveUnder.txt','r')
    name_to_save_under = f.readline().replace('\n','')
    f.close()
    try:
        os.mkdir(('Output/'+name_to_save_under))
    except:
        random = 1 + 1
    # Change the folder to the appropriate location
    name_to_save_under = name_to_save_under + "/Osc/"
    try:
        os.mkdir(('Output/'+name_to_save_under))
    except:
        random = 1 + 1
    if LP:
        quick_read = open('Comunications/Oscilliscope/Input/information.txt','r')

        name_to_save_under = name_to_save_under+quick_read.readline().replace('\n','')
        quick_read.close()
        try:
            os.mkdir(('Output/'+name_to_save_under))
        except:
            random = 1 + 1
    # After this process name_to_save_under will output to the following Output/ExpName/ExpDetails/LPRunDeats
    internalsavename = name_to_save_under.replace('Output/','')
    internalsavename = internalsavename.replace('/','') + '.csv'
    print(internalsavename)
    # Set up the save name inside the usb
    print("Setting File Name: ")
    # print(osc.query(':FLNM? TYPE, ALL'))
    osc.write(':SAVE:CSV \"U-disk0/'+internalsavename+'\",ALL,ON')
    print("Waiting")
    # osc.write(('FLNM TYPE,ALL, FILE,\' '+internalsavename+'\''))
    # time.sleep(60)


    # # res = osc.query('FiLeNaMe? TYPE, ALL')
    # # print(res)
    #
    # # Save the file
    # # osc.write('CSV_SAVE, SAVE, ON')
    # osc.write('STore_SeTup ALL_DISPLAYED, UDSK')
    # osc.write('STO ALL_DISPLAYED, UDSK')
    # time.sleep(.1)

    f = open(('Output/'+name_to_save_under+'/timedata.txt'), 'w')
    # Getting the timescale of the scope
    timescale = float(osc.query('TIME_DIV?').replace('S\n',''))
    f.write(('Time Scale:'+str(timescale)+'\n'))
    # Getting the time offset of the scpe
    timeoffset = float(osc.query(':TIMebase:DELay?'))
    f.write(('Time Offset:'+str(timeoffset)+'\n'))
    # Getting the sample rate of the scope( Don't know how this should factor
    #                                       in to the time axis yet but it should)
    sample_interval = 1/float(osc.query('SARA?').replace('SARA ','').replace('Sa/s\n',''))
    f.write(('Sample Rate:'+str(sample_interval)+'\n'))
    # Getting the sample number of the scope
    sample_number = float(osc.query('SANU?').replace('SANU ','').replace('pts\n',''))
    f.write(('Sample Number:'+str(sample_number)+'\n'))



    # Time frame
    # Don't include time offset because it could be a whole scale different than the time scale
    # which will just make for messy data

    # Assuming 10 Divisions and splitting it in half evenly
    lower_time_bound =  -5*timescale + timeoffset # 0 - timeoffset  #0  #timescale #- timeoffset #-timeoffset#-66*timescale + timeoffset # 10**-6
    # A time scale is a div and its like im drawing 4 divs
    upper_time_bound = 5*timescale + timeoffset#timeoffset + 6 * timescale#4*timescale #- timeoffset#133*timescale - timeoffset # 10**-6
    # Write down and save whether the timescale is in nano seconds or in micro seconds
    f.write((str(lower_time_bound)+'\n'))
    f.write((str(upper_time_bound)+'\n'))
    f.close()
    f = open('Comunications/Oscilliscope/Output/SaveDataStatus.txt','w')
    f.write('DONE')
    f.close()
    f = open('Comunications/Oscilliscope/Input/timeDescription.txt','w')
    if timescale < 10**-6:
        f.write('Time(ns)')
    else:
        f.write('Time(us)')
    f.close()
    x_axis = np.linspace(lower_time_bound, upper_time_bound ,num=length)
    data_start = 0
    num_points = length

    # Was doing some researrch and this seems to be standard for creating time axis
    # x_axis = np.linspace(timeoffset, timeoffset + timescale * (num_points - data_start), num_points)
    print(x_axis)
    save('Comunications\\Oscilliscope\\Input\\time.npy',x_axis)

    # Start a subproccess to deal with the hardcore work
    # This is currently bugged maybe because i am not sure if the bitstream
    # decoding worked from channels 1-4. If somone can fix this they can get rid of
    # line 157 because the program will save the data on the internal folder of the
    # computer. This will give a better run time but if thats not a problem just
    # stick with the oscilliscope auto save because it is definetly more reliable
    
    # subprocess.Popen(["python","Code\Oscilliscope\SaveData.py"])

###############################################################################
# Helper function to open files
# Stores it as a list of lines
###############################################################################
def file_read(fname):
    content_array = []
    with open(fname) as f:
        #Content_list is the list that contains the read lines.
        for line in f:
            content_array.append(line)
        return content_array

###############################################################################
# Start of program
# Setting up the connection with the oscilliscope using pyvisa
###############################################################################


# Figure out which channels are on and off and save it so
# We are no longer default assuming we use channels 1 and 4
if 'OFF' in osc.query("SELect:CH1?"):
    ch1 = False
else:
    ch1 = True
if 'OFF' in osc.query("SELect:CH2?"):
    ch2 = False
else:
    ch2 = True
if 'OFF' in osc.query("SELect:CH3?"):
    ch3 = False
else:
    ch3 = True
if 'OFF' in osc.query("SELect:CH4?"):
    ch4 = False
else:
    ch4 = True
f = open('Comunications/Oscilliscope/Input/config.txt','w')
if ch1:
    f.write("CH1")
if ch2:
    f.write("CH2")
if ch3:
    f.write("CH3")
if ch4:
    f.write("CH4")
f.close()
it = 0
###############################################################################
# Repeatidly reading commands from the command queue for what to do with the
# Oscilliscope and also updating the Screen.py with a new image of the Screen
###############################################################################
while True:# Repeatidly get readings from
    it = it + 1
    # Read for a input command
    lines = file_read('Comunications\Oscilliscope\Input\commands.txt')
    os.remove('Comunications\Oscilliscope\Input\commands.txt')
    f = open('Comunications\Oscilliscope\Input\commands.txt','w')
    f.close()
    for line in lines:
        print('Doing command ',line,' right now ')
        # Skip comments
        if '#' in line: #line.contains('#'):
            line = inp.readline()
            continue
        # Commands to set the scales and offsets
        if 'TIMESCALE,' in line:
            timescale = line.replace('TIMESCALE,','').replace('\n','')
            print(timescale)
            osc.write(('TIME_DIV '+timescale))
        if 'TIMEOFFSET,' in line:
            timeoffset = line.replace('TIMEOFFSET,','').replace('\n','')
            osc.write((':TIMebase:DELay '+timeoffset))

        if ch1 and 'CH1SCALE,' in line:
            ch1scale = line.replace('CH1SCALE,','').replace('\n','')
            osc.write((':CHAN1:SCAL '+ch1scale))
        if ch1 and 'CH1OFFSET,' in line:
            ch1offset = line.replace('CH1OFFSET,','').replace('\n','')
            print(ch1offset)
            osc.write((':CHAN1:OFFS '+ch1offset))

        if ch2 and 'CH2SCALE,' in line:
            ch2scale = line.replace('CH2SCALE,','').replace('\n','')
            osc.write((':CHAN2:SCAL '+ch2scale))
        if ch2 and 'CH2OFFSET,' in line:
            ch2offset = line.replace('CH2OFFSET,','').replace('\n','')
            osc.write((':CHAN2:OFFS '+ch2offset))

        if ch3 and 'CH3SCALE,' in line:
            ch3scale = line.replace('CH3SCALE,','').replace('\n','')
            osc.write((':CHAN3:SCAL '+ch3scale))
        if ch3 and 'CH3OFFSET,' in line:
            ch3offset = line.replace('CH3OFFSET,','').replace('\n','')
            osc.write((':CHAN3:OFFS '+ch3offset))

        if ch4 and 'CH4SCALE,' in line:
            ch4scale = line.replace('CH4SCALE,','').replace('\n','')
            osc.write((':CHAN4:SCAL '+ch4scale))
        if ch4 and 'CH4OFFSET,' in line:
            ch4offset = line.replace('CH4OFFSET,','').replace('\n','')
            osc.write((':CHAN4:OFFS '+ch4offset))


        # Command to save the waveform data for analysis
        if 'SAVEWAVEFORM' in line:
            if "LP" in line:
                # Running Save by LP rules want to change name to save under to include it
                # V = line.split(",")[1]
                # f = open('Comunications/Oscilliscope/Input/NameToSaveUnder.txt','r')
                # name_to_save_under = f.readline().replace('\n','')
                # # Some cleaning just incase
                # try:
                #     name_to_save_under = name_to_save_under[0:name_to_save_under.index('-')]
                # except:
                #     throwaway = 1 + 1
                # # Some expanding
                # name_to_save_under = name_to_save_under + '-' + str(V)
                # f.close()
                # f = open('Comunications/Oscilliscope/Input/NameToSaveUnder.txt','w')
                # f.write(name_to_save_under)
                # f.close()

                saveWaveform(osc,True)
            else:
                saveWaveform(osc)
            continue
        # Backup command
        if "KILL" in line:
            f = open('Comunications\Timer\Input\commands.txt', 'w')
            f.write('KILL')
            f.close()
            exit(0)
        # Commands to turn channels on and off
        if "CH1ON" in line:
            ch1 = True
            osc.write("SELect:CH1 ON")
        if "CH1OFF" in line:
            ch1 = False
            osc.write("SELect:CH1 OFF")

        if "CH2ON" in line:
            ch2 = True
            osc.write("SELect:CH2 ON")
        if "CH2OFF" in line:
            ch2 = False
            osc.write("SELect:CH2 OFF")

        if "CH3ON" in line:
            ch3 = True
            osc.write("SELect:CH3 ON")
        if "CH3OFF" in line:
            ch3 = False
            osc.write("SELect:CH3 OFF")

        if "CH4ON" in line:
            ch4 = True
            osc.write("SELect:CH4 ON")
        if "CH4OFF" in line:
            ch4 = False
            osc.write("SELect:CH4 OFF")

    # Storing metadata about channels that are on and off
    f = open('Comunications/Oscilliscope/Input/config.txt','w')
    if ch1:
        f.write("CH1")
    if ch2:
        f.write("CH2")
    if ch3:
        f.write("CH3")
    if ch4:
        f.write("CH4")
    f.close()


    # Dumping the screen
    osc.write("SCDP")
    time.sleep(.05)
    result_str = osc.read_raw()
    f = open('Comunications\Oscilliscope\Output\screen.png','wb')
    f.write(result_str)
    f.flush()
    f.close()

    # Gathering the settings for voltage offsets nad scales
    ch1voltscale = 'OFF'
    ch1voltoffset = 'OFF'
    ch2voltscale = 'OFF'
    ch2voltoffset = 'OFF'
    ch3voltscale = 'OFF'
    ch3voltoffset = 'OFF'
    ch4voltscale = 'OFF'
    ch4voltoffset = 'OFF'
    timescale = float(osc.query('TIME_DIV?').replace('S\n',''))
    timeoffset = float(osc.query(':TIMebase:DELay?'))

    if ch1:
        ch1voltscale = float(osc.query(':CHAN1:SCAL?'))
        ch1voltoffset = float(osc.query(':CHAN1:OFFS?'))

    if ch2:
        ch2voltscale = float(osc.query(':CHAN2:SCAL?'))
        ch2voltoffset = float(osc.query(':CHAN2:OFFS?'))

    if ch3:
        ch3voltscale = float(osc.query(':CHAN3:SCAL?'))
        ch3voltoffset = float(osc.query(':CHAN3:OFFS?'))

    if ch4:
        ch4voltscale = float(osc.query(':CHAN4:SCAL?'))
        ch4voltoffset = float(osc.query(':CHAN4:OFFS?'))


    # Writing all the volt offsets and volt scales
    f = open('Comunications/Oscilliscope/Input/Settings.csv','w')
    f.write('Channel,Scale,Offset\n')
    f.write(('Ch1,'+str(ch1voltscale)+','+str(ch1voltoffset)+'\n'))
    f.write(('Ch2,'+str(ch2voltscale)+','+str(ch2voltoffset)+'\n'))
    f.write(('Ch3,'+str(ch3voltscale)+','+str(ch3voltoffset)+'\n'))
    f.write(('Ch4,'+str(ch4voltscale)+','+str(ch4voltoffset)+'\n'))
    f.write(('Time,'+str(timescale)+','+str(timeoffset)))
    f.close()

################################################################################
# End of Program
# Old Maybe Reusable Code Segments
# To be deleted upon completion of this program
################################################################################
# # Test code trying to get all the wavepoints instead of the 1/4 that I
# # am getting right now
# osc.write(':WAV:POIN:MODE ASCII') # BYTE')
# osc.write(':WAV:DATA? CHAN1')
# # osc.write(':WAV:SOUR C1')
# # osc.write(':WAV:DATA?')
# time.sleep(.5)
# unbuffered_data = osc.read_raw().encode('ascii')
# print(unbuffered_data)
# #print(unbuffered_data)
# rawdata = np.frombuffer(unbuffered_data, np.uint8)#, # 'B')[12:-1]
# print(rawdata)
# #rawdata = (rawdata - 121.1) * 10 * voltscale / 256 - voltoffset #(rawdata - 121.1) * 10 * voltscale / 256 - voltoffset
# rawdata = (rawdata-128) * voltscale / 500 - voltoffset
# print(rawdata)
# #rawdata = np.array(osc.query(':WAV:DATA? CHAN1'))#query_binary_values(':WAV:DATA? CHAN1'))#,datatype='i',is_big_endian=True)
#
# #print(rawdata)
# #print(np.size(rawdata))
# save('Comunications/Oscilliscope/Input/CH1P2.npy',rawdata)
# length2 = len(rawdata)
#
#
# # ch1data = (rawdata - 121.1) * 10 * voltscale / 256 - voltoffset
# # print(ch1data)
# # ch1data = rawdata
#
# ch1data = (ch1data - 121.1) * 10 * voltscale / 256 - voltoffset
# print(ch1data)
# ch1data = ch1data - voltoffset
# # print(ch1data)
# osc.write('WaveForm_SetUp SP, 0, NP, 0, FP, 0')
# time.sleep(.5)
# mode = osc.query('WAVEFORM_SETUP?')
# print(mode)
# time.sleep(.1)
# Configure the channel settings
# osc.write('WFSU SP, 1, NP, 0, FP, 0')
# time.sleep(0.1)
#
# # Initialize variables
# ch1_data = np.array([])
# chunk_size = 1000  # Adjust chunk size as needed
#
# # Retrieve waveform data in chunks
# for start_index in range(0, num_points, chunk_size):
#     query_command = f'C1:WF? DAT2, {start_index}, {chunk_size}'
#     chunk = np.array(osc.query_binary_values(query_command, datatype='i', is_big_endian=True))
#     ch1_data = np.concatenate((ch1_data, chunk))
