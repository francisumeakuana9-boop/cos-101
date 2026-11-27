#calculate total and average of several student scores
student_count=int(input("How many students?"))
if student_count<1:
 print("number of students is greater than zero")
else:
    total_score=0.0
    for student_number in range(1,student_count+1):
     score=float(input(f"enter score for student{student_count}:"))
    total_score+=score
    average_score=total_score/student_count
    print(f"AVERAGE SCORE{average_score}")
    print()
    print("class score summary")
    print("=======================")
    print(f"Number of students:{student_count}")
    print(f"Total score:{total_score}")
          
    
    
    
