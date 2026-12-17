def safe_division():
    '''
    this function rakes 2 numbers and divides them. number can be float or integer.
    then it shows result in the output.
    it handles division errors.
    '''
    try:
        number1 = float(input())
        number2 = float(input())
        answer = number1 / number2
        print(answer)
    
    except ZeroDivisionError:
        print("you can't use zero for second num !!")

    except ValueError:
        print("you can't use this valid !!")

    except Exception: 
        print("error")
        
    finally:
        print("Operation completed")

result = safe_division()