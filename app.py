import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import pandas as pd

# --- Page Configuration ---
st.set_page_config(layout="wide")

# --- Title ---
st.title("HW1-1: Interactive Linear Regression Visualizer")

# --- Sidebar for User Inputs ---
st.sidebar.header("Model Parameters")
n_points = st.sidebar.slider("Number of data points:", 100, 1000, 100)
a_coeff = st.sidebar.slider("Coefficient 'a' (slope):", -10.0, 10.0, 5.0, 0.1)
noise_variance = st.sidebar.slider("Noise Variance:", 0.0, 1000.0, 100.0, 0.5)

# --- Data Generation ---
b_coeff = 5.0  # Constant intercept
np.random.seed(42)
X = np.linspace(0, 10, n_points).reshape(-1, 1)
noise = np.random.normal(0, np.sqrt(noise_variance), n_points).reshape(-1, 1)
y = a_coeff * X + b_coeff + noise  # y = a*x + b + noise

# --- Modeling ---
model = LinearRegression()
model.fit(X, y)
y_pred = model.predict(X)

# --- Outlier Calculation ---
df = pd.DataFrame({'X': X.flatten(), 'y': y.flatten(), 'y_predicted': y_pred.flatten()})
df['residual'] = df['y'] - df['y_predicted']
df_sorted = df.reindex(df['residual'].abs().sort_values(ascending=False).index)
top_5_outliers = df_sorted.head(5)

# --- Main Panel Display ---
col1, col2 = st.columns([2, 1])  # More space to plot

with col1:
    # --- 1. Regression Plot ---
    st.subheader("1. Regression Plot")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df['X'], df['y'], color='blue', label='Data points', alpha=0.6)
    ax.plot(df['X'], df['y_predicted'], color='red', linewidth=2, label='Regression Line')
    ax.scatter(top_5_outliers['X'], top_5_outliers['y'], color='orange', s=100,
               edgecolor='black', zorder=5, label='Top 5 Outliers')
    ax.set_title('Linear Regression Fit')
    ax.set_xlabel('X')
    ax.set_ylabel('y')
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)

with col2:
    # --- 2. Model Coefficients ---
    st.subheader("2. Model Coefficients")
    st.write(f"Coefficient (a): {model.coef_[0][0]:.3f}")
    st.write(f"Intercept (b): {model.intercept_[0]:.3f}")
    st.info(f"Original Slope was {a_coeff:.1f}")

    # --- 3. Top 5 Outliers ---
    st.subheader("3. Top 5 Outliers")
    st.dataframe(top_5_outliers[['X', 'y', 'residual']].style.format('{:.2f}'))
