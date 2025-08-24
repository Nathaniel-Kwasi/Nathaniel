def task1():
    """
    a. Create variables of these types: Integer, Float, String, and Boolean
    b. Print each variable with its type using the type() function
    """
    print("=== Task 1 ===")
    int_var = 42
    float_var = 3.14
    string_var = "Hello World"
    bool_var = True

    print(f"Integer: {int_var}, Type: {type(int_var)}")
    print(f"Float: {float_var}, Type: {type(float_var)}")
    print(f"String: {string_var}, Type: {type(string_var)}")
    print(f"Boolean: {bool_var}, Type: {type(bool_var)}")
    print()


def task2():
    """
    a. Convert a float 19.99 to an integer
    b. Convert an integer 50 to a string
    c. Convert a string "50" to a float
    d. Print the result and the type after each conversion.
    """
    print("=== Task 2 ===")
    # a. Convert float to integer
    float_num = 19.99
    int_num = int(float_num)
    print(f"Float to Integer: {int_num}, Type: {type(int_num)}")

    # b. Convert integer to string
    int_val = 50
    str_val = str(int_val)
    print(f"Integer to String: '{str_val}', Type: {type(str_val)}")

    # c. Convert string to float
    str_num = "50"
    float_val = float(str_num)
    print(f"String to Float: {float_val}, Type: {type(float_val)}")
    print()


def task3():
    """
    a. Takes the user's first name and last name as input
    b. Prints a greeting message like: "Hello, John Doe!"
    """
    print("=== Task 3 ===")
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    print("Hello,",first_name,"",last_name)

def task4():
    """
    Given the following code:
    age = 20
    print("You are " + age + "years old.")  # This will cause an error

    a. Fix the error
    b. Why does print("You are " + age + "years old.") give an error?
    """
    print("=== Task 4 ===")
    age = 20

    # Fixed version
    print("Fixed version:")
    print("You are " + str(age) + " years old.")

    #This is because you cannot concatenate a string with an integer


def task5():
    """
    Write a python code that:
    a. Ask the user for a favourite word.
    b. Ask how many times to repeat it.
    c. Print the word that many times, separated by spaces.
    """
    print("=== Task 5 ===")
    word = input("Enter your favorite word: ")
    times = int(input("How many times to repeat it? "))

    result = word * times
    print(result)



def main():
    """Run all tasks"""
    print("ASSIGNMENT 1 - REE 200 & PET ENG 200\n")

    # Execute all tasks
    task1()
    task2()
    task3()
    task4()
    task5()

    print("All tasks completed!")


if __name__ == "__main__":
    main()


    #UEB0505723