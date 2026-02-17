from flask import Flask, render_template
from scrapper import news
app = Flask(__name__)

@app.route('/')
def home():

    return render_template ("news.html", news= news())


app.run(debug=True)
