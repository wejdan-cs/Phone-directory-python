def search_by_number():
    PhoneNumber= input("Enter the phone number: ")
    
    if len(PhoneNumber) == 10 and PhoneNumber.isdigit():
        if PhoneNumber in TelePhoneDirectory:
            print("The name is: ", TelePhoneDirectory[PhoneNumber])
        else:
            print("Sorry, the number is not found")
    else:
        print("This is invalid number")

def search_by_name():
     PhoneName= input("Enter the phone name: ")
     found= False
     for number, name in TelePhoneDirectory.items():
        if PhoneName == name:
            print("The number is: ", number)
            found= True
            break
     if not found:
        print("Sorry, the name is not found")

def add_user():
     NewName= input("Enter The name: ")
     NewNumber= input("Enter The number: ")
     if len(NewNumber)== 10 and NewNumber.isdigit():
        if NewNumber in TelePhoneDirectory:
            confirm=input("This number is already exists. Do you want to replace the name? (yes/no): ")
            if confirm.lower() == "yes":
                 TelePhoneDirectory[NewNumber]= NewName
                 print("The name has been updated")
            else:
                print("Operation cancelled.")
        else:
            TelePhoneDirectory[NewNumber]= NewName
            print("The user has been added.")
       
     else:
        print("This is invalid number")


TelePhoneDirectory={'1111111111':'Amal' , 
                    '2222222222':'Mohammed' ,
                    '3333333333' : 'Khadijah' ,
                    '4444444444' : 'Abdullah'  , 
                    '5555555555' : 'Rawan' ,
                    '6666666666' : 'Faisal' ,
                    '7777777777' : 'Layla'}
while True:
    print("Please choose the desired operation: \n 1- Search for a user by number \n 2- Search for a user by name \n 3- Add a new user \n 4- Exit the program ")
    ServiceNumber= int( input("Please select the service number you want: ") )

    if ServiceNumber == 1 :
        search_by_number()
    elif ServiceNumber == 2:
        search_by_name()

    elif ServiceNumber == 3 :
        add_user()
    elif ServiceNumber == 4:
       print("Happy to help you")
       break
    else:
       print("The wrong input, Please Try again")