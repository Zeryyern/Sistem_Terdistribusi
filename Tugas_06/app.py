from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Simulated blog data
posts = [
    {
        "id": 1,
        "title": "Welcome to My Blog",
        "date": "October 9, 2025",
        "author": "Zeryyern Awwerl",
        "content": "This is my first post, built with Flask and Docker! Explore how containerization makes deployment simple and reliable."
    },
    {
        "id": 2,
        "title": "Docker + Flask = Perfect Combo",
        "date": "October 8, 2025",
        "author": "Zeryyern Awwerl",
        "content": "By combining Flask with Docker, developers can ensure consistent environments and easy deployment anywhere."
    },
    {
        "id": 3,
        "title": "Next Steps in My Journey",
        "date": "October 6, 2025",
        "author": "Zeryyern Awwerl",
        "content": "Next, I’ll add a database for dynamic post management and user comments. Stay tuned!"
    }
]

@app.route('/')
def home():
    return render_template("index.html", posts=posts)

@app.route('/api/posts')
def api_posts():
    return jsonify(posts)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
