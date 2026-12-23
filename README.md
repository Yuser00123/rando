# RANDO
It is a website in which you will get random things like random facts, random quotes, ramdom places and more random things.

![ss](https://cdn.hackclub.com/01a2a3fc-e4bc-7ba6-8027-d2900fbbacce/rando-rosy.vercel.app-2026-12-16-2336.png)

## SETUP
First clone this repo by running,
```
git clone https://github.com/Yuser00123/rando
```
Then go to project folder by running,
```
cd rando
```
Then install required libraries by running,
```
pip install -r requirements.txt
```
Then set all the environment variables in .env file. There are 5 env vars to set:-
1) NINJA_API_KEY - You can find it [here](https://api-ninjas.com/profile)
2) QUOTE_URL - For this you have to host [this project](https://github.com/Yuser00123/random-quote-api)
3) API_VERSE_KEY - Get it from above project when you host it
4) AI_API_KEY - Get it from [here](https://openrouter.ai/docs/api/api-reference/api-keys/create-a-new-api-key)
5) NEWS_API - Get it from [here](https://currentsapi.services/en/profile#tokens)

After all the env vars are set then run,
```
python app.py
```
Then open http://127.0.0.1:5000 on your browser.

## FEATURES
- It has 14 random things
- It has robust error handling
- It has unique background color for every page
- It is good for timepass

## LIVE DEMO
For live demo [click here](https://rando-rosy.vercel.app/)