import os

def file_reader(file_name):
    """
    the function loads file that you type the file address.
    Arg:
        file_name: it is a file that program opens and reads it.
    is handles file not found error, permission error, and exceptions.
    """
    try:
        os.path.exists(file_name)
        file = open(file_name)
        content = file.read()
        print(content)

    except FileNotFoundError:
        print("file not found !!")

    except  PermissionError:
        print("you can't see this file")

    except Exception as e:
        print(f"Error : {e}")

if __name__ == "__main__":
    input_file = input("please enter your file address: ")
    file_reader(input_file)