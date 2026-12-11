import joblib
import pandas as pd
from flask import Flask, request, render_template

app = Flask(__name__)
model = joblib.load('model.pkl')

@app.route('/', methods=['GET', 'POST'])
def home():
    price = None
    if request.method == 'POST':
        f = request.form
        data = pd.DataFrame([{
            'Present_Price': float(f['present_price']),
            'Kms_Driven': int(f['kms']),
            'Fuel_Type': f['fuel'],
            'Seller_Type': f['seller'],
            'Transmission': f['trans'],
            'Owner': int(f['owner']),
            'Car_Age': int(f['age']),
        }])
        price = round(model.predict(data)[0], 2)
    return render_template('index.html', price=price)

if __name__ == '__main__':
    app.run(host='0.0.0.0',port=5000,debug=False)
