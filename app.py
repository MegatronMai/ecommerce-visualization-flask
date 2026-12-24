import os
from pathlib import Path
from flask import Flask, render_template, send_from_directory, jsonify
app=Flask(__name__)
BASE=Path(__file__).resolve().parent
@app.route('/')
def index(): return render_template('index.html')
@app.route('/static-charts')
def static_charts(): return render_template('static_charts.html')
@app.route('/interactive')
def interactive(): return render_template('interactive.html')
@app.route('/conclusions')
def conclusions(): return render_template('conclusions.html')
@app.route('/charts')
def charts(): return send_from_directory(BASE/'static','interactive_charts.html')
@app.route('/health')
def health(): return jsonify(status='ok', service='ecommerce-visualization')
if __name__=='__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=False)
