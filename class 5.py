
a = { "name": "tahreem" , 
      "agpae" : "19" ,
      "city" : "karachi"     
     }

print (a)

a.update ( {"hobby" : "badminton"})

print (a)

a. pop ("hobby")

print (a)

a.get ("course" , "AI")
print (a)

print(a.get ("course" ,"invalid data"))



marks = 69


#login
marks = int (input ( "enter your value"))

if (marks >= 50) : 
    print ("pass")
else :  
    print("fail")

email = "tahreemfati@gmail.com" 

password = "loveyourself"


user_email = input ("enter your e mail ")

user_password = input ("enter your password")

if email == user_email and password == user_password :

   print ("access your account")

else : 

 print ("user not found")






