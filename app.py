import pandas as pd  # Add this at the top
from flask import Flask, render_template

app = Flask(__name__)

# --- LOAD DATASET HERE ---
# This looks for the file 'food_coded.csv' in your main folder
try:
    df = pd.read_csv('food_coded.csv')
    print("Dataset loaded successfully!")
except Exception as e:
    print(f"Error loading dataset: {e}")
# -------------------------

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

# --- DASHBOARD ROUTES ---
@app.route('/dashboard1')
def d1():
    return render_template('dashboard1.html')

@app.route('/dashboard2')
def d2():
    return render_template('dashboard2.html')

@app.route('/dashboard3')
def d3():
    return render_template('dashboard3.html')

@app.route('/dashboard4')
def d4():
    return render_template('dashboard4.html')

# --- STORY ROUTES ---
@app.route('/story1')
def s1():
    return render_template('story1.html')

@app.route('/story2')
def s2():
    return render_template('story2.html')

@app.route('/story3')
def s3():
    return render_template('story3.html')

@app.route('/story4')
def s4():
    return render_template('story4.html')

@app.route('/story5')
def s5():
    return render_template('story5.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000, use_reloader=False)