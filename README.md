"# My ML Projects

This repository contains my daily machine learning projects uploaded to GitHub. Each project is documented with a short summary, setup steps, and usage instructions.

## Today’s Project: Linear Regression

### Project Name
Linear Regression - Insurance Charges Prediction

### Overview
This project uses a linear regression model to predict insurance charges based on features such as age, BMI, smoking status, number of children, sex, and region.

### Tools Used
- Python
- pandas
- scikit-learn
- Flask
- HTML/CSS/JS for the web interface

### Project Files
- Linear_Regression/app.py - Flask web application
- Linear_Regression/main.py - trained model and feature information
- Linear_Regression/templates/index.html - input form for prediction
- Linear_Regression/DataSet/insurance.csv - dataset used for training

### How It Works
1. The model is trained on the insurance dataset.
2. The Flask app accepts user inputs through a web form.
3. The model predicts the estimated insurance charge and displays the result.

### How to Run
```bash
cd Linear_Regression
pip install pandas flask scikit-learn
python app.py
```

Then open: http://127.0.0.1:5000/

### Future README Format
For each new machine learning project, I will include:
- Project title
- Problem statement
- Tools and libraries used
- Files included
- Installation and run steps
- Results or insights
" 
