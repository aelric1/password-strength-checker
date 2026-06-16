
import string

uniqe=True 
password=input(" - Inter your password  : ")


if len( password) <8 :
    print("The password consists less then 8 digits.")
else:

    has_digits=any( char0 in string.digits for char0 in password)
    has_special= any( char1 in string.punctuation for char1 in password)
    has_upper=any( char2 in string.ascii_uppercase for char2 in password)

    commons=open("10k-most-common.txt","r")
    common = {line.strip().lower() for line in commons}

    if password in common :
        uniqe= False
    else:
        uniqe=True
    if  has_upper and has_digits and has_special and uniqe :
        print("You password are STRONG!")
    elif( uniqe and has_special) or ( has_digits and uniqe)  or (has_upper and uniqe) :
        print ("Your password are GOOD!")
    else :
        print("Your password are WEAK !")
