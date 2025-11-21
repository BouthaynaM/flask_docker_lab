from flask import Flask
import time

app = Flask(__name__)


cache = {}

@app.route('/')
def hello():
    if 'home' in cache:
        if time.time() - cache['home']['time'] <= 600:
            return cache['home']['html']

    html = '<h1>Hello from Docker Container!</h1><p>Lab 6 - Docker Compose with Caching</p>'
    cache['home'] = {'html': html, 'time': time.time()}
    return html

@app.route('/about')
def about():
    if 'about' in cache:
        if time.time() - cache['about']['time'] <= 600:
            return cache['about']['html']

    html = '<h1>About Page</h1><p>This Flask app is running in a Docker container with caching</p>'
    cache['about'] = {'html': html, 'time': time.time()}
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
