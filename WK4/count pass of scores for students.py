pass_count=0
for students_number in range (1,4):
    score=float(input(f"enter score for student: {students_number}"))
    if score>=50:
        pass_count+=1
    else:
            print("Fail")
            
            print(f"number of passes{pass_count}")
            print("PROGRAM FINISHED")
