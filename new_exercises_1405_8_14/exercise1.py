def safe_division(number1 ,number2):
    """
    this function do a safe division. it divides two numbers, and it handles zero division error, value error, and exceptions.
    Args:
        number1(float):
            this is first number, and it's bigger than second number. it can be float or integer.
        number2(float):
            this is second number. it will divide by first number. it can be float or integer too.
    it calculates the divides numbers.
    """
    try:
        answer = number1 / number2
        print(answer)

    except ZeroDivisionError:
        print("you can't use zero for second num !!")

    except ValueError:
        print("you can't use this valid !!")

    except Exception as e:
        print(f"Error : {e}")

    finally:
        print("Operation completed")

if __name__ == "__main__":
    num1 = float(input("enter your first number: "))
    num2 = float(input("enter your second number: "))
    safe_division(num1, num2)