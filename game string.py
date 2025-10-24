print("""
☠☠☠☠☠ 
welcome to my island 
there are two doors in front of you.  🚪 a red door and  🚪 blue door 
""")
door_user= input("which door want you to open\n").lower()
if door_user == 'blue' : 
    print("oops! you choose the crocodile door\ngame aover 🐊🐊🐊") 
elif door_user == 'red' : 
    print("greet now you entered aroom")
    print("you found three boxs :🎁 white,🎁  blac, 🎁 green") 
    boxs = input("which boxs do you open \n").lower()
    if boxs == "white" : 
        print("oops! you opened filled with snakes 🐍🐍🐍  ") 
    elif boxs == "black" : 
        print("oops! you opened filled with spider 🕸️🕷️🕸️🕷️🕸️🕷️")  
    elif boxs == "green" : 
        print("congratulations! you found the treasure 🎖️ 💰 🎖️ 💰 🎖️ 💰!") 
    else: 
        print("invalid choice! 🤷‍♀️♂️🤷‍♀️♂️🤷‍♀️♂️")    
else:
    print("invalid choice! 🤷‍♀️♂️🤷‍♀️♂️🤷‍♀️♂️") 

