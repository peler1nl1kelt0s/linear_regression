import matplotlib.pyplot as plt
import pandas as pd
from utils import read_parameters
import json
import warnings

warnings.filterwarnings("ignore")
def visualization(x, y, y_head):
    plt.scatter(x,y)
    plt.plot(x,y_head, color = "red")
    plt.xlabel("km")
    plt.ylabel("price")
    plt.legend()
    plt.savefig("results")
    plt.show()


def main():
    y_head_list = []
    parameters = read_parameters()
    with open("gradients.json", "r") as file:
        gradients = json.load(file)
        data = pd.read_csv(parameters["data_path"])
    x = data["km"]
    y = data["price"]

    for i in x:
        y_head = (gradients["theta1"] * i) + gradients["theta0"]
        y_head_list.append(y_head)
    visualization(x,y,y_head_list)

if __name__ == "__main__":
    main()