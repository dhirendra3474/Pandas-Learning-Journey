while True:
 sec1=int(input("Enter the security code: "))
 if sec1==5566:
     print("Correct security code ")
 else:
     print("Wrong security code ")
     break
 depart=input("Enter the department: ")
 if depart=="Data":
     print("Access Granted ")
 else:
     print("Access Denied ")
     break
 access_level=float(input("Enter the access level : "))
 if access_level>=5:
     print("Access Granted: You can enter in the meeting room ") 
 else:
     print("Insufficient Access Level: You cannot enter in the meeting room ")
