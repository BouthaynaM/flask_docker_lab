from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '<h1>Hello from Docker Container!</h1><p>Lab 5 - Docker and Containers</p>'

@app.route('/about')
def about():
    return '<h1>About Page</h1><p>This Flask app is running in a Docker container</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
