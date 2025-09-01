a={"Alice":85,"Bob":90,"Charlie":78,"David":92}
b=input("Enter the student's name: ").capitalize()
c=(a.get(b))
if c==None:
    print("Student not found")
else:
    print("{}'s score is {}".format(b,c))
