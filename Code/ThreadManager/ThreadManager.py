# Where the Program starts
# Uses subproccesses to start up different instrument controllers concurrently
# and manages them
#

###############################################################################
# Importing Packages
###############################################################################

# subproccess managment Software
import subprocess

# Time Managing Software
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

###############################################################################
# Start of the program
###############################################################################
# Run the first proccess that collects the name of the expirement that is being
# run

subprocess.run(["python","Code/UserInput/UserInput.py"])

commands = file_read('Comunications\ThreadManager\Input\commands.txt')
f = open('Comunications\ThreadManager\Input\commands.txt','w')
f.close()
# Scope
oscilliscope = None
timer = None
o_screen = None
p_screen = None
guage = None
mfc = None
m_screen = None
pb_screen = None
probe_bias = None
for command in commands:
    print(command)
    if ("RUNOSC" in command):
        # Starts a thread for the Oscilliscope Pyivsa Controller
        oscilliscope = subprocess.Popen(["python","Code/Oscilliscope/OscilliscopeData.py"])
        # Give it some time to produce data for Code/Oscilliscope/Screen.py
        time.sleep(.1)
        # Start a thread to run the screen view for the Oscilliscope Controller
        o_screen = subprocess.Popen(["python", "Code/Oscilliscope/Screen.py"])
    if ('RUNTIMER' in command):
        # Start a thread for running the Timer
        timer = subprocess.Popen(["python","Code/Timer/timer.py"])
    if ('RUNGAUGE' in command):
        # Starts a thread for the Pressure Guage RS232 Controller
        guage = subprocess.Popen(["python","Code/PressureGauge/PressureGauge.py"])
        # Starts a thread to run the screen view for the Pressure Guage Controller
        p_screen = subprocess.Popen(["python", "Code/PressureGauge/Screen.py"])

    if ('RUNLP' in command):
        # Probe bias
        probe_bias = subprocess.Popen(["python","Code/ProbeBias/VoltageControl.py"])
        # Probe bias screen
        pb_screen = subprocess.Popen(["python","Code/ProbeBias/screen.py"])
    if ('RUNMFC' in command):
        subprocess.run(["python","Code/MFC/UserInput.py"])
        mfc = subprocess.Popen(["python","Code/MFC/mfccontrol.py"])
        # Give it some time to produce data for Code/Oscilliscope/Screen.py
        time.sleep(.1)
        # Start a thread to run the screen view for the Oscilliscope Controller
        m_screen = subprocess.Popen(["python", "Code/MFC/Screen.py"])




# Repeatidly Reading Commands from a textfile to know when to shut of the
# threads
while True:
    commands = file_read('Comunications\ThreadManager\Input\commands.txt')
    commands2 = file_read('Comunications\ThreadManager\Input\commandsfrommfc.txt')
    for command in commands2:
        commands.append(command)
    f = open('Comunications\ThreadManager\Input\commands.txt','w')
    f.close()
    f = open('Comunications\ThreadManager\Input\commandsfrommfc.txt','w')
    f.close()
    # Satisfy each command
    for command in commands:
        print(command)
        if "REBOOTMFC" in command:
            subprocess.Popen.kill(mfc)
            subprocess.Popen.kill(m_screen)
            time.sleep(1)
            mfc = subprocess.Popen(["python","Code/MFC/mfccontrol.py"])
            m_screen = subprocess.Popen(["python", "Code/MFC/Screen.py"])

        if "KILL" in command:
            # Kill all the subprocesses and exit the program
            if timer != None:
                subprocess.Popen.kill(timer)
            if o_screen != None:
                subprocess.Popen.kill(o_screen)
            if p_screen != None:
                subprocess.Popen.kill(p_screen)
            if gauge != None:
                subprocess.Popen.kill(guage)
            if oscilliscope != None:
                subprocess.Popen.kill(oscilliscope)
            if mfc != None:
                subprocess.Popen.kill(mfc)
            if m_screen != None:
                subprocess.Popen.kill(m_screen)
            if probe_bias != None:
                probe_bias.Popen.kill(probe_bias)
            if pb_screen != None:
                pb_screen.Popen.kill(pb_screen)
            exit(0)
