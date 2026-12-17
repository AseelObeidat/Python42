
table = 0

while table <= 10:
    counter = 0
    line = ""

    while counter <= 10:
        line = line + str(table * counter) + " "
        counter = counter + 1

    print("Table of " + str(table) + ": " + line.strip())
    table = table + 1
