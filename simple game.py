import random

def get_guess():
    return list(input("What is your guess (3 digits)? "))

def generate_code():
    digits = [str(num) for num in range(10)]
    random.shuffle(digits)
    return digits[:3]   # random 3 digits

def generate_clues(code, user_guess):
    if user_guess == code:
        return ["Code cracked!"]
    
    clues = []
    for i, num in enumerate(user_guess):
        if num == code[i]:
            clues.append("Match")     # correct digit & position
        elif num in code:
            clues.append("Close")     # correct digit wrong position
    
    if clues == []:
        return ["Nope"]
    else:
        return clues


# ---- Main Game Loop ----
secret_code = generate_code()
print("Secret code generated! It's 3 digits. Try to guess!")

clue_report = []

while clue_report != ["Code cracked!"]:
    guess = get_guess()
    clue_report = generate_clues(secret_code, guess)
    print("Clues:", clue_report)

print("Congratulations! You broke the code:", secret_code)
