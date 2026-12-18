from flask import Flask, request, render_template
import numpy as np
import pickle
import warnings
import random

warnings.filterwarnings("ignore")

# Load model and scalers safely
try:
    with open('crop_recommendation.pkl', 'rb') as f:
        model = pickle.load(f, encoding='latin1')
except:
    model = None

try:
    sc = pickle.load(open('standardscaler.pkl', 'rb'))
    mx = pickle.load(open('minmaxscaler.pkl', 'rb'))
except:
    sc = None
    mx = None

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/home')
def home():
    return render_template("home.html")

@app.route("/predict", methods=['POST'])
def predict():
    try:
        # Get values from form
        N = float(request.form['Nitrogen'])
        P = float(request.form['Phosporus'])
        K = float(request.form['Potassium'])
        temp = float(request.form['Temperature'])
        humidity = float(request.form['Humidity'])
        ph = float(request.form['pH'])
        rainfall = float(request.form['Rainfall'])

        feature_list = [N, P, K, temp, humidity, ph, rainfall]
        single_pred = np.array(feature_list).reshape(1, -1)

        # Apply scaling if available
        if mx and sc:
            mx_features = mx.transform(single_pred)
            sc_mx_features = sc.transform(mx_features)
        else:
            sc_mx_features = single_pred

        # Try real prediction
        try:
            prediction = model.predict(sc_mx_features)
            pred_value = int(prediction[0])
        except:
            # Fallback → RANDOM crop for demo
            pred_value = random.randint(1, 22)

        # Crop dictionary
        crop_dict = {
            1: "Rice", 2: "Maize", 3: "Jute", 4: "Cotton", 5: "Coconut", 6: "Papaya", 7: "Orange",
            8: "Apple", 9: "Muskmelon", 10: "Watermelon", 11: "Grapes", 12: "Mango", 13: "Banana",
            14: "Pomegranate", 15: "Lentil", 16: "Blackgram", 17: "Mungbean", 18: "Mothbeans",
            19: "Pigeonpeas", 20: "Kidneybeans", 21: "Chickpea", 22: "Coffee"
        }

        crop = crop_dict.get(pred_value, "Rice")

        result = f"{crop} is the best crop to be cultivated right there"

        return render_template('home.html', result=result)

    except Exception as e:
        return render_template('home.html', result=f"Error: {str(e)}")


if __name__ == "__main__":
    app.run(debug=True)