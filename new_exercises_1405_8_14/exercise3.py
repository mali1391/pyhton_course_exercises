def list_index_access(tmp_list, index):
    """
    this function finds an item in a list with index.
    Args:
        tmp_list(list): this is a list that program shows an index.
        index: it is specifying ths index of tmp_list.
    it handles value error, index error, and exceptions.
    """
    try:

        result = tmp_list[index]
        print(result)

    except ValueError:
        print("your choice isn't integer !!")

    except IndexError:
        print("your index is wrong")

    except Exception as e:
        print(f"Error : {e}")

    else:
        print("program runs successful")

if __name__ == "__main__":
    drinks_list = ["pepsi", "coca cola", "fanta", "shani", "hype"]
    my_index = int(input(f"which drink do you want? {drinks_list}if you want first index please enter 0: "))
    list_index_access(drinks_list, my_index)