import json

def main():
    try:
        with open("gradients.json", "r") as file:
            gradients = json.load(file)
        theta0 = gradients["theta0"]
        theta1 = gradients["theta1"]
        print(gradients["theta0"],gradients["theta1"])
        x = int(input("mileage: "))
        y_head = (theta1 * x) + theta0
        print("predicted value is ", y_head)
    except FileNotFoundError:
        print("File Not Found")
    except ValueError:
        print("Value Error")
if __name__ == "__main__":
    main()


# y = ax + b 