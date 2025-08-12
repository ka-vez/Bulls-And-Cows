import random


def generate_random_numbers(length: int) -> list:
    numbers = []
    for _ in range(length):
        while True:
            random_number = str(random.randint(1, 9))
            
            if random_number not in numbers:
                numbers.append(random_number)
                break
            
    return numbers

def return_congrats_message(score: int) -> str:
    with open("score.txt", 'r') as file:
        high_score = file.read()
        format_high_score = high_score.split(':')[1].strip()

    if format_high_score == "":
        with open("score.txt", 'w') as file:
            file.write(f"High score: {score}")
        return f"Sharrp Guy👍, New High Score set: {score} tries"

    format_high_score = int(format_high_score)
    if score < format_high_score:
        # saves the new high score to the text file
        with open("score.txt", 'w') as file:
            file.write(f"High score: {score}")

        return f"Congratulation's 🥳 on beating your high score of {format_high_score} tries, Your new highest score is {score} tries"

    return f"Sharrp Guy 👍, good job completing the game in only '{score}' tries. High Score: {format_high_score} tries"


print("---Welcome to Ibukun's Bulls and Cows---'")
length = int(input("What length of bulls and cows do you want to play. eg.'3,4,5': "))

number_list = generate_random_numbers(length)
number = ''.join(number_list)

count=0
while True:
    cows = 0
    bulls = 0
    count += 1
    has_occurrence = False
    guess = input("What is your guess: ")
    guess_list = list(guess)

    # checks if the user's length of numbers is appropriate
    if len(guess) < length or len(guess) > length:
        print(f"Your guess contain {length} numbers")
        continue
    
    # checks if one of the user's number occurs more than once
    for i in guess_list:
        occurence = guess_list.count(i)
        if occurence > 1:
            print(f"{i} occured {occurence} times, it should be once")
            has_occurrence = True
            break
    
    if has_occurrence == True:
            continue
            
    # checks if the user guessed the correct number
    if guess == number:
        break

    # tells the user the number of bulls and cows gotten
    for i in range(len(number_list)):
        for j in range(len(guess_list)):
            if number_list[i] == guess_list[j]:
                if i == j:
                    bulls += 1
                    continue
                cows += 1

    print(f"{bulls} bulls and {cows} cows")

print(return_congrats_message(count))

