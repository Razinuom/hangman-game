import random

theWords = list()
file = open("dictionary.txt")
for line in file:
    line = line.rstrip()

print( "1. Easy" ) 
print ( "2. Medium" ) 
print ( "3. Hard" ) 
difficulty = input ( "Enter difficulty level 1, 2 or 3: " )

if ( len (line) >= 10 and difficulty == "1" ): 
    theWords . append(line)

elif ( len (line) > 5 and len (line) < 10 and difficulty == "2" ): 
    theWords.append(line)


elif ( len (line) <= 5 and difficulty == "3" ): 
    theWords.append(line)  

word = random.choice(theWords)
file.close()
count = 0
win = False
guesses = ""
answer = ""
while count<10 and win is False:
    count += 1
    guess = input(f"Enter guess {count}/10:").lower()
    tmp = ""
    for letter in word:
        if letter in guesses:
            tmp = tmp + letter
        if letter == guess:
            count -= 1
            tmp = tmp + guess
        else:
            tmp =  tmp + "_"
            

    guesses = guesses + guess
    answer = tmp

    if answer == word:
        print ("Congrats you have done it !")
        win = True
        break

    print ("your guesses: " + guesses)
    print ("The word so far: " + answer)

if not win is True:
    print("U suck, the word was", word)