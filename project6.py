# ################  WORD COUNTER ANALYZER  #################### 2
p=input("enter a paragraph:") 
count = 0
for i in p:
      count +=1
print("Number of characters:", count)

vowel_count = 0

for i in p:
   if i in "aeiou":
         vowel_count+=1
         print("number of vowels:",vowel_count)