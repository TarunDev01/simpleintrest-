import sys
if  len(sys.argv)!=4:
    print ("usage: python Simpleinterest.py<principal><rate><times>")
    sys.exit(1)
else:
     principal = float (sys.argv[1])
     rate = float (sys.argv[2])
     time=float (sys.argv[3])
     
if   principal <=0:
     print ("principal amoun amount must be greater than.")
elif rate <=0:
     print ("Time must be greater than 0:")
elif time <=0:
     print ("time must be greater than o:")
else:
     Simpleinterest = (principal * rate * time)/100
     print("The simple intrest is::simpleintrest")
     