#imports string for the string. functions very usefull this entire project is done with knowledge till OOP
import string
def Password_Checker(Password):
    #score system for rating the password 
    score = 0
    # goes through all the diff characters upper or lower and keeps em false for now 
    has_upper = False
    has_lower = False
    has_digit = False
    has_punctuation = False
    #basic stuff checks the len to meet requirements
    if len(Password) < 8:
        print("too short")
        return
    #checks for the upper lower digits and special characters and gives a score by the end of it
    for i in Password:
        if i in string.ascii_uppercase:
            has_upper = True
        if i in string.ascii_lowercase:
            has_lower = True
        if i in string.digits:
            has_digit = True
        if i in string.punctuation:
            has_punctuation = True
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_punctuation:
        score += 1
    if score == 4:
        print("your password is very strong")
    elif score == 3:
        print("your password is fairly strong")
    elif score == 2:
        print("your password needs improvement")
    elif score == 1:
        print("your password is really weak")

    print("Score:",score)
Password = input("please enter your chosen password...the password has to have atleast 8 characters:",)
Password_Checker(Password)





    




    
        
            

    
