from sklearn.metrics import r2_score

def precision(x_train, y_train, y_head):
    return r2_score(y_true=y_train, y_pred=y_head)