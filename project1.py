# ##################   NUMBER GUESSING GAME  ################### 1
number=20
attempts=0
while True:
     guess=int(input("enter a number:"))
     attempts+=1
     if(guess==number):
         print("correct!")
         print("you guess right")
         print("Number of attempts:", attempts)
         break
     else:
         print("try again")
        
     if(guess>number):
         print("too high")
     else:
         print("too low!")
       
       


                    
               


        
## expense tracker         
####   CONTACT BOOK   #######  5 -->add, search, update, delete contact,stored dictionary, uses sets to detect duplicate number
######  STUDENT RESULT ANALYSIS   #####  6-->store student name and marks in a dictionary .uses sets to detect duplicate number
####### SHOPPING CART SYSTEM  ######  7-->add/remove item(list)track unique categories sets store item proces pairs(dictionary),compute total bill
# ######  WORD FREQUENCT COUNTER  ######    8--> read a passage counts how often each word appears using a dictionary display top 5 most frquent words using store()+comprehensions

