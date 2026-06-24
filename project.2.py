## expense tracker         
####   CONTACT BOOK   #######  5 -->add, search, update, delete contact,stored in  dictionary, uses sets to detect duplicate number
######  STUDENT RESULT ANALYSIS   #####  6-->store student name and marks in a dictionary .uses sets to detect duplicate number
####### SHOPPING CART SYSTEM  ######  7-->add/remove item(list)track unique categories sets store item proces pairs(dictionary),compute total bill
# ######  WORD FREQUENCT COUNTER  ######    8--> read a passage counts how often each word appears using a dictionary display top 5 most frquent words using store()+comprehensions
#######6

########################## word frequency counter  ##################################
        
a = input("Enter a paragraph: ")

freq = {}

for word in a.split():
    freq[word] = freq.get(word, 0) + 1

freq = {w: c for w, c in freq.items()}  

print("Top 5 frequent words:")

for i in range(5):
    if len(freq) == 0:
        break

    max_word = ""
    max_count = 0

    for word in freq:
        if freq[word] > max_count:
            max_count = freq[word]
            max_word = word

    print(max_word, ":", max_count)
    del freq[max_word]
