question = [
    "Do you like working alone? (yes/no): ",
    "Are you aggressive? (yes/no): ",
    "Do you prefer logic over emotions? (yes/no): "
]
user_answer = []

for  q in question:
    ans=input(q).strip().lower()
    if ans=="yes":
        user_answer.append(1)
    else:
        user_answer.append(0)

character ={
    "Iron Man": [1,0,1],
    "Hulk": [0,1,0],
    "Batman": [0,0,1]

}

def calculate_score(user,character):
    score=0
    for i in range(len(user)):
        if user[i]==character[i]:
            score +=1
    return score

best_match = ""
max_score = -1

for name, trait in character.items():
    score = calculate_score(user_answer,trait)

    if score > max_score:
        max_score = score
        best_match = name
print("You are: ", best_match)