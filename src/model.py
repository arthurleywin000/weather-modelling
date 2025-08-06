import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def train_quadratic_model(file_path):
    data = pd.read_csv(file_path)
    x = data['day']
    y = data['temperature']

    coeffs = np.polyfit(x, y, 2)
    model = np.poly1d(coeffs)

    x_line = np.linspace(min(x), max(x), 100)
    y_line = model(x_line)

    plt.scatter(x, y, color='blue', label='Data')
    plt.plot(x_line, y_line, color='red', label='Quadratic Fit')
    plt.xlabel('Day')
    plt.ylabel('Temperature')
    plt.legend()
    plt.title('Weather Quadratic Model')
    plt.savefig('docs/quadratic_model.png')
    plt.show()

    return model, coeffs
