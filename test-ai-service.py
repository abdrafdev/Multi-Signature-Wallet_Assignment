#!/usr/bin/env python3
"""
Test script for AI Risk Detection Service
"""

import requests
import json
import time

AI_SERVICE_URL = "http://localhost:5000"

def test_health_check():
    """Test the health check endpoint"""
    try:
        response = requests.get(f"{AI_SERVICE_URL}/health")
        print(f"Health Check: {response.status_code}")
        if response.status_code == 200:
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"Error: {response.text}")
            return False
    except Exception as e:
        print(f"Health check failed: {e}")
        return False

def test_risk_detection():
    """Test the risk detection endpoint with valid data"""
    try:
        test_data = {
            "to": "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb1",
            "value": "1000000000000000000",  # 1 ETH in wei
            "data": "0x",
            "gas_price": 20,
            "description": "Test transaction"
        }
        
        response = requests.post(f"{AI_SERVICE_URL}/api/detect-risk", 
                               json=test_data,
                               headers={'Content-Type': 'application/json'})
        
        print(f"Risk Detection: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Risk Level: {result.get('risk_level')}")
            print(f"Recommendation: {result.get('recommendation')}")
            return True
        else:
            print(f"Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"Risk detection test failed: {e}")
        return False

def test_invalid_data():
    """Test with invalid data to check validation"""
    try:
        invalid_data = {
            "to": "invalid-address",
            "value": "not-a-number",
        }
        
        response = requests.post(f"{AI_SERVICE_URL}/api/detect-risk", 
                               json=invalid_data,
                               headers={'Content-Type': 'application/json'})
        
        print(f"Invalid Data Test: {response.status_code}")
        if response.status_code == 400:
            print("✓ Validation working correctly")
            print(f"Error details: {response.json()}")
            return True
        else:
            print(f"Unexpected response: {response.text}")
            return False
            
    except Exception as e:
        print(f"Invalid data test failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing AI Risk Detection Service...")
    print("=" * 50)
    
    # Wait a moment for service to be ready
    time.sleep(2)
    
    tests = [
        ("Health Check", test_health_check),
        ("Risk Detection", test_risk_detection), 
        ("Invalid Data Validation", test_invalid_data)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        print("-" * 20)
        success = test_func()
        results.append((test_name, success))
    
    print("\n" + "=" * 50)
    print("TEST RESULTS:")
    for test_name, success in results:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(success for _, success in results)
    print(f"\nOverall: {'✓ ALL TESTS PASSED' if all_passed else '✗ SOME TESTS FAILED'}")
