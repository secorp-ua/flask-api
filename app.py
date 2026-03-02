from flask import Flask, jsonify

app = Flask(__name__)

@app.before_request
def log_request():
    from flask import request
    print(f"{request.method} {request.path}")

@app.route('/')
def hello():
    return jsonify({"message": "Hello, DevOps!"})

@app.route('/info')
def info():
    return jsonify({
        "version": "1.0.0",
        "author": "Ваше Ім'я"
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})

@app.route('/api/environment')
def environment():
    return jsonify({
        "app": "QuizMaster",
        "env": "development",
        "node": "20.x",
        "developer": "o.harbarchuk"
    })

@app.route('/api/info')
def api_info():
    return jsonify({
        "name": "QuizMaster",
        "description": "info інформація",
        "maintainer": "o.harbarchuk"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
