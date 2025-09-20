#Chatbot program
name = ""
age = 0

def welcome_user():
     print("Hello!")

def collect_info(name, age):
     name = input("What's your name? ")
     age = int(input("How old are you in years? "))

def options():
     print("How can I help you? ")
     return(int(input("Would you like to choose option 1, to chat with a human representative or 2 to exit? 1 or 2 ")))

def speak():
     pass

welcome_user()
collect_info(name, age)

while True:
     user_choice = options()
     if options == 1:
          speak()
     else:
          quit()