name = input("What's your name? \n")
color = input("What's your favorite color? \n")
with open('example.txt', 'w') as file:
    file.write(f"{"Anjeneen Mitchem"} created this file")
    file.write(f"\n{"Green"} is my favorite color");
