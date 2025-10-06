# HW1: Simple Linear Regression and Interactive Visualization
https://aiothw1-8zptkv9jfp5hntnbqtj9fg.streamlit.app/

This project is the first assignment (HW1) for an AIoT course. It explores simple linear regression using Python and common data science libraries. The project includes a basic script to generate a linear regression model and an interactive web application built with Streamlit to visualize the effects of different parameters on the model.

## Features

*   **Interactive Web Application**: A Streamlit application (`app.py`) that allows users to:
    *   Adjust the number of data points.
    *   Change the slope (`a` coefficient) of the line.
    *   Control the amount of noise in the data.
    *   Visualize the data points and the fitted regression line in real-time.
    *   View the calculated model coefficients (slope and intercept).
    *   Identify and display the top 5 outliers based on their residuals.

## File Descriptions

*   `app.py`: The main file for the Streamlit interactive web application.
*   `requirements.txt`: A file listing the Python dependencies required to run the project.
*   `log.md`: A log of prompts and actions taken during the development process.
*   `README.md`: This file.

## Setup and Usage

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-folder>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the Streamlit application:**
    ```bash
    streamlit run app.py
    ```

## To-Do List

- [x] Develop an interactive Streamlit application for visualization.
- [x] Add sliders for adjusting model parameters.
- [x] Display model coefficients.
- [ ] Implement a feature to allow users to upload their own datasets.
- [ ] Add more types of regression models (e.g., polynomial regression).
- [ ] Improve the outlier detection and visualization.
- [ ] Write more comprehensive tests for the application.
- [ ] Enhance the UI/UX of the Streamlit application.
