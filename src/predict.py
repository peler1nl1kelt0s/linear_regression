import json
from utils import read_json

def main():
    try:
        gradients = read_json("gradients.json")
        theta0 = gradients["theta0"]
        theta1 = gradients["theta1"]
        print(gradients["theta0"],gradients["theta1"])
        x = int(input("mileage: "))
        y_head = (theta1 * x) + theta0
        print("Predicted value is ", y_head)
    except FileNotFoundError:
        print("File Not Found")
    except ValueError:
        print("Value Error")
if __name__ == "__main__":
    main()
