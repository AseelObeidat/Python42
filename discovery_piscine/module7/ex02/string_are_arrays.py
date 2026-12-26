import sys

if len(sys.argv) == 2:
    count = 0

    for char in sys.argv[1]:
        if char == "z":
            print("z", end="")
            count += 1

    if count == 0:
        print("none")
    else:
        print()
else:
    print("none")
