# Testing AI-SafeWallet Connection

## Fixed Issues ✅

1. **CORS Error**: Updated AI service to allow requests from port 3002
2. **Input Validation**: Added frontend validation to prevent invalid data 
3. **Error Handling**: Improved backend error messages and logging

## Test the Connection

### Option 1: Quick Test
```bash
# Run the automated test
test-setup.bat
```

### Option 2: Manual Testing

#### Step 1: Start AI Service
```bash
cd ai
python app.py
```
Wait for the message: "Starting AI Risk Detection Server on port 5000"

#### Step 2: Test AI Service (New Terminal)
```bash
python test-ai-service.py
```
You should see:
- ✓ Health Check: PASS
- ✓ Risk Detection: PASS  
- ✓ Invalid Data Validation: PASS

#### Step 3: Start Frontend (New Terminal)
```bash
cd frontend
set PORT=3002
npm start
```
Wait for: "webpack compiled with 0 errors"
Browser should open: http://localhost:3002

#### Step 4: Test in Browser
1. **Connect MetaMask** - Click "Connect Wallet"
2. **Create Proposal** with valid data:
   - Recipient: `0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb1`
   - Amount: `1.5`
   - Description: `Test payment`
3. **Click "Check Risk"** - Should show risk assessment
4. **Create Proposal** - Should work without CORS errors

## Expected Results

### Frontend Console (No Errors)
```
Using mock mode - no contract deployed
Mock: Creating proposal {...}
```

### AI Service Console (Successful Requests)
```
INFO - Risk detection request: {...}
INFO - Risk detection completed: MEDIUM
```

### Risk Assessment Display
- Risk Level: LOW/MEDIUM/HIGH 
- Score: 0-100
- Warnings: List of detected issues
- Recommendations: Suggested actions

## Valid Test Addresses

Use these for testing (proper Ethereum address format):
- `0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb1`
- `0x5B38Da6a701c568545dCfcB03FcB875f56beddC4`
- `0x4B20993Bc481177ec7E8f571ceCaE8A9e22C02db`

## Test Scenarios

### Low Risk Transaction
- Recipient: Valid address
- Amount: 0.1 ETH
- Expected: GREEN (Low Risk)

### Medium Risk Transaction  
- Recipient: Valid address
- Amount: 2.0 ETH
- Expected: YELLOW (Medium Risk)

### High Risk Transaction
- Recipient: Valid address  
- Amount: 15.0 ETH
- Expected: RED (High Risk)

## Troubleshooting

### AI Service Not Starting
```bash
cd ai
pip install flask flask-cors scikit-learn numpy pandas joblib python-dotenv requests
python app.py
```

### Frontend Build Errors
```bash
cd frontend
npm install
npm start
```

### Still Getting CORS Errors
1. Check AI service is running on port 5000
2. Check frontend is on port 3002
3. Restart both services

## Success Indicators

✅ **AI Service**: Returns risk assessments without errors
✅ **Frontend**: Displays risk levels with proper styling  
✅ **No CORS**: Requests complete successfully
✅ **Validation**: Invalid data shows helpful errors
✅ **Mock Mode**: Works even without deployed contract

The connection between localhost:5000 (AI) and localhost:3002 (Frontend) should now work perfectly!
