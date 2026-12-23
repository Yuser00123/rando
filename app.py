from flask import Flask, render_template, request
import requests
import os
import random
import urllib

app = Flask(__name__)

fact_url = "https://api.api-ninjas.com/v1/facts"
NINJA_API_KEY = os.environ.get('NINJA_API_KEY')

joke_url = "https://api.api-ninjas.com/v1/jokes"

quote_url = os.environ.get('QUOTE_URL')
API_VERSE_KEY = os.environ.get('API_VERSE_KEY')

advice_url = "https://api.adviceslip.com/advice"

places_name_url = "https://user-cdn.hackclub-assets.com/01a27d25-db8d-7fe6-b664-4fd0c055b017/place_names%20%281%29.json"
places_detail_url = "https://en.wikipedia.org/api/rest_v1/page/summary/"

food_url = "https://www.themealdb.com/api/json/v1/1/random.php"

ai_api_url = "https://openrouter.ai/api/v1/chat/completions"
AI_API_KEY = os.environ.get('AI_API_KEY')

question_url = "https://api.api-ninjas.com/v1/trivia"
NEWS_API = os.environ.get('NEWS_API')

video_url = "https://www.youtube.com/embed/"
video_id_url = "https://cdn.hackclub.com/01a2a168-e2ac-7c38-9052-a73e31b147e7/embed_ids.json"

song_url = "https://api.freetouse.com/v3/music/tracks/all?limit=1&order=random"

question_headers = {
    'X-Api-Key': NINJA_API_KEY
}

ai_headers = {
    'Authorization': f"Bearer {AI_API_KEY}"
}

ai_params = {
    'model': 'openrouter/free',
    'messages': [
        {
            'role': 'system',
            'content': 'You have to give normal and casual and doable tasks. Always use plain english for output. Your given task should not exceed 400 words. Also don\'t use asteriks(*) also in the output only plain english words. The task could be completed by teenager.'
        },
        {
            'role': 'user',
            'content': 'Give me a random doable task.'
        }
    ],
    'max_tokens': 3000,
    'temperature': 0.7
}

month_days = {
    '1': 31,
    '2': 28,
    '3': 31,
    '4': 30,
    '5': 31,
    '6': 30,
    '7': 31,
    '8': 31,
    '9': 30,
    '10': 31,
    '11': 30,
    '12': 31
}

months = {
    '1': 'January',
    '2': 'February',
    '3': 'March',
    '4': 'April',
    '5': 'May',
    '6': 'June',
    '7': 'July',
    '8': 'August',
    '9': 'September',
    '10': 'October',
    '11': 'November',
    '12': 'December'
}

wiki_headers = {'User-Agent': 'Rando/1.0 (https://rando-rosy.vercel.app/)'}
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
        response = requests.get(fact_url, headers=fact_headers, timeout=10)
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
        response = requests.get(joke_url, headers=joke_headers, timeout=10)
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
        response = requests.get(quote_url, headers=quote_headers, timeout=10)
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
        response = requests.get(advice_url, timeout=10)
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

@app.route('/random-place')
def randomized_place():
    try:
        place_response = requests.get(places_name_url, timeout=10)
        if place_response.status_code == 200:
            place_data = place_response.json()
            random_place = place_data[random.randint(0, len(place_data)-1)]
            try:
                place_detail_response = requests.get(places_detail_url + urllib.parse.quote(random_place, safe=''), headers=wiki_headers, timeout=10)
                if place_detail_response.status_code == 200:
                    place_detail_data = place_detail_response.json()
                    place_title = place_detail_data['title']
                    place_image = place_detail_data['originalimage']['source']
                    place_description = place_detail_data['extract']
                    place_wikipedia_content = place_detail_data['content_urls']['desktop']['page']
                    return render_template('place.html', place_name=place_title, description=place_description, img_url=place_image, wikipedia_url=place_wikipedia_content)
                else:
                    data = place_detail_response.json()
                    text = f"Error {data['status']}: {data['type']}"
                    return render_error(text)
            except Exception as e:
                text = f"Error occured: {str(e)}"
                return render_error(text)
        else:
            data = place_response.json()
            text = str(data)
            return render_error(text)
    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

@app.route('/random-number')
def random_number_page():
    return render_template('number.html', hid_or_shw='hide')

@app.route('/random-num', methods=['POST'])
def rand_num():
        min_num = int(request.form['min'].strip())
        max_num = int(request.form['max'].strip())
        if min_num < max_num:
            random_number = random.randint(min_num, max_num)
            return render_template('number.html', hid_or_shw='show', random_number=random_number)
        elif min_num == max_num:
            return render_template('number.html', hid_or_show='show', random_number=min_num)
        else:
            text = f"Error: Min_num({min_num}) cannot be greater than max_num({max_num})."
            return render_error(text)
    
