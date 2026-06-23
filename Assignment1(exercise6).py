# Exercise 6 - Multiplication Table and Pattern Generator
def print_pattern_table(n):
    print("Multiplication tables from 1 to", n)

    for number in range(1, n + 1):
        print()
        print("Table for", number)

        for multiplier in range(1, 13):
            answer = number * multiplier

            if answer % 3 == 0:
                print(number, "x", multiplier, "=", answer, "*")
            elif answer % 5 == 0:
                print(number, "x", multiplier, "=", answer, "*")
            elif answer % 7 == 0:
                print(number, "x", multiplier, "=", answer, "*")
            else:
                print(number, "x", multiplier, "=", answer)

    print()
    print("Triangle pattern for", n)

    for row in range(1, n + 1):
        for column in range(row):
            print("*", end="")
        print()


print_pattern_table(10)

print()
print("Second example")
print()

print_pattern_table(15)