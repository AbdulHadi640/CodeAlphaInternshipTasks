def hello():
    print("What's up How are you")
    response=input()
    print("What's Going on")


def greeting():
    print("I am fine What's about You\n dou you want to learn Something New Tell me")
    response=input()
    print(f"That's Interesting to learn about {response}")

def bye():
    print("Bye have a nice Day")
def feeling_sad():
    print("Why are you sad tell me ")
    response=input()
    print("Throw bad thoughts from your mind and relax")
print("Welcome To Hadi ChatBot\n ")

while True:

    user_input=input().lower()
    if user_input.__str__().__contains__("hello"):
        hello()
    elif user_input.__str__().__contains__("how are you"):
        greeting()
    elif user_input.__str__().__contains__("sad"):
        feeling_sad()
    if user_input=="bye":
        bye()
        break