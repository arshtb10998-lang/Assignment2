from flask import Flask, render_template
from datetime import datetime
from dotenv import load_dotenv
import os
import pymongo

load_dotenv()

MONGO_URI=os.getenv('MONGO_URI')

from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi


# Create a new client and connect to the server
client = MongoClient(MONGO_URI, server_api=ServerApi('1'))

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)

db = client.test
collection = db['flask_tutorial']

app = Flask(__name__)
@app.route('/')
def home():
    day_of_week= datetime.now().strftime('%A')
    
    return render_template('index.html', day_of_week=day_of_week)

@app.route('/add/<a>/<b>')

def name(a,b):

    answer= int(a)+ int(b)

    result={
        'ans':answer
    }

    return result
    

if __name__ == '__main__':
    app.run(debug=True)

