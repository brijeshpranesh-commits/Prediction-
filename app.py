from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import random
import time
from datetime import datetime
import hashlib
import re
from predictor import RNGPredictor

app = Flask(__name__)
CORS(app)

# Initialize predictor
predictor = RNGPredictor()

def extract_seed_from_url(url):
    """Extract a numerical seed from URL for prediction"""
    # Create a hash from the URL to use as seed
    url_hash = hashlib.md5(url.encode()).hexdigest()
    seed = int(url_hash[:8], 16)
    return seed

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    """Generate predictions based on website URL"""
    try:
        data = request.get_json()
        website_url = data.get('url', '')
        prediction_type = data.get('type', 'number')
        
        if not website_url:
            return jsonify({'error': 'Website URL is required'}), 400
        
        # Validate URL format
        url_pattern = re.compile(
            r'^https?://'  # http:// or https://
            r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
            r'localhost|'  # localhost...
            r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
            r'(?::\d+)?'  # optional port
            r'(?:/?|[/?]\S+)$', re.IGNORECASE)
        
        if not url_pattern.match(website_url):
            return jsonify({'error': 'Invalid URL format'}), 400
        
        # Extract seed from URL
        seed = extract_seed_from_url(website_url)
        
        # Generate prediction
        prediction = predictor.predict(seed, prediction_type)
        
        return jsonify({
            'success': True,
            'url': website_url,
            'prediction': prediction,
            'timestamp': datetime.now().isoformat(),
            'seed': seed
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/live-predict', methods=['POST'])
def live_predict():
    """Generate live predictions with streaming data"""
    try:
        data = request.get_json()
        website_url = data.get('url', '')
        count = data.get('count', 10)
        
        if not website_url:
            return jsonify({'error': 'Website URL is required'}), 400
        
        seed = extract_seed_from_url(website_url)
        predictions = predictor.generate_sequence(seed, count)
        
        return jsonify({
            'success': True,
            'url': website_url,
            'predictions': predictions,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analyze', methods=['POST'])
def analyze():
    """Analyze patterns in RNG sequences"""
    try:
        data = request.get_json()
        website_url = data.get('url', '')
        
        if not website_url:
            return jsonify({'error': 'Website URL is required'}), 400
        
        seed = extract_seed_from_url(website_url)
        analysis = predictor.analyze_pattern(seed)
        
        return jsonify({
            'success': True,
            'url': website_url,
            'analysis': analysis,
            'timestamp': datetime.now().isoformat()
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
