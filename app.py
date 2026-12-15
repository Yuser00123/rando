from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

fact_url = "https://api.api-ninjas.com/v1/facts"
NINJA_API_KEY = os.environ.get('NINJA_API_KEY')

joke_url = "https://api.api-ninjas.com/v1/jokes"

quote_url = os.environ.get('QUOTE_URL')
API_VERSE_KEY = os.environ.get('API_VERSE_KEY')

advice_url = "https://api.adviceslip.com/advice"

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

@app.route('/random-quote')
def random_quote():
    try:
        quote_headers = {
            'x-api-key': API_VERSE_KEY
        }
        response = requests.get(quote_url, headers=quote_headers)
        if response.status_code == 200:
            data = response.json()
            quote = data['quote']
            author = data['author']
            return render_template('quote.html', quote=quote, author=author)
        else:
            data = response.json()
            error_reason = data['detail']
            return render_error(error_reason)
    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

@app.route('/random-advice')
def random_advice():
    try:
        response = requests.get(advice_url)
        if response.status_code == 200:
            data = response.json()
            advice = data['slip']['advice']
            return render_template('advice.html', advice=advice)
        else:
            data = response.json()
            text = data['message']['text']
            return render_error(text)
    except Exception as e:
        text =f"Error occured: {str(e)}"
        return render_error(text)

if __name__ == '__main__':
    app.run(debug=True)