"""
Flask API Server for AI Risk Detection Service
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from risk_detector import RiskDetector
import os
from datetime import datetime
import logging
import re

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app, origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002", "http://localhost:3003"])

# Initialize rate limiter
limiter = Limiter(
    key_func=get_remote_address,
    app=app,
    default_limits=["100 per hour", "10 per minute"]
)

# Initialize risk detector
risk_detector = RiskDetector()

# Security headers
@app.after_request
def after_request(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    return response

# Input validation functions
def validate_ethereum_address(address):
    """Validate Ethereum address format"""
    if not address or not isinstance(address, str):
        return False
    pattern = r'^0x[a-fA-F0-9]{40}$'
    return re.match(pattern, address) is not None

def validate_transaction_data(data):
    """Validate transaction data"""
    errors = []
    
    # Validate 'to' address
    if 'to' not in data:
        errors.append("Missing 'to' field")
    elif not validate_ethereum_address(data['to']):
        errors.append("Invalid Ethereum address format")
    
    # Validate 'value'
    if 'value' not in data:
        errors.append("Missing 'value' field")
    else:
        try:
            value = int(str(data['value']))
            if value < 0:
                errors.append("Value cannot be negative")
            if value > 10**21:  # 1000 ETH in wei
                errors.append("Value exceeds reasonable limits")
        except (ValueError, TypeError):
            errors.append("Invalid value format")
    
    # Validate optional fields
    if 'gas_price' in data:
        try:
            gas_price = float(data['gas_price'])
            if gas_price < 0 or gas_price > 1000:  # Reasonable gas price limits
                errors.append("Gas price out of reasonable range")
        except (ValueError, TypeError):
            errors.append("Invalid gas price format")
    
    if 'data' in data and data['data']:
        if not isinstance(data['data'], str) or not data['data'].startswith('0x'):
            errors.append("Invalid data format - must be hex string starting with 0x")
    
    return errors


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "AI Risk Detection"
    })


@app.route('/api/detect-risk', methods=['POST'])
def detect_risk():
    """
    Detect risk for a transaction
    
    Expected JSON payload:
    {
        "to": "0x...",
        "value": "1000000000000000000",  // in wei
        "data": "0x...",
        "gas_price": 30,  // in gwei
        "timestamp": 1234567890  // optional, unix timestamp
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        # Log the incoming request for debugging
        logger.info(f"Risk detection request: {data}")
        
        # Validate and clean data
        validation_errors = validate_transaction_data(data)
        if validation_errors:
            logger.warning(f"Validation errors: {validation_errors}")
            return jsonify({
                "error": "Validation failed",
                "details": validation_errors
            }), 400
        
        # Convert value to integer if string
        if isinstance(data['value'], str):
            try:
                data['value'] = int(float(data['value']))
            except (ValueError, TypeError):
                return jsonify({"error": "Invalid value format - must be a number"}), 400
        
        # Add timestamp if not provided
        if 'timestamp' not in data:
            data['timestamp'] = datetime.now().timestamp()
        
        # Detect risk
        risk_assessment = risk_detector.detect_risk(data)
        
        logger.info(f"Risk detection completed: {risk_assessment['risk_level']}")
        
        return jsonify(risk_assessment)
    
    except Exception as e:
        logger.error(f"Error in risk detection: {str(e)}")
        return jsonify({"error": f"Internal server error: {str(e)}"}), 500


@app.route('/api/batch-detect', methods=['POST'])
def batch_detect_risk():
    """
    Detect risk for multiple transactions
    
    Expected JSON payload:
    {
        "transactions": [
            {
                "to": "0x...",
                "value": "1000000000000000000",
                "data": "0x...",
                ...
            },
            ...
        ]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'transactions' not in data:
            return jsonify({"error": "No transactions provided"}), 400
        
        results = []
        for tx in data['transactions']:
            # Convert value to integer if string
            if isinstance(tx.get('value'), str):
                tx['value'] = int(tx['value'])
            
            # Add timestamp if not provided
            if 'timestamp' not in tx:
                tx['timestamp'] = datetime.now().timestamp()
            
            risk_assessment = risk_detector.detect_risk(tx)
            results.append({
                "transaction": {
                    "to": tx.get('to'),
                    "value": str(tx.get('value')),
                },
                "risk_assessment": risk_assessment
            })
        
        return jsonify({"results": results})
    
    except Exception as e:
        logger.error(f"Error in batch risk detection: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get statistics about the risk detection system"""
    try:
        stats = risk_detector.get_statistics()
        return jsonify(stats)
    
    except Exception as e:
        logger.error(f"Error getting statistics: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/train', methods=['POST'])
def train_model():
    """
    Manually trigger model retraining
    
    Expected JSON payload (optional):
    {
        "historical_transactions": [...]
    }
    """
    try:
        data = request.get_json()
        
        # If historical transactions provided, add them to history
        if data and 'historical_transactions' in data:
            for tx in data['historical_transactions']:
                if isinstance(tx.get('value'), str):
                    tx['value'] = int(tx['value'])
                if 'timestamp' not in tx:
                    tx['timestamp'] = datetime.now().timestamp()
                risk_detector.transaction_history.append(tx)
        
        # Retrain model
        risk_detector._retrain_model()
        
        return jsonify({
            "status": "success",
            "message": "Model retrained successfully",
            "transactions_used": len(risk_detector.transaction_history)
        })
    
    except Exception as e:
        logger.error(f"Error in model training: {str(e)}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/thresholds', methods=['GET'])
def get_thresholds():
    """Get current risk detection thresholds"""
    return jsonify({
        "high_value_threshold_eth": risk_detector.HIGH_VALUE_THRESHOLD,
        "medium_value_threshold_eth": risk_detector.MEDIUM_VALUE_THRESHOLD,
        "high_frequency_threshold": risk_detector.HIGH_FREQUENCY_THRESHOLD,
        "suspicious_time_windows": risk_detector.SUSPICIOUS_TIME_WINDOWS
    })


@app.route('/api/thresholds', methods=['PUT'])
def update_thresholds():
    """
    Update risk detection thresholds
    
    Expected JSON payload:
    {
        "high_value_threshold_eth": 10,
        "medium_value_threshold_eth": 1,
        "high_frequency_threshold": 10
    }
    """
    try:
        data = request.get_json()
        
        if 'high_value_threshold_eth' in data:
            risk_detector.HIGH_VALUE_THRESHOLD = float(data['high_value_threshold_eth'])
        
        if 'medium_value_threshold_eth' in data:
            risk_detector.MEDIUM_VALUE_THRESHOLD = float(data['medium_value_threshold_eth'])
        
        if 'high_frequency_threshold' in data:
            risk_detector.HIGH_FREQUENCY_THRESHOLD = int(data['high_frequency_threshold'])
        
        return jsonify({
            "status": "success",
            "message": "Thresholds updated successfully",
            "new_thresholds": {
                "high_value_threshold_eth": risk_detector.HIGH_VALUE_THRESHOLD,
                "medium_value_threshold_eth": risk_detector.MEDIUM_VALUE_THRESHOLD,
                "high_frequency_threshold": risk_detector.HIGH_FREQUENCY_THRESHOLD
            }
        })
    
    except Exception as e:
        logger.error(f"Error updating thresholds: {str(e)}")
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV', 'development') == 'development'
    
    logger.info(f"Starting AI Risk Detection Server on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
