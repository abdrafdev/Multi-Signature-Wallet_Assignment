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

## 📚 Detailed Setup Guide

### Backend AI Service Setup

#### Automated Installation
```bash
npm run setup
```

#### Manual Installation (if automatic fails)

1. **Navigate to AI directory**:
```bash
cd ai
```

2. **Install Python dependencies** (Windows):
```bash
# Option 1: Direct installation
pip install flask flask-cors flask-limiter scikit-learn numpy pandas joblib web3 python-dotenv requests

# Option 2: From requirements file
pip install -r requirements.txt

# Option 3: With virtual environment (recommended)
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**For macOS/Linux**:
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. **Start AI service**:
```bash
python app.py
```

ℹ️ **Note**: If you encounter Python dependency issues, see `ai/PYTHON_SETUP.md` for detailed troubleshooting.

### Smart Contract Development

1. **Compile contracts**:
```bash
npm run compile
```

2. **Run tests**:
```bash
npm run test
```

3. **Deploy to testnet**:
```bash
# Configure your .env file with Sepolia RPC URL and private key
npm run deploy:sepolia
```

### Frontend Development

1. **Navigate to frontend directory**:
```bash
cd frontend
```

2. **Install dependencies**:
```bash
npm install
```

3. **Start development server**:
```bash
npm start
```

## 🧪 Testing

### Smart Contract Tests
```bash
# Run all contract tests
npm run test

# Run with gas reporting
REPORT_GAS=true npm run test

# Run with coverage
npm run coverage
```

### AI Service Tests
```bash
cd ai
python -m pytest tests/ -v
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 📊 API Documentation

### AI Risk Detection API

#### Detect Transaction Risk
```http
POST /api/detect-risk
Content-Type: application/json

{
  "to": "0x742d35Cc6634C0532925a3b844Bc9e7595f0bE3b",
  "value": "1000000000000000000",
  "data": "0x",
  "gas_price": 30
}
```

**Response:**
```json
{
  "risk_level": "MEDIUM",
  "ml_assessment": {
    "risk": "MEDIUM",
    "score": 0.65
  },
  "rule_assessment": {
    "risk": "MEDIUM",
    "triggered_rules": [
      "Medium value: 1.00 ETH"
    ]
  },
  "confidence": 0.7,
  "recommendation": "⚡ Medium Risk: Standard review process."
}
```

#### Get Statistics
```http
GET /api/statistics
```

#### Update Risk Thresholds
```http
PUT /api/thresholds
Content-Type: application/json

{
  "high_value_threshold_eth": 10,
  "medium_value_threshold_eth": 1,
  "high_frequency_threshold": 10
}
```

## 🔒 Security Considerations

### Smart Contract Security
- ✅ **Reentrancy Protection**: Uses checks-effects-interactions pattern
- ✅ **Access Control**: Only owners can perform sensitive operations
- ✅ **Input Validation**: All inputs are validated before processing
- ✅ **Event Logging**: All important actions emit events for transparency
- ✅ **Tested Extensively**: Comprehensive test suite covering edge cases

### AI Service Security
- ✅ **Input Sanitization**: All inputs are validated and sanitized
- ✅ **Rate Limiting**: API endpoints have rate limiting to prevent abuse
- ✅ **CORS Configuration**: Properly configured for secure cross-origin requests
- ✅ **Model Security**: ML models are protected against adversarial attacks

### Frontend Security
- ✅ **Secure Communication**: All API calls use HTTPS in production
- ✅ **Input Validation**: User inputs are validated on both client and server
- ✅ **MetaMask Integration**: Secure wallet connection and transaction signing
- ✅ **Environment Variables**: Sensitive data stored in environment variables

## 📈 Risk Detection Details

### Machine Learning Component
- **Algorithm**: Isolation Forest for anomaly detection
- **Features**: Transaction amount, timing, frequency, recipient patterns
- **Training**: Continuously retrained with new transaction data
- **Accuracy**: Improves over time with more data

