The main design of this controller uses a multi thread controller to 
run different instrument controllers together. Each instrument has two 
files typically: a screen file for user interaction and a file that comunicates 
to the instrument either with pyvisa or a COM port connection. 
For most bugs you will wnat to go to the COM port connection file and 
trace where it is happening. 

Final product is inside of the Product Folder included with a 
application created using PyInstaller 

Threaded programs communicate to each other via the commmunications folder 
IMPORTANT to not interfere with this folder because it will break the 
entire software 

Dependencies 
There are a bunch just make sure you py -m pip install anything that 
is missing. Make sure tkinkter is installed or you probably wont get to see any 
errors. Should run on any version Python3 or above 

Documentation for most files is there and detailed so follow it along 


Porting to another computer 
Make sure all the ip addresses are correct for each device 
To check ip addresses when connected to ethernet check the ip address with 
arp -a 
ipconfig /all 
