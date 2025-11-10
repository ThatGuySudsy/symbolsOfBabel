import random as r

characters = ["  ", "██"]

def encode(number):
    i = 1
    input_ = number
    output = ""
    while i <= input_:
        i *= 2
    while i != 1:
        i //= 2
        if i <= input_:
            input_ += -i
            output += "1"
        else:
            output += "0"
    for i in range(1024 - len(str(output))):
        output = "0" + output
    return output

def decode(binary):
    input_ = binary
    y = 1
    i = 0
    output = 0
    for i in range (len(str(input_))):
        output += y * int(str(input_)[len(str(input_)) - 1 - i])
        y *= 2
    return output

def draw(binary):
    for i in range(32):
        toPrint = ""
        for y in range(32):
            toPrint += characters[int(binary[i*32 + y])]
        print(toPrint)

def random():
    id = r.randrange(2**1024)
    draw(encode(id))
    print(f'id: {id} out of {2**1024}')
    print("Type 'e' to exit. Anything else to repeat")
    if input() != 'e':
        random()

def sequence():
    id = 0
    input_ = ""
    while input_ != "e":
        draw(encode(id))
        print(f'id: {id} out of {2**1024}')
        print("Type 'e' to exit. Type 'a' to go backward. Type anything else to go forward")
        input_ = input()
        if (input_ == 'a') and (id != 0):
            id -= 1
        else:
            id += 1

def id():
    id = int(input("Enter id: "))
    draw(encode(id))

while True:
    input_ = input("Type 'r' for random, 's' for sequence, and 'i' to enter the id: ")
    if input_ == 'r':
        random()
    elif input_ == 's':
        sequence()
    elif input_ == 'i':
        id()
