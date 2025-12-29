# Live RNG Predictor 🎯

A sophisticated web application for predicting Random Number Generator (RNG) patterns based on website URLs. This tool uses statistical analysis and pattern recognition to generate predictions from any website address.

## Features

- **Live Predictions**: Generate real-time predictions based on website URLs
- **Multiple Prediction Types**: 
  - Numbers (0-100)
  - Binary outcomes (Coin flip)
  - Dice rolls (1-6)
  - Color predictions
- **Sequence Generation**: Generate multiple predictions at once
- **Pattern Analysis**: Analyze RNG patterns with statistical insights
- **Beautiful UI**: Modern, responsive interface with real-time updates
- **Confidence Scoring**: See prediction confidence levels
- **Distribution Analysis**: Visualize value distributions and trends

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/brijeshpranesh-commits/Prediction-.git
cd Prediction-
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Starting the Application

1. Run the Flask server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Enter any website URL (e.g., `https://example.com`)

4. Choose a prediction type and click:
   - **Make Prediction**: Get a single prediction
   - **Generate Sequence**: Get multiple predictions
   - **Analyze Pattern**: Get statistical analysis

### API Endpoints

The application provides RESTful API endpoints:

#### Make Prediction
```bash
POST /api/predict
Content-Type: application/json

{
  "url": "https://example.com",
  "type": "number"  // Options: number, binary, dice, color
}
```

#### Generate Sequence
```bash
POST /api/live-predict
Content-Type: application/json

{
  "url": "https://example.com",
  "count": 10
}
```

#### Analyze Pattern
```bash
POST /api/analyze
Content-Type: application/json

{
  "url": "https://example.com"
}
```

#### Health Check
```bash
GET /api/health
```

## How It Works

1. **URL Seed Generation**: The application converts any website URL into a unique numerical seed using MD5 hashing
2. **Statistical Analysis**: Uses the seed to initialize RNG and analyzes patterns
3. **Prediction Algorithm**: Applies statistical methods including:
   - Moving averages for trend detection
   - Distribution analysis
   - Autocorrelation for randomness scoring
   - Confidence estimation based on seed characteristics
4. **Real-time Display**: Shows predictions with confidence levels and visual analytics

## Project Structure

```
Prediction-/
├── app.py                 # Flask application and API endpoints
├── predictor.py          # RNG prediction algorithms
├── templates/
│   └── index.html        # Frontend interface
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## Technologies Used

- **Backend**: Flask, Python
- **Frontend**: HTML5, CSS3, JavaScript
- **Data Analysis**: NumPy
- **API**: RESTful architecture
- **CORS**: Flask-CORS for cross-origin requests

## Features Explained

### Prediction Types

1. **Number (0-100)**: Predicts a value between 0 and 100
2. **Binary (Coin Flip)**: Predicts Heads or Tails
3. **Dice (1-6)**: Predicts a dice roll value
4. **Color**: Predicts from available colors (red, green, blue, yellow, purple)

### Analysis Metrics

- **Mean & Standard Deviation**: Central tendency and spread
- **Min/Max Values**: Range of predictions
- **Randomness Score**: Measures how random the sequence is (0-1)
- **Trend Detection**: Identifies increasing or decreasing patterns
- **Distribution**: Shows percentage distribution across value ranges

## Development

### Running in Development Mode

The application runs in debug mode by default for development:

```bash
python app.py
```

### Production Deployment

For production, use a WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Disclaimer

This tool is for educational and entertainment purposes only. RNG prediction is based on statistical analysis and pattern recognition, not on actual randomness exploitation. The accuracy of predictions depends on various factors and should not be used for gambling or critical decision-making.

## Support

For issues, questions, or contributions, please open an issue on GitHub.

---

**Made with ❤️ for the RNG prediction community**
