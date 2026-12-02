import csv


def csv_data_processor():
    try:
        file_name = input("enter your csv file: ")

        with open(file=file_name) as file:
            reader = csv.DictReader(file)

            for row in reader:
                age = int(row["age"])
                name = row["name"]
                
                print(f"{name}'s age: {age}")

                grade = int(row["grade"])

                if grade >= 0 and grade <= 20:
                    print(f"{name}'s grade: {grade}")

    except FileNotFoundError:
        print("file not found !!")

    except Exception as e:
        print(f"Error: {e}")

csv_data_processor()