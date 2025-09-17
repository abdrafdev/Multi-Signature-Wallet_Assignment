"""
AI Risk Detection System for Multi-Signature Wallet
Combines machine learning (Isolation Forest) with rule-based detection
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib
import json
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import os


class RiskDetector:
    """
    Risk Detection system that combines ML-based anomaly detection with rule-based checks
    """
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.transaction_history = []
        self.model_path = "models/risk_model.pkl"
        self.scaler_path = "models/scaler.pkl"
        
        # Risk thresholds
        self.HIGH_VALUE_THRESHOLD = 10  # ETH
        self.MEDIUM_VALUE_THRESHOLD = 1  # ETH
        self.HIGH_FREQUENCY_THRESHOLD = 10  # transactions per hour
        self.SUSPICIOUS_TIME_WINDOWS = [(0, 4), (23, 24)]  # Suspicious hours (midnight to 4 AM)
        
        # Initialize or load model
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize or load the ML model"""
        if os.path.exists(self.model_path) and os.path.exists(self.scaler_path):
            self.model = joblib.load(self.model_path)
            self.scaler = joblib.load(self.scaler_path)
            print("Loaded existing model")
        else:
            # Initialize with default Isolation Forest
            self.model = IsolationForest(
                contamination=0.1,  # Expect 10% of transactions to be anomalous
                random_state=42,
                n_estimators=100
            )
            print("Created new model")
    
    def extract_features(self, transaction: Dict) -> np.ndarray:
        """
        Extract features from a transaction for ML model
        
        Features:
        - value_in_eth: Transaction amount in ETH
        - hour_of_day: Hour when transaction was created (0-23)
        - day_of_week: Day of the week (0-6)
        - gas_price_gwei: Gas price in Gwei
        - is_contract: Whether recipient is a contract
        - data_size: Size of transaction data
        - frequency_last_hour: Number of transactions in the last hour
        """
        features = []
        
        # Value in ETH
        value_in_eth = transaction.get('value', 0) / 1e18
        features.append(value_in_eth)
        
        # Time features
        timestamp = transaction.get('timestamp', datetime.now().timestamp())
        dt = datetime.fromtimestamp(timestamp)
        features.append(dt.hour)  # Hour of day
        features.append(dt.weekday())  # Day of week
        
        # Gas price (mock for now, would come from blockchain)
        gas_price_gwei = transaction.get('gas_price', 20)
        features.append(gas_price_gwei)
        
        # Is contract (simplified check - contracts usually have data)
        is_contract = 1 if transaction.get('data', '0x') != '0x' else 0
        features.append(is_contract)
        
        # Data size
        data_size = len(transaction.get('data', '0x')) - 2  # Remove '0x' prefix
        features.append(data_size)
        
        # Frequency in last hour
        frequency = self._calculate_recent_frequency(timestamp)
        features.append(frequency)
        
        return np.array(features).reshape(1, -1)
    
    def _calculate_recent_frequency(self, current_timestamp: float) -> int:
        """Calculate number of transactions in the last hour"""
        one_hour_ago = current_timestamp - 3600
        recent_txs = [tx for tx in self.transaction_history 
                     if tx.get('timestamp', 0) > one_hour_ago]
        return len(recent_txs)
    
    def apply_rules(self, transaction: Dict) -> Tuple[str, List[str]]:
        """
        Apply rule-based checks
        Returns: (risk_level, list_of_triggered_rules)
        """
        triggered_rules = []
        risk_score = 0
        
        value_in_eth = transaction.get('value', 0) / 1e18
        timestamp = transaction.get('timestamp', datetime.now().timestamp())
        dt = datetime.fromtimestamp(timestamp)
        
        # Rule 1: High value transaction
        if value_in_eth > self.HIGH_VALUE_THRESHOLD:
            triggered_rules.append(f"High value: {value_in_eth:.2f} ETH")
            risk_score += 50
        elif value_in_eth > self.MEDIUM_VALUE_THRESHOLD:
            triggered_rules.append(f"Medium value: {value_in_eth:.2f} ETH")
            risk_score += 20
        
        # Rule 2: Suspicious time
        hour = dt.hour
        for start, end in self.SUSPICIOUS_TIME_WINDOWS:
            if start <= hour < end:
                triggered_rules.append(f"Suspicious time: {hour:02d}:00")
                risk_score += 30
                break
        
        # Rule 3: High frequency
        frequency = self._calculate_recent_frequency(timestamp)
        if frequency > self.HIGH_FREQUENCY_THRESHOLD:
            triggered_rules.append(f"High frequency: {frequency} txs/hour")
            risk_score += 40
        
        # Rule 4: New recipient (not in history)
        to_address = transaction.get('to', '').lower()
        known_addresses = set(tx.get('to', '').lower() 
                            for tx in self.transaction_history)
        if to_address and to_address not in known_addresses and len(self.transaction_history) > 10:
            triggered_rules.append("New recipient address")
            risk_score += 15
        
        # Rule 5: Large data payload
        data_size = len(transaction.get('data', '0x')) - 2
        if data_size > 1000:
            triggered_rules.append(f"Large data payload: {data_size} bytes")
            risk_score += 25
        
        # Determine risk level based on score
        if risk_score >= 70:
            risk_level = "HIGH"
        elif risk_score >= 40:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"
        
        return risk_level, triggered_rules
    
    def detect_risk(self, transaction: Dict) -> Dict:
        """
        Main method to detect risk using both ML and rules
        
        Args:
            transaction: Dictionary containing transaction details
                - to: recipient address
                - value: amount in wei
                - data: transaction data
                - timestamp: unix timestamp
                - gas_price: gas price in gwei
        
        Returns:
            Dictionary with risk assessment
        """
        # Extract features
        features = self.extract_features(transaction)
        
        # ML-based detection
        ml_risk = "LOW"
        ml_score = 0.5  # Default neutral score
        
        if len(self.transaction_history) >= 20:  # Need minimum data for ML
            try:
                # Scale features
                features_scaled = self.scaler.transform(features)
                
                # Get anomaly score (-1 for anomaly, 1 for normal)
                prediction = self.model.predict(features_scaled)[0]
                anomaly_score = self.model.score_samples(features_scaled)[0]
                
                # Convert to risk assessment
                if prediction == -1:  # Anomaly detected
                    ml_risk = "HIGH" if anomaly_score < -0.5 else "MEDIUM"
                    ml_score = abs(anomaly_score)
                else:
                    ml_risk = "LOW"
                    ml_score = max(0, 1 + anomaly_score)  # Normalize to 0-1
                    
            except Exception as e:
                print(f"ML detection error: {e}")
                # Fall back to rules only
        
        # Rule-based detection
        rule_risk, triggered_rules = self.apply_rules(transaction)
        
        # Combine assessments (conservative approach - take the higher risk)
        risk_levels = ["LOW", "MEDIUM", "HIGH"]
        ml_risk_idx = risk_levels.index(ml_risk)
        rule_risk_idx = risk_levels.index(rule_risk)
        final_risk_idx = max(ml_risk_idx, rule_risk_idx)
        final_risk = risk_levels[final_risk_idx]
        
        # Calculate confidence
        confidence = 0.7 if len(self.transaction_history) >= 20 else 0.4
        if ml_risk == rule_risk:
            confidence = min(0.95, confidence + 0.2)
        
        # Add to history
        self.transaction_history.append(transaction)
        
        # Retrain model periodically
        if len(self.transaction_history) % 50 == 0 and len(self.transaction_history) >= 50:
            self._retrain_model()
        
        return {
            "risk_level": final_risk,
            "ml_assessment": {
                "risk": ml_risk,
                "score": float(ml_score)
            },
            "rule_assessment": {
                "risk": rule_risk,
                "triggered_rules": triggered_rules
            },
            "confidence": confidence,
            "timestamp": datetime.now().isoformat(),
            "recommendation": self._get_recommendation(final_risk, triggered_rules)
        }
    
    def _get_recommendation(self, risk_level: str, triggered_rules: List[str]) -> str:
        """Generate recommendation based on risk assessment"""
        if risk_level == "HIGH":
            return "⚠️ High Risk: Careful review recommended. Consider requiring additional approvals."
        elif risk_level == "MEDIUM":
            return "⚡ Medium Risk: Standard review process. Verify transaction details."
        else:
            return "✅ Low Risk: Transaction appears normal. Standard approval process."
    
    def _retrain_model(self):
        """Retrain the model with accumulated transaction history"""
        if len(self.transaction_history) < 20:
            return
        
        try:
            # Prepare training data
            X = np.array([self.extract_features(tx).flatten() 
                         for tx in self.transaction_history])
            
            # Fit scaler and model
            X_scaled = self.scaler.fit_transform(X)
            self.model.fit(X_scaled)
            
            # Save model
            os.makedirs("models", exist_ok=True)
            joblib.dump(self.model, self.model_path)
            joblib.dump(self.scaler, self.scaler_path)
            
            print(f"Model retrained with {len(self.transaction_history)} transactions")
            
        except Exception as e:
            print(f"Retraining error: {e}")
    
    def get_statistics(self) -> Dict:
        """Get statistics about the detection system"""
        if not self.transaction_history:
            return {
                "total_transactions": 0,
                "risk_distribution": {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
            }
        
        # Calculate risk distribution
        risk_distribution = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
        
        for tx in self.transaction_history[-100:]:  # Last 100 transactions
            risk_level, _ = self.apply_rules(tx)
            risk_distribution[risk_level] += 1
        
        return {
            "total_transactions": len(self.transaction_history),
            "risk_distribution": risk_distribution,
            "model_trained": os.path.exists(self.model_path),
            "last_transaction": self.transaction_history[-1].get('timestamp', 0)
        }


# Example usage and testing
if __name__ == "__main__":
    detector = RiskDetector()
    
    # Test transactions
    test_transactions = [
        {
            "to": "0x742d35Cc6634C0532925a3b844Bc9e7595f0bE3b",
            "value": 5 * 10**18,  # 5 ETH
            "data": "0x",
            "timestamp": datetime.now().timestamp(),
            "gas_price": 30
        },
        {
            "to": "0x742d35Cc6634C0532925a3b844Bc9e7595f0bE3b", 
            "value": 15 * 10**18,  # 15 ETH (high value)
            "data": "0x" + "a" * 2000,  # Large data
            "timestamp": datetime.now().replace(hour=2).timestamp(),  # Suspicious time
            "gas_price": 100
        },
        {
            "to": "0x853f45Cc6634C0532925a3b844Bc9e7595f0bE4c",
            "value": 0.5 * 10**18,  # 0.5 ETH
            "data": "0x",
            "timestamp": datetime.now().timestamp(),
            "gas_price": 20
        }
    ]
    
    for i, tx in enumerate(test_transactions):
        print(f"\nTransaction {i+1}:")
        result = detector.detect_risk(tx)
        print(json.dumps(result, indent=2))
    
    print("\n\nSystem Statistics:")
    print(json.dumps(detector.get_statistics(), indent=2))
