# 🔐 AI-SafeWallet: Multi-Sig Wallet with AI Risk Detection

**A secure multi-signature cryptocurrency wallet enhanced with artificial intelligence to detect and prevent risky transactions before execution.**

## 🏗️ Architecture Overview

```
┌─────────────────────┐    ┌─────────────────────┐    ┌─────────────────────┐
│   Frontend (React)  │    │   Smart Contract    │    │   AI Risk Engine    │
│   Port: 3002        │◄──►│   (Ethereum)        │    │   Port: 5000        │
├─────────────────────┤    ├─────────────────────┤    ├─────────────────────┤
│ • MetaMask Connect  │    │ • Multi-Signature   │    │ • ML Anomaly Detect │
│ • Risk Visualization│    │ • Proposal System   │    │ • Rule-Based Checks │
│ • Transaction UI    │    │ • Owner Management  │    │ • Risk Classification│
│ • Approval Workflow │    │ • Secure Execution  │    │ • Pattern Analysis  │
└─────────────────────┘    └─────────────────────┘    └─────────────────────┘
           │                         │                         ▲
           │                         │                         │
           └─────────── Transaction Risk Assessment ───────────┘
                              (LOW/MEDIUM/HIGH)
```

## 🚀 Quick Setup

### Prerequisites
- Node.js v16+, Python 3.8+, MetaMask extension

### 1. Install Dependencies
```bash
npm install
cd ai && pip install -r requirements.txt && cd ..
cd frontend && npm install && cd ..
```

### 2. Start All Services
```bash
# Option 1: Automated (Windows)
start-all.bat

# Option 2: Manual
# Terminal 1: AI Service
cd ai && python app.py

# Terminal 2: Frontend  
cd frontend && npm start

# Terminal 3: Deploy Contract
npm run deploy:local
```

### 3. Connect MetaMask
- **Network**: Add Hardhat Local
- **RPC URL**: `http://localhost:8545`
- **Chain ID**: `31337`
- Import test account from Hardhat console

## 💡 Usage Workflow

### 1. Submit Transaction Proposal
1. Open `http://localhost:3002`
2. Connect MetaMask wallet
3. Click **"Create Proposal"**
4. Enter recipient address and amount
5. Add description → Submit

### 2. Get AI Risk Assessment
- AI automatically analyzes transaction
- Risk level displayed: 🟢 **LOW** | 🟡 **MEDIUM** | 🔴 **HIGH**
- View detailed risk factors and recommendations

### 3. Multi-Signature Approval
1. Other owners review proposal
2. Click **"Approve"** or **"Reject"**
3. Track approval progress in real-time

### 4. Execute Transaction
- When enough approvals collected
- Click **"Execute"** to send transaction
- Funds transferred securely to recipient

## 🧪 Testing

### Smart Contract Tests
```bash
# Run all tests
npm test

# With gas reporting
REPORT_GAS=true npm test

# Coverage report
npm run coverage
```

### AI Service Tests
```bash
cd ai
python test-ai-service.py
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🔍 AI Risk Detection Features

| Risk Factor | Detection Method | Risk Level |
|-------------|------------------|------------|
| **High Value** | Amount > 10 ETH | 🔴 HIGH |
| **Suspicious Time** | Off-hours transactions | 🟡 MEDIUM |
| **High Frequency** | >10 tx/hour | 🔴 HIGH |
| **New Recipient** | Unknown address | 🟡 MEDIUM |
| **Large Data** | >1KB payload | 🟡 MEDIUM |
| **Anomaly Pattern** | ML detection | 🔴 HIGH |

## 📊 Project Stats

- **Smart Contract**: 351 lines Solidity
- **AI Engine**: 332 lines Python (ML + Rules)
- **Frontend**: React + TypeScript + Material-UI
- **Tests**: 500+ lines comprehensive coverage
- **Total**: 9,500+ lines of production code

## 🔒 Security Features

✅ **Reentrancy Protection** | ✅ **Access Control** | ✅ **Input Validation**  
✅ **Event Logging** | ✅ **Rate Limiting** | ✅ **CORS Security**

## 📋 API Endpoints

### Risk Detection API
```bash
POST /api/detect-risk
{
  "to": "0x...",
  "value": "1000000000000000000",
  "data": "0x"
}

Response:
{
  "risk_level": "MEDIUM",
  "recommendation": "⚡ Medium Risk: Standard review process",
  "confidence": 0.85
}
```

## 🤝 Contributing

1. Fork repository
2. Create feature branch: `git checkout -b feature-name`
3. Run tests: `npm test`
4. Commit changes: `git commit -m "Add feature"`
5. Submit pull request

---

**⚠️ Security Notice**: Test thoroughly on testnets before mainnet use. Never share private keys.

**📞 Support**: Open GitHub issues for support and feature requests.
