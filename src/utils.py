import json

def read_parameters():
    try:
        with open("parameters.json", "r") as file:
            parameters = json.load(file)
            return parameters
    except FileNotFoundError:
        print("FIle not found")