@app.route('/random-date')
def random_date():
    random_month = random.randint(1, 12)
    random_date = random.randint(1, month_days[str(random_month)])
    day_url = f"https://today.zenquotes.io/api/{random_month}/{random_date}"
    try:
        response = requests.get(day_url, timeout=50)
        if response.status_code == 200:
            data = response.json()
            random_data_list = data['data']['Events']
            random_event_data = random_data_list[random.randint(0, len(random_data_list)-1)]
            description = random_event_data['text']
            year = description.split(' ')[0]
            chose_date = str(random_date) + ' ' + months[str(random_month)] + ' ' + year
            return render_template('date.html', description=description, date=chose_date)
        else:
            data = response.json()
            text = str(data)
            return render_error(text)

    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

@app.route('/random-food')
def random_food():
    try:
        response = requests.get(food_url)
        if response.status_code == 200:
            res_data = response.json()
            data = res_data['meals']
            food_name = data[0]['strMeal']
            food_country = data[0]['strCountry']
            food_recipe_raw = data[0]['strInstructions']
            splitted_recipe = food_recipe_raw.split()
            food_recipe = " ".join(splitted_recipe)
            food_image_raw = data[0]['strMealThumb']
            food_image_splitted = food_image_raw.split('\\')
            food_image = ''.join(food_image_splitted)
            ing_str = 'strIngredient'
            ingredients = []
            for i in range(1, 21):
                if data[0][ing_str + str(i)] != "":
                    ingredients.append(data[0][ing_str + str(i)])
                else:
                    break
            mes_str = 'strMeasure'
            measures = []
            for i in range(1, len(ingredients)+1):
                measures.append(data[0][mes_str + str(i)])

            ingredients_with_measurements = []
            for i in range(0, len(measures)):
                ingredients_with_measurements.append(ingredients[i] + " - " + measures[i])
            final_ing_string = ", ".join(ingredients_with_measurements)
            return render_template('food.html', food_name=food_name, origin=food_country, recipe=food_recipe.capitalize(), food_image=food_image, ingredients=final_ing_string)
        else:
            data = response.json()
            return render_error(str(data))
    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

@app.route('/random-task')
def random_task():
    try:
        response = requests.post(ai_api_url, headers=ai_headers, json=ai_params)
        if response.status_code == 200:
            data = response.json()
            task = data['choices'][0]['message']['content']
            return render_template('task.html', task=task)
        else:
            data = response.json()
            error_text = str(data['error'])
            return render_error(error_text)
    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

@app.route('/random-question')
def random_question():
    try:
        response = requests.get(question_url, headers=question_headers)
        if response.status_code == 200:
            data = response.json()
            question = data[0]['question']
            answer = data[0]['answer'].strip().lower()
            return render_template('question.html', question=question, answer=answer)
        else:
            data = response.json()
            error_t = data['error']
            return render_error(error_t)
    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

@app.route('/random-news')
def random_news():
    news_headers = {
        'Authorization': f"Bearer {NEWS_API}" 
    }
    random_int = random.randint(1, 50)
    news_url = f"https://api.currentsapi.services/v1/search?keywords=technology&language=en&page_number={random_int}&page_size=1&has_image=true"
    try:
        response = requests.get(news_url, headers=news_headers)
        if response.status_code == 200:
            data = response.json()
            title = data['news'][0]['title']
            description = data['news'][0]['description']
            read_more = data['news'][0]['url']
            image_u = data['news'][0]['image']
            return render_template('news.html', title=title, description=description, read_more=read_more, image_url=image_u)
        else:
            data = response.json()
            text = f"Error {data['status']}: {data['message']}"
            return render_error(text)
    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

@app.route('/random-image')
def random_image():
    img_url = "https://picsum.photos/200/300"
    return render_template('image.html', imgurl=img_url)

@app.route('/random-video')
def random_video():
    try:
        response = requests.get(video_id_url)
        if response.status_code == 200:
            data = response.json()
            random_id = data[random.randint(1, 1420)]
            final_url = video_url + random_id
            return render_template('video.html', yt_url=final_url)
        else:
            error_t = "There is an error in fetching video id...Please try again later"
            return render_error(error_t)
    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

@app.route('/random-song')
def random_song():
    try:
        response = requests.get(song_url)
        if response.status_code == 200:
            data = response.json()
            title = data["data"][0]["title"]
            genre = data["data"][0]["genre"]
            mp3 = data["data"][0]["files"]["mp3"]
            thumbnail = data["data"][0]["thumbnails"]["lg"]
            return render_template('song.html', title=title, genre=genre, mp3=mp3, thumbnail=thumbnail)
        else:
            data = response.json()
            error_text = data["error"]["message"]
            return render_error(error_text)
    except Exception as e:
        text = f"Error occured: {str(e)}"
        return render_error(text)

if __name__ == '__main__':
    app.run(debug=True)