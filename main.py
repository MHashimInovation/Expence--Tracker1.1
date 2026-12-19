import pyfiglet
from termcolor import colored

def Menu():
    Banner=colored(pyfiglet.figlet_format("WELCOME TO SMART EXPENSE TRACKER"), "green",attrs=["bold"])
    print(Banner)
    while True:
     print(1,"Login--")
     print(2,"Rigester--")
     try:
      inpuT=int(input("Enter Choice By Number:-"))
      if inpuT == 1:
        
        import Login
        point=True
        Checking=Login.INPUT(point)
        if Checking:
          while True:
           print(1,"Add Expense")
           print(2,"View Data")
           print(3,"Update Data")
           print(4,"Go back")
           print(5,"Exit")
           choice=int(input("Enter Choice by number:-"))
           if choice == 1:
            import Add_Expnence
            Add_Expnence.initpoint()
           elif choice ==2:
             import Viwe_Data
             Viwe_Data.Access()
             
        else:
          print("Invalid...")   

        CHOSE=input("WANT TO CONTINUE PRESS ENTER........")
      elif inpuT == 2:
        import Rigester
        Rigester.Run()
      else:
        print("Invalid Input...")        
     except (ValueError,TypeError,AttributeError)as error:
       print(error)    


Menu()
