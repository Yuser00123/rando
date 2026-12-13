from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

fact_url = "https://api.api-ninjas.com/v1/facts"
NINJA_API_KEY = os.environ.get('NINJA_API_KEY')
fact_headers = {
    'X-Api-Key': NINJA_API_KEY
}
fact_params = {
    'limit': 1,
    'safe': True
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/random-fact')
def random_fact():
    try:
        response = requests.get(fact_url, headers=fact_headers, params=fact_params)
        if response.status_code == 200:
            data = response.json()
            fact = data[0]['fact']
            return render_template('fact.html', fact=fact)
        else:
            data = response.json()
            text = data["error"]
            return render_template('error.html', error_message=text)
    except Exception as e:
        text = f"Error occurred: {str(e)}"
        return render_template('error.html', error_message=text) 
    


if __name__ == '__main__':
    app.run(debug=True)