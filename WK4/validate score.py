#keep asking user for score until score from 0 to 100
score=int(input("enter score from zero to hundred: "))
while score <0 or score>100:
    print("invalid score.please try again")
    score=int(input("enter score from zero to 100"))
    print(f"accepted score{score:2f}")
