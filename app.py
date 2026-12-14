from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

fact_url = "https://api.api-ninjas.com/v1/facts"
NINJA_API_KEY = os.environ.get('NINJA_API_KEY')

joke_url = "https://api.api-ninjas.com/v1/jokes"

def render_error(error_message):
    return render_template('error.html', error_message=error_message)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/random-fact')
def random_fact():
    try:
        fact_headers = {
            'X-Api-Key': NINJA_API_KEY
        }
        response = requests.get(fact_url, headers=fact_headers)
        if response.status_code == 200:
            data = response.json()
            fact = data[0]['fact']
            return render_template('fact.html', fact=fact)
        else:
            data = response.json()
            text = data["error"]
            return render_error(text)
    except Exception as e:
        text = f"Error occurred: {str(e)}"
        return render_error(text)
    
@app.route('/random-joke')
def random_joke():
    try:
        joke_headers = {
            'X-Api-Key': NINJA_API_KEY
        }
        response = requests.get(joke_url, headers=joke_headers)
        if response.status_code == 200:
            data = response.json()
            joke = data[0]['joke']
            return render_template('joke.html', joke=joke)
        else:
            data = response.json()
            text = data["error"]
            return render_error(text)
    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

if __name__ == '__main__':
    app.run(debug=True)