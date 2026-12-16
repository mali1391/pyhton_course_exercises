import json
import re

class InvalidUserDataError(Exception):
    pass

class InvalidIDError(Exception):
    pass

class InvalidAgeError(Exception):
    pass

class InvalidEmailError(Exception):
    pass

class RobustDataImportSystemDevelop:
    def __init__(self, json_file):
        self.json_file = json_file

    def validate_user(self):
            errors = []
            with open(file=self.json_file) as file:
                try:
                    users = json.load(file)

                    for user in users:
                        if re.fullmatch(r"^\d+$", user["id"]):
                            pass

                        else:
                            raise InvalidIDError("Invalid id !")

                        if re.fullmatch(r"^[0-9]+$", user["name"]):
                            pass

                        if re.fullmatch(r"^(?:[0-9]|[1-9][0-9]|1[01][0-9]|120)$", user["age"]):
                            pass

                        else:
                            raise InvalidAgeError("Invalid age !")

                        if re.findall(r"@", user["email"]):
                            pass

                        else:
                            raise InvalidEmailError("invalid email !")
                                    

                except json.JSONDecodeError as e:
                    print(f"Error: {e}")


                except InvalidIDError as e:
                    errors.append(e)
                    print(f"Error: {e}")

                except InvalidAgeError as e:
                    errors.append(e)
                    print(f"Error: {e}")

                except Exception as e:
                    print(f"Error: {e}")

                else:
                    print("System's ran correctly")

def exhibit():
    try:
        ids_json_file = input("enter your json file: ")
        program = RobustDataImportSystemDevelop(ids_json_file)
        program.validate_user()

    except FileNotFoundError:
        print("there is no file you'have searched")



exhibit()