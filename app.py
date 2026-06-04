from flask import Flask
from redis import Redis

app = Flask(__name__)
redis = Redis(host='redis', port=6379)

@app.route('/')
def hello():
    redis.incr('hits')
    count = redis.get('hits')
    return 'This Compose/Flask demo has been viewed %s time(s).\n' % count

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)   
