print('if-elif-else conditional statements')
marks=input('How much marks have you obtained?')
final_marks=int(marks)
if(final_marks >= 75):
    print('You have obtained FIRST CLASS WITH DISTINCTION')
elif(final_marks >= 60 and final_marks < 75 ):
    print('You have obtained FIRST CLASS')
elif(final_marks>=50 and final_marks < 60):
    print('You have obtained SECOND CLASS')
elif(final_marks >= 35 and final_marks < 50):
    print('You have obtained PASS CLASS')
else:
    print('You have not cleared the exam')