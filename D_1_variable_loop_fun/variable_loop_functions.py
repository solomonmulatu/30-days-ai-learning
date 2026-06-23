name ="abebe"
age=23
favorite_color = ["red","green","blue"]


def profile(name,age):
    print("profile info name",name,"age",age)


def loopExample(num):
    for i in range(num):
        i+=1
        print(i)

def loopWithList(lists):
    for i in lists:
        print(i)

def loopWithWhile():
    count=5
    while count>0:
        count-=1
        print(count)
    print("blast off!")

profile(name,age)
loopExample(age)
loopWithList(favorite_color)
loopWithWhile()