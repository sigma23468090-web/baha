def become_warrior(full_name, power):
    title = f"{full_name} the warrior"
    new_power = power * 100
    return title, new_power



# Не редактируй код ниже этой строки


def main():
    test("Frodo Baggins", 5)
    test("Bilbo Baggins", 10)
    test("Gandalf The Grey", 9000)


def test(input1, input2):
    result1, result2 = become_warrior(input1, input2)
    print(result1, "имеет уровень силы:", result2)


main()