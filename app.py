from flask import Flask, render_template, request
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Initialize the Flask app
app = Flask(__name__)

# Load the trained RandomForest model (Ensure you've saved it as 'random_forest_model.pkl')
model = pickle.load(open("random_forest_model.pkl", "rb"))

# Define the home route
@app.route('/')
def home():
    return render_template('index.html')

# Define the predict route
@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Retrieve form data from the user input
        pregnancies = request.form['Pregnancies']
        glucose = request.form['Glucose']
        blood_pressure = request.form['BloodPressure']
        skin_thickness = request.form['SkinThickness']
        insulin = request.form['Insulin']
        bmi = request.form['BMI']
        diabetes_pedigree_function = request.form['DiabetesPedigreeFunction']
        age = request.form['Age']
        
        # Ensure correct conversion of inputs to float or int
        try:
            pregnancies = int(pregnancies)  # Pregnancies is typically an integer
            glucose = float(glucose)  # Glucose can be a float
            blood_pressure = float(blood_pressure)  # Blood Pressure can be a float
            skin_thickness = float(skin_thickness)  # Skin Thickness can be a float
            insulin = float(insulin)  # Insulin can be a float
            bmi = float(bmi)  # BMI can be a float
            diabetes_pedigree_function = float(diabetes_pedigree_function)  # It's a float
            age = int(age)  # Age is typically an integer
        except ValueError as e:
            return render_template('index.html', prediction_text=f"Invalid input! Please enter valid numeric values. Error: {e}")
        
        # Create a dataframe for the input
        input_data = pd.DataFrame([[pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, diabetes_pedigree_function, age]],
                                  columns=['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'])
        
        # Make the prediction using the trained model
        prediction = model.predict(input_data)
        
        # Interpret the result
        if prediction == 1:
            result = 'Diabetic'
        else:
            result = 'Not Diabetic'
        
        return render_template('index.html', prediction_text=f'The person is: {result}')

if __name__ == "__main__":
    app.run(debug=True)