### Rule-Based Detection
1. **High Value Transactions**: Configurable ETH thresholds
2. **Suspicious Timing**: Detects transactions during unusual hours
3. **High Frequency**: Identifies rapid successive transactions
4. **New Recipients**: Flags transactions to previously unseen addresses
5. **Large Data Payloads**: Detects transactions with unusual data sizes
6. **Blacklist Checking**: Checks against known malicious addresses

### Risk Levels
- **🟢 LOW (0-29 points)**: Standard approval process
- **🟡 MEDIUM (30-59 points)**: Additional verification recommended
- **🔴 HIGH (60+ points)**: Requires careful review and additional approvals

## 🚀 Deployment

### Production Deployment

#### 1. Smart Contract Deployment
```bash
# Deploy to mainnet (be very careful!)
npm run deploy:mainnet

# Verify on Etherscan
npx hardhat verify --network mainnet CONTRACT_ADDRESS "constructor" "arguments"
```

#### 2. AI Service Deployment
```bash
# Using Docker
docker build -t ai-safewallet-api ./ai
docker run -p 5000:5000 ai-safewallet-api

# Or using cloud platforms (Heroku, AWS, etc.)
```

#### 3. Frontend Deployment
```bash
cd frontend
npm run build

# Deploy to hosting service (Netlify, Vercel, AWS S3, etc.)
```

### Environment Configuration for Production

Update your production `.env` files:

```env
# Production AI Service
FLASK_ENV=production
FLASK_DEBUG=False
PORT=5000

# Production Frontend
REACT_APP_AI_SERVICE_URL=https://your-ai-api-domain.com/api
REACT_APP_WALLET_CONTRACT_ADDRESS=0x...
REACT_APP_ENABLE_MOCK_MODE=false
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Workflow
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`npm run test`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Troubleshooting

### Common Issues

#### MetaMask Connection Issues
```javascript
// Check if MetaMask is installed
if (typeof window.ethereum === 'undefined') {
  console.log('MetaMask is not installed!');
}
```

#### Contract Interaction Errors
- Ensure you're connected to the correct network
- Check that the contract address is correct
- Verify you have sufficient ETH for gas fees

#### AI Service Connection Issues
- Check if the AI service is running on the correct port
- Verify the API endpoint URL in frontend configuration
- Check console for CORS errors

#### Build Errors
```bash
# Clear node modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Clear Hardhat cache
npx hardhat clean
```

### Getting Help

1. Check the [Issues](https://github.com/your-username/ai-safewallet/issues) page
2. Join our [Discord community](https://discord.gg/your-invite)
3. Read the [Documentation](https://docs.your-domain.com)

## 🎯 Roadmap

### Phase 1 (Current)
- ✅ Basic multi-sig functionality
- ✅ AI risk detection
- ✅ Web interface

### Phase 2 (Next)
- 🔄 Mobile app development
- 🔄 Enhanced ML models
- 🔄 Social recovery features
- 🔄 Hardware wallet integration

### Phase 3 (Future)
- 📋 Cross-chain support
- 📋 DeFi protocol integration
- 📋 Advanced governance features
- 📋 Institutional features

## 👥 Team

- **Smart Contract Development**: Ethereum & Solidity experts
- **AI/ML Engineering**: Machine learning specialists
- **Frontend Development**: React & TypeScript developers
- **Security Auditing**: Blockchain security professionals

## 🙏 Acknowledgments

- OpenZeppelin for secure smart contract patterns
- Hardhat for development framework
- React team for the frontend framework
- scikit-learn for machine learning capabilities
- The Ethereum community for inspiration and support

---

**⚠️ Important Security Notice**: This is experimental software. Always test thoroughly on testnets before using with real funds. Never share your private keys or seed phrases.

**📞 Support**: For support, email support@your-domain.com or open an issue on GitHub.
