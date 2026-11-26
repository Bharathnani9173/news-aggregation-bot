from flask import Flask, render_template, jsonify, request
import requests

print("Importing modules...")  # Debug line

app = Flask(__name__)

print("Flask app created...")  # Debug line

# Replace with your NewsAPI key (get it from newsapi.org)
API_KEY = '4ff6f074ce9b4e6ab54649aa53ae10bc'

@app.route('/')
def index():
    print("Rendering index.html...")  # Debug line
    return render_template('index.html')

@app.route('/news', methods=['GET'])
def get_news():
    category = request.args.get('category', 'general')
    NEWS_API_URL = f'https://newsapi.org/v2/top-headlines?country=us&category={category}&apiKey={API_KEY}'
    print(f"Fetching news from: {NEWS_API_URL}")  # Debug log
    try:
        response = requests.get(NEWS_API_URL)
        print(f"NewsAPI response status: {response.status_code}")  # Debug log
        data = response.json()
        print(f"NewsAPI response data: {data}")  # Debug log
        if data['status'] == 'ok':
            # Use content if description is missing
            for article in data['articles']:
                if not article.get('description') and article.get('content'):
                    article['description'] = article['content'].split('[+')[0]  # Remove "[+xxx chars]" suffix
            return jsonify(data['articles'])
        else:
            return jsonify({'error': 'Failed to fetch news from NewsAPI'}), 500
    except Exception as e:
        print(f"Error fetching news: {str(e)}")  # Debug log
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting Flask server on port 5000...")
    app.run(debug=True, port=5000)