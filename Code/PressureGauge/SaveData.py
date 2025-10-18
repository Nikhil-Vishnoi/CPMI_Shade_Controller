###############################################################################
# Save the Data of the Pressure Gauge in csv form for post run analysis
###############################################################################
import numpy as np
from numpy import load
import matplotlib.pyplot as plt
import os
###############################################################################
# Constants for Operation
###############################################################################
# Where the PressureGauge will dump data to
doname = "Comunications/PressureGauge/Output/"
# Where the PressureGuage will recieve commands from other threads
diname = "Comunications/PressureGauge/Input/"

print("Trying to save")

f = open('Comunications/PressureGauge/Input/NameToSaveUnder.txt','r')
name_to_save_under = f.readline().replace('\n','')
f.close()
# Where everything gets dumped
bigoutputdir = 'Output/'+name_to_save_under
try:
    os.mkdir(bigoutputdir)
except:
    i = 1 + 1
outputdir = bigoutputdir + '/PGuage'
try:
    os.mkdir(outputdir)
except:
    i = 1 + 1

###############################################################################
# Get the x and y and then save it in a csv file
###############################################################################
x = load(diname + 'x.npy')
y = load(diname + 'y.npy')


plt.plot(x,y)
plt.xlabel("Seconds(s)")
plt.ylabel("Pressure (mtorr)")
plt.title("EBERA Pressure Guage Data")
plt.savefig(outputdir+'/screen.png')
plt.close()

fw = open(outputdir+'/pguage.csv','w')
i = 0
while i < np.size(x):
    fw.write(str(x[i]))
    fw.write(",")
    fw.write(str(y[i]))
    fw.write("\n")
    i = i + 1
fw.close()
print("Completed Saving\n")
