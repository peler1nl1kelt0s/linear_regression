import numpy as np
import pandas as pd
import json
import numpy as np
from utils import read_json
from visualization import visualization
from precision import precision

def initialize_weight_and_bias():
    return 0.0, 0.0

def normalization(X):
    scalar_data = (X - np.min(X)) / (np.max(X) - np.min(X))
    return scalar_data

def parse():
    parameters = read_json("parameters.json")
    data = pd.read_csv(parameters["data_path"])
    x_tmp = data["km"].to_numpy(dtype=float)
    Y = data["price"].to_numpy(dtype=float)
    X = normalization(x_tmp)
    w,b = initialize_weight_and_bias()
    return X, Y, w, b, x_tmp, parameters

def loss_function(y_head, y_train):
    cost = np.sum((y_train - y_head) ** 2) / (y_head.shape[0] * 2)
    return cost

def forward_propagation(x_train, y_train, w, b):
    y_head = (w * x_train) + b
    cost = loss_function(y_head,y_train)
    return y_head, cost

def backward_propagation(x_train, y_head, y_train):
    derivative_weight = np.sum((y_head - y_train) * x_train) / x_train.shape[0]
    derivative_bias = np.sum(y_head - y_train) / x_train.shape[0]

    parameters = {
        "derivative_weight" : derivative_weight,
        "derivative_bias" : derivative_bias
    }
    return parameters

def update(x_train,y_train,w,b,number_of_iteration, learning_rate):
    cost_list = []
    cost_index = []
    for i in range(number_of_iteration):
        y_head, cost = forward_propagation(x_train=x_train, y_train=y_train, w=w,b=b)
        parameters = backward_propagation(x_train=x_train, y_head=y_head, y_train=y_train)
        if i % 50 == 0:
            cost_list.append(cost)
            cost_index.append(i)
            print(f"Iteration {i}, cost: {cost}")
        w -= learning_rate * parameters["derivative_weight"]
        b -= learning_rate * parameters["derivative_bias"]

    return w,b, cost_list, cost_index

def main():
    X, Y, w, b, x_tmp, parameters = parse()
    w, b, cost_list, cost_index = update(X, Y, w, b, parameters["number_of_iteration"], parameters["learning_rate"])

    theta1 = float(w / (np.max(x_tmp) - np.min(x_tmp)))
    theta0 = float(b - (theta1 * np.min(x_tmp)))

    thetas = {"theta0": theta0, "theta1": theta1}
    with open("gradients.json", "w") as file:
        json.dump(thetas, file, indent=4)
    y_head_list = visualization(x_tmp,Y,cost_list,cost_index)
    print(f"R2 Score: {precision(x_tmp,Y,y_head_list)}")

if __name__ == "__main__":
    main()