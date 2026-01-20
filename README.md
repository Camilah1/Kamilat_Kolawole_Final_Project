# Final Project – User Data Collection and Analysis
# Name: Kamilat Kolawole Olabisi

## Project Description
This project demonstrates how user data can be collected through a web application, processed using Python, and analyzed using Jupyter Notebook. A Flask web form was used to collect sample user data, which was then stored in a CSV file and analyzed to generate basic insights through visualizations.

## Tools and Technologies
- Python
- Flask
- Pandas
- Matplotlib
- Jupyter Notebook

## Project Files
- app.py – Flask application used to collect user data
- user.py – Python class used to represent and manage user information
- users.csv – CSV file containing data collected from form submissions
- analysis.ipynb – Jupyter Notebook used for data analysis and visualization
- templates/index.html – HTML form rendered by Flask
- README.md – Project documentation

## How the Project Works

### Step 1: Data Collection
A Flask web application was created to collect user information such as age, gender, and income through an HTML form.

### Step 2: Data Processing and Storage
Each time the form is submitted, the entered data is processed in Python and stored in a CSV file (`users.csv`). Multiple submissions were used to generate sample data for analysis.

### Step 3: Object-Oriented Programming
A Python class named `User` was created to structure and manage user data before it is saved. This demonstrates the use of object-oriented programming concepts.

### Step 4: Data Analysis and Visualization
The generated CSV file was loaded into a Jupyter Notebook. Basic analysis and visualizations were created to examine income distribution by age and by gender.

### Step 5: AWS Hosting (Conceptual)
The Flask application can be hosted on AWS using services such as AWS Elastic Beanstalk or EC2. These services allow the application to be deployed and managed in a cloud environment without complex server configuration.

## How to Run the Project

1. Navigate to the project folder.
2. Run the Flask application:
   python app.py
3. Open a browser and visit:
   http://127.0.0.1:5001/
4. Submit the form multiple times to generate the sample data.
5. Open analysis.ipynb in Jupyter Notebook and run all cells to view the analysis and Visualizations.