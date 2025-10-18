from alicat import FlowController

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

# Clear Old Commands
f = open('Comunications/MFC/Input/usrcommands.txt','w')
f.close()
try:
    # Controller Dictionary is the best way to shell them
    Controllers = {}
    DecryptionKey = {('Ar','A'), ('Ni','B')}
    # Figure out which communications to open up
    configurations = file_read('Comunications/MFC/Input/Using.txt')
    for line in configurations:
        print(line)
        if "MFC_LABELED:A" in line:
            Controllers['A'] = FlowController('COM3','A')
            print(Controllers['A'])
            Controllers['A'].set_gas('Ar')
            print(Controllers['A'])

            # Controllers['A'].set_flow_rate(0)
        if "MFC_LABELED:B" in line:
            Controllers['B'] = FlowController('COM3','C')
            print(Controllers['B'])

            Controllers['B'].set_gas('N2')
            print(Controllers['B'])



            # Controllers['B'].set_flow_rate(0)

    print(Controllers)
    def getStatus(Controllers):
        output = []
        for set in Controllers:
            output.append(Controllers[set].get())
        return output

    while True:
        statuses = getStatus(Controllers)
        # Dump the output into a textfile for now
        f = open('Comunications/MFC/Output/status.txt','w')
        for status in statuses:

            f.write(str(status))
            f.write("\n")
        f.close()

        # Constantly Read from usrcommands and do them
        commands = file_read('Comunications/MFC/Input/usrcommands.txt')
        for command in commands:
            if "exit" in command:
                exit(0)

            controller = command[0:command.index(',')]
            flowrate = float(command[command.index(',')+1:])
            # Do the Command
            if 'Ar' in controller or 'A' in controller:
                if flowrate < 1000:
                    Controllers['A'].set_flow_rate(flowrate)
                else:
                    print("Setting Flow Rate To: ",flowrate," dont want to risk breaking MFC not doing command.")

            if 'Ni' in controller or 'B' in controller:
                if flowrate < 100:
                    Controllers['B'].set_flow_rate(flowrate)
                else:
                    print("Setting Flow Rate To: ",flowrate," dont want to risk breaking MFC not doing command.")
        time.sleep(.1)
except Exception as inst:
    print("*************************")
    print("Error From mfccontrol.py")
    print(type(inst))
    print(inst)
    print("Resolution: Trying to reboot the connection")
    f = open('Comunications/ThreadManager/Input/commandsfrommfc.txt','w')
    f.write('REBOOTMFC\n')
    f.close()
    print("*************************")
