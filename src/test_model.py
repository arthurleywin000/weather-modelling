from model import train_quadratic_model

model, coeffs = train_quadratic_model("data/temperature.csv")
print(f"Model: y = {coeffs[0]}x² + {coeffs[1]}x + {coeffs[2]}")
print(f"Prediction for Day 6: {model(6):.2f}°C")
