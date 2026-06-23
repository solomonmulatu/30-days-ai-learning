
#variable loop function
def testFunction():
    count = 6
    while count>0:
        count-=1
        print(count)


testFunction()

#list dict file

colors=['red','green','blue']
profile={
    "name":"abebe",
    "email":"abebe@gmail.com",
}

def showColors():
    for i in colors:
        print(i)

def showProfile():
    for key,value in profile.items():
        print(key, value)


def writeGameNote():
     with open("game.txt", "w") as file:
        file.write("Game Note\n")


def readGameNote():
     with open("game.txt", "r") as file:
         content=file.read()
         print(content)
def sumNumbers():
    num1=int(input("enter the first number"))
    num2=int(input("enter the second number"))

    print(f"sum of {num1} and {num2} is {num1+num2}")

showColors()
showProfile()
writeGameNote()
readGameNote()

sumNumbers()
