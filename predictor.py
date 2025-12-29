import random
import numpy as np
from collections import deque
import hashlib

class RNGPredictor:
    """
    RNG Predictor using statistical analysis and pattern recognition
    """
    
    def __init__(self):
        self.history = deque(maxlen=1000)
        self.patterns = {}
        
    def predict(self, seed, prediction_type='number'):
        """
        Generate a prediction based on seed
        
        Args:
            seed: Numerical seed derived from URL
            prediction_type: Type of prediction (number, binary, color, etc.)
        
        Returns:
            Dictionary containing prediction details
        """
        random.seed(seed)
        
        if prediction_type == 'number':
            # Predict next number (0-100)
            predicted_value = random.randint(0, 100)
            confidence = self._calculate_confidence(seed)
            
            return {
                'type': 'number',
                'value': predicted_value,
                'confidence': confidence,
                'range': [0, 100]
            }
        
        elif prediction_type == 'binary':
            # Predict binary outcome (0 or 1)
            predicted_value = random.choice([0, 1])
            confidence = self._calculate_confidence(seed)
            
            return {
                'type': 'binary',
                'value': predicted_value,
                'label': 'Heads' if predicted_value == 1 else 'Tails',
                'confidence': confidence
            }
        
        elif prediction_type == 'color':
            # Predict color outcome
            colors = ['red', 'green', 'blue', 'yellow', 'purple']
            predicted_value = random.choice(colors)
            confidence = self._calculate_confidence(seed)
            
            return {
                'type': 'color',
                'value': predicted_value,
                'confidence': confidence,
                'options': colors
            }
        
        elif prediction_type == 'dice':
            # Predict dice roll (1-6)
            predicted_value = random.randint(1, 6)
            confidence = self._calculate_confidence(seed)
            
            return {
                'type': 'dice',
                'value': predicted_value,
                'confidence': confidence,
                'range': [1, 6]
            }
        
        else:
            # Default to number prediction
            return self.predict(seed, 'number')
    
    def generate_sequence(self, seed, count=10):
        """
        Generate a sequence of predictions
        
        Args:
            seed: Numerical seed
            count: Number of predictions to generate
        
        Returns:
            List of predictions
        """
        random.seed(seed)
        sequence = []
        
        for i in range(count):
            # Use modified seed for each prediction
            modified_seed = seed + i * 1000
            random.seed(modified_seed)
            
            value = random.randint(0, 100)
            sequence.append({
                'index': i + 1,
                'value': value,
                'timestamp': i
            })
        
        return sequence
    
    def analyze_pattern(self, seed):
        """
        Analyze patterns in RNG sequence
        
        Args:
            seed: Numerical seed
        
        Returns:
            Dictionary containing analysis results
        """
        random.seed(seed)
        
        # Generate sample sequence
        sample_size = 100
        sequence = [random.randint(0, 100) for _ in range(sample_size)]
        
        # Calculate statistics
        mean_value = np.mean(sequence)
        std_dev = np.std(sequence)
        min_value = min(sequence)
        max_value = max(sequence)
        
        # Detect patterns
        increasing_trend = self._detect_trend(sequence, 'increasing')
        decreasing_trend = self._detect_trend(sequence, 'decreasing')
        
        # Calculate distribution
        distribution = self._calculate_distribution(sequence)
        
        return {
            'statistics': {
                'mean': round(mean_value, 2),
                'std_dev': round(std_dev, 2),
                'min': min_value,
                'max': max_value,
                'sample_size': sample_size
            },
            'trends': {
                'increasing': increasing_trend,
                'decreasing': decreasing_trend
            },
            'distribution': distribution,
            'randomness_score': self._calculate_randomness_score(sequence)
        }
    
    def _calculate_confidence(self, seed):
        """
        Calculate prediction confidence based on seed characteristics
        
        Args:
            seed: Numerical seed
        
        Returns:
            Confidence score (0-1)
        """
        # Use seed properties to estimate confidence
        seed_str = str(seed)
        digit_variance = np.var([int(d) for d in seed_str])
        
        # Normalize to 0-1 range
        confidence = min(0.5 + (digit_variance / 20), 0.95)
        confidence = max(confidence, 0.3)
        
        return round(confidence, 2)
    
    def _detect_trend(self, sequence, trend_type):
        """
        Detect trends in sequence
        
        Args:
            sequence: List of values
            trend_type: 'increasing' or 'decreasing'
        
        Returns:
            Boolean indicating if trend exists
        """
        if len(sequence) < 3:
            return False
        
        # Use moving average to smooth data
        window_size = 5
        if len(sequence) < window_size:
            window_size = len(sequence)
        
        moving_avg = []
        for i in range(len(sequence) - window_size + 1):
            window = sequence[i:i + window_size]
            moving_avg.append(sum(window) / window_size)
        
        if len(moving_avg) < 2:
            return False
        
        # Check trend
        if trend_type == 'increasing':
            return moving_avg[-1] > moving_avg[0]
        elif trend_type == 'decreasing':
            return moving_avg[-1] < moving_avg[0]
        
        return False
    
    def _calculate_distribution(self, sequence):
        """
        Calculate distribution of values
        
        Args:
            sequence: List of values
        
        Returns:
            Dictionary with distribution data
        """
        bins = [0, 25, 50, 75, 100]
        distribution = {
            '0-25': 0,
            '26-50': 0,
            '51-75': 0,
            '76-100': 0
        }
        
        for value in sequence:
            if value <= 25:
                distribution['0-25'] += 1
            elif value <= 50:
                distribution['26-50'] += 1
            elif value <= 75:
                distribution['51-75'] += 1
            else:
                distribution['76-100'] += 1
        
        # Convert to percentages
        total = len(sequence)
        for key in distribution:
            distribution[key] = round((distribution[key] / total) * 100, 1)
        
        return distribution
    
    def _calculate_randomness_score(self, sequence):
        """
        Calculate randomness score of sequence
        
        Args:
            sequence: List of values
        
        Returns:
            Randomness score (0-1)
        """
        if len(sequence) < 2:
            return 0.5
        
        # Calculate autocorrelation
        mean_val = np.mean(sequence)
        variance = np.var(sequence)
        
        if variance == 0:
            return 0.0
        
        # Simple autocorrelation at lag 1
        autocorr = 0
        for i in range(len(sequence) - 1):
            autocorr += (sequence[i] - mean_val) * (sequence[i + 1] - mean_val)
        
        autocorr = autocorr / ((len(sequence) - 1) * variance)
        
        # Convert to randomness score (lower autocorr = more random)
        randomness = 1 - abs(autocorr)
        
        return round(max(0, min(1, randomness)), 2)
