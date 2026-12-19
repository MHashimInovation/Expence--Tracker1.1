import json
import os
import pyfiglet
from termcolor import colored
import Login



class Adding_Expense:

    def __init__(self):
       pass
    def Store_Data(self):
        try:
            check_point=True
            log=Login.INPUT(check_point)
            
            if log:
               with open("OTM.txt","r") as r:
                  Database=r.read()
                  Large_Data="Database"
                  if os.path.exists(Large_Data):
                    combine_Data= Large_Data+"/"+Database
                     
            else:
               return False      
            search=os.path.exists(combine_Data)
         
           
        except  (FileExistsError,AttributeError,TypeError,EncodingWarning) as error:
           print(error) 
        if search == True:
          try:
            filename=input("Enter Day and Date:-")+".json"
            try:
               
               Data={"BreakFast":[int(input("Enter Breakfast-Amount(Must Integer Value):-")),input("Enter Description:-")],
                      "Lunch":[int(input("Enter Lunch-Amount(Must Integer Value):-")),input("Enter Description:-")],
                      "Dinner":[int(input("Enter Dinner-Amount(Must Integer Value):-")),input("Enter Description:-")],
                      "Investment":[int(input("Enter Investment-Amount(Must Integer Value):-")),input("Enter Description:-")],
                      "Sopping/Outing":[int(input("Enter Shopping/Outing-Amount(Must Integer Value):-")),input("Enter Description:-")],
                      "Total":0
                      }
               total=0
               for Inner in Data.values():
                  if isinstance(Inner,list):
                     for last in Inner:
                        if isinstance(last,int):
                           total+=last
                          
               Data.update({"Total":total})          

                                                                                                                                                                                                                
            except (ValueError,TypeError,AttributeError,ValueError,KeyError,UnboundLocalError) as error:
                print(error) 
    
            with open(os.path.join(combine_Data,filename),"w") as write:
              json.dump(Data,write,indent=3)  
          except (FileNotFoundError,TypeError,ValueError) as eror:
           print(eror)  
        else:
           print("Invalid Try again")          

        
        
    
def initpoint():
    banner=colored(pyfiglet.figlet_format("Add Expense"), "green")
    print(banner)
    OBJECT=Adding_Expense()
    OBJECT.Store_Data()

  

        
