import pandas as pd
from sklearn.datasets import load_iris

class DataLoader:

    def load_data(self):
        iris = load_iris(as_frame=True)
        return iris.data