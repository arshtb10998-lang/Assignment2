from flask import Flask, render_template
from datetime import datetime

app = Flask('__name__')
@app.route('/')
def know():
    day_of_week = datetime.now().strftime('%A')
    
    return render_template('index.html', day_of_week=day_of_week)
    
if __name__ == '__main__':
    app.run(debug=True)