from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h1>Hello from Docker! 🐳</h1>
    <p>This Flask app is running inside a Docker container.</p>
    <p>Built by Lokesh Reddy — DevOps Learning</p>
    '''

@app.route('/health')
def health():
    return {"status": "OK", "message": "App is running!"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
