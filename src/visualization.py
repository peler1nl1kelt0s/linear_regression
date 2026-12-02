import matplotlib.pyplot as plt
import pandas as pd
from utils import read_json
import warnings

warnings.filterwarnings("ignore")

def visualization(x, y, cost_list, cost_index):
    y_head_list = []
    parameters = read_json("parameters.json")
    gradients = read_json("gradients.json")
    data = pd.read_csv(parameters["data_path"])
    x = data["km"]
    y = data["price"]

    for i in x:
        y_head = (gradients["theta1"] * i) + gradients["theta0"]
        y_head_list.append(y_head)

    plt.subplot(1,2,1)
    plt.scatter(x,y, label= "y")
    plt.plot(x,y_head_list, color = "red", label="y_head")
    plt.xlabel("km")
    plt.ylabel("price")
    plt.legend()

    plt.subplot(1,2,2)
    plt.plot(cost_index,cost_list, color="blue")
    plt.xlabel("cost index")
    plt.ylabel("cost")
    plt.legend()
    plt.tight_layout()
    plt.savefig("results")
    plt.show()
    return y_head_list