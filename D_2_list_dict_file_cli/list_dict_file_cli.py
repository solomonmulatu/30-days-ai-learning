

# list
food=['apple','banana','orange']

print(food[0])
food.append('mango')
print(food)

for item in food:
    print(item)

# dictionary(key value pair)
user={
    "name":'abebe',
    "age":23,
    "student":True
}

user['name']='kebede'  #updating values
user['job']='Developer'  #creating new values

for key,value in user.items():
    print(key,value)

# file

# Write file
with open('data.txt', 'w') as file:
    file.write("Hello World")

# Read file
with open('data.txt', 'r') as file:
    content=file.read()
    print(content)

# Append File
with open('data.txt', 'a') as file:
    file.write("\nappended text")

# Read Again file
with open('data.txt', 'r') as file:
    content=file.read()
    print(content)

# Cli Example
def writeNote():
    note=input("enter your note")
    with open('note.txt', 'a') as file:
        file.write(note+"\n")
    print('Note Created')

def readNote():
    with open('note.txt', 'r') as file:
        content=file.read()
        print(content)


while True:
    print('\n To Write Note Press 1')
    print(' To Read Note Press 2')
    print(' To Exit Press 3')

    command=input("enter your option")
    if command == '1':
        writeNote()
    elif command == '2':
        readNote()
    elif command == '3':
        break
    else:
        print("please enter valid option")

