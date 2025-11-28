from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/status')
def status():
    return jsonify({'service': 'online', 'version': '1.0'})

if __name__ == '__main__':
    app.run(debug=True)
