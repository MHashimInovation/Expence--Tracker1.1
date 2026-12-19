import os
from cryptography.fernet import Fernet
from pathlib import Path



# --------------------------------------------
class Register:
    
    def __init__(self,Name,Age,Email,Password):
        self.__Name=Name
        self.__Age=Age
        self.__Email=Email
        self.__Password=Password

        
    def Store(self):
        # ---------------
        Database="Cridantional"
        Key="Key_Data"
       # ----------------------------------
        try:
            Data_File=self.__Email+".txt"
            if not os.path.exists(Database):
                os.mkdir(Database)
            else:
                pass
            # ----------------------------------------
    
            
            
            Convert=str([self.__Name,self.__Age,self.__Email,self.__Password])
            Encode=Convert.encode()
            # ------------------------------------------------
            Gen_Key=Fernet.generate_key()
            key=Fernet(Gen_Key)
            if not os.path.exists(Key):
              os.mkdir(Key)
            else:
                pass
            NOKF=self.__Email+".key"
            with open (os.path.join(Key,NOKF),"wb") as w:
                w.write(Gen_Key)
            # ---------------------------------------------------------     
            Encrypt=key.encrypt(Encode)
            with open(os.path.join(Database,Data_File),"wb")as write:
               write.write(Encrypt) 
            # -------------------------------------------------------------   
        except (FileExistsError,ValueError,AttributeError,EncodingWarning,UnicodeEncodeError) as error:
           print(error)
    def Making_Directory(self):
        try:
            Directory="Database"
            Filename=self.__Email
            check=os.path.exists(Filename) 
            check_dic=os.path.exists(Directory)
            if check_dic == False:
                os.mkdir(Directory)   
            
                
            if check == False:
                UDM=os.path.join(Directory,Filename)
                os.mkdir(UDM)
                  
        except (FileExistsError,FileNotFoundError,TypeError,UnboundLocalError,EncodingWarning) as all:
            print(all)        
        
def Run():
#   ---------------------------------------------------------------------   
   
    # ---------------------------------------------------------------------
    Name=input("Enter Fullname:-").capitalize().strip()
    # -----------------------------------------------------
    
    while True:
        try:
         Age=int(input("Enter Age:-"))
         if Age <100 and Age >10 :
            break
        except (ValueError,TypeError) as error:
            print(error) 
  
    while True:    
        
        Email=input("Enter Email Address(example@gmail.com):-")
        if  Email.endswith("@gmail.com"):
             break
    while True:    

        Password=input("Enter Password (8 Character Must):-").strip()
        if len(Password) >=8 :
             break 
    

    # ----------------------------------------------------------   
    Entry=Register(Name,Age,Email,Password)
    Entry.Store()
    Entry.Making_Directory()
  