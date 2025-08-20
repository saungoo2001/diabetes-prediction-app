# Diabetes Prediction Web App

A machine learning web application that predicts the likelihood of diabetes based on patient clinical data using a Random Forest classifier.

![App Screenshot](https://i.ibb.co/6JVfTzP3/Screenshot-2025-08-20-235542.png)
*Screenshot of the web application interface.*


## 📋 Table of Contents
- [Project Overview](#-project-overview)
- [Technologies Used](#-technologies-used)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [About the Model](#-about-the-model)
- [Author](#-author)

## 🔍 Project Overview
This project is an end-to-end machine learning application. It involves:
- **Data Analysis & Model Training:** Explored the Diabetes dataset, handled missing values, and trained a Random Forest model in a Jupyter Notebook (`balancedtest.ipynb`).
- **Web Development:** Built a responsive web interface using Flask (Python) and Bootstrap (HTML/CSS).
- **Deployment:** Packaged the trained model and deployed the application for public access.

The goal is to demonstrate the process of turning a machine learning model into a functional, user-friendly web tool.


## 🛠 Technologies Used
- **Backend Framework:** Flask (Python)
- **Machine Learning Libraries:** Scikit-Learn, Pandas, NumPy
- **Frontend:** HTML5, CSS3, Bootstrap 5
- **Model Algorithm:** Random Forest Classifier
- **Model Persistence:** Pickle
- **Version Control:** Git, GitHub


## 💻 Installation
Follow these steps to run this project locally on your machine:

1.  **Clone the repository:**
    
    git clone https://github.com/[saungoo2001]/diabetes-prediction-app.git
    cd diabetes-prediction-app
    
2.  **Create a virtual environment (recommended):**
    
    python -m venv venv
    # On Windows, activate with: venv\Scripts\activate
    # On macOS/Linux, activate with: source venv/bin/activate

3.  **Install the required Python packages:**
    conda install -r requirements.txt

4.  **Run the Flask application:**
    python app.py



## 🎯 Usage
1.  Open the application in your browser (either the live demo or your local version).
2.  Fill in the form with the patient's clinical data:
    - Pregnancies
    - Glucose Level
    - Blood Pressure
    - Skin Thickness
    - Insulin
    - BMI
    - Diabetes Pedigree Function
    - Age
3.  Click the **"Predict Diabetes Risk"** button.
4.  The application will display a prediction result: **"The person is: Diabetic"** or **"The person is: Not Diabetic"**.



## 📁 Project Structure

diabetes-prediction-app/
├── app.py # Main Flask application script
├── requirements.txt # List of Python dependencies
├── random_forest_model.pkl # Trained machine learning model
├── diabetes.csv # Original dataset used for training
├── balancedtest.ipynb # Jupyter notebook for EDA and model building
├── README.md # Project documentation (this file)
└── templates/
└── index.html # HTML template for the web page


## 🤖 About the Model
The model was developed in the `balancedtest.ipynb` Jupyter notebook. The workflow included:
1.  **Data Loading & Exploration:** Loaded the `diabetes.csv` dataset and performed initial analysis.
2.  **Data Preprocessing:** Handled missing values (likely represented as zeros) in key fields like Glucose, Blood Pressure, etc.
3.  **Model Training:** Split the data into training and testing sets. Trained a Random Forest Classifier algorithm due to its effectiveness with tabular data.
4.  **Evaluation:** Assessed model performance using metrics like Accuracy, Precision, Recall, and F1-Score.
5.  **Export:** The final trained model was serialized and saved as `random_forest_model.pkl` using Python's `pickle` module for use in the web app.

## 👨‍💻 Author
**SaungOo**
- LinkedIn: [https://www.linkedin.com/in/saung-oo-5ba9ba37b/?lipi=urn%3Ali%3Apage%3Ad_flagship3_job_home%3BmgG5bEdtQiWhNQUdejl87g%3D%3D]
- GitHub: [https://github.com/saungoo2001]

    