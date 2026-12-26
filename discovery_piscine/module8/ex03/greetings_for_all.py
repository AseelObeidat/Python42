
def greetings(name="noble stranger"):
    if isinstance(name, str):
        print(f"Hello, {name}!")
    else:
        print("Error: name must be a string")


name = input("Enter your name: ")

if name == "":
    greetings()
else:
    try:
        name = int(name)
        greetings(name)
    except ValueError:
        greetings(name)
