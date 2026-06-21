from flask import Flask,request,jsonify,render_template
import pickle
import numpy as np

#load trained model
model_path ='model.pkl'
with open(model_path,'rb') as file:
    model = pickle.load(file)

app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    gender = 1 if request.form["gender"] == "Male" else 0
    multi_screen = 1 if request.form["multi_screen"] == "Yes" else 0
    mail_subscribed = 1 if request.form["mail_subscribed"] == "Yes" else 0

    age = float(request.form["age"])
    days = float(request.form["no_of_days_subscribed"])
    weekly = float(request.form["weekly_mins_watched"])
    daily = float(request.form["minimum_daily_mins"])
    night = float(request.form["weekly_max_night_mins"])
    videos = float(request.form["videos_watched"])
    calls = float(request.form["customer_support_calls"])

    features = [[
        gender,
        age,
        days,
        multi_screen,
        mail_subscribed,
        weekly,
        daily,
        night,
        videos,
        calls
    ]]

    prediction = model.predict(features)

    if prediction[0] == 1:
        result =  "Customer is likely to Churn"
    else:
        result = "Customer is likely to Stay"

    return render_template("index.html", prediction=result)
if __name__=="__main__":
    app.run(debug=True)

