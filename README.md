# 🔐 AI-SafeWallet: Multi-Signature Wallet with AI Risk Detection

A sophisticated multi-signature wallet system that leverages artificial intelligence to detect and prevent risky transactions before they are executed. This project combines blockchain security with machine learning to provide an additional layer of protection for cryptocurrency transactions.

## 🌟 Features

### 🔒 Multi-Signature Security
- **Owner Management**: Add/remove wallet owners dynamically
- **Configurable Approval Threshold**: Set required number of approvals for transactions
- **Proposal-Based Transactions**: All transactions must be proposed and approved before execution
- **Revocable Approvals**: Owners can revoke their approvals before execution

### 🤖 AI-Powered Risk Detection
- **Machine Learning Analysis**: Uses Isolation Forest for anomaly detection
- **Rule-Based Checks**: Multiple security rules for comprehensive risk assessment
- **Real-time Risk Scoring**: Transactions are scored as LOW, MEDIUM, or HIGH risk
- **Pattern Recognition**: Detects suspicious transaction patterns and behaviors

### 💻 Modern Web Interface
- **MetaMask Integration**: Seamless wallet connection and transaction signing
- **Responsive Design**: Works on desktop and mobile devices
- **Real-time Updates**: Live transaction status and risk assessment display
- **User-Friendly Interface**: Intuitive design with clear risk indicators

### 🔍 Risk Detection Capabilities
- Large transaction amount detection
- Suspicious timing analysis (off-hours transactions)
- High-frequency transaction detection
- New recipient address warnings
- Large data payload analysis
- Blacklist checking
- Pattern anomaly detection

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Smart         │    │   AI Risk       │
│   (React/TS)    │    │   Contract      │    │   Detection     │
│                 │    │   (Solidity)    │    │   (Python)      │
├─────────────────┤    ├─────────────────┤    ├─────────────────┤
│ • MetaMask      │◄──►│ • Multi-sig     │    │ • ML Models     │
│ • Risk Display  │    │ • Proposals     │    │ • Rule Engine   │
│ • Transaction   │    │ • Approvals     │    │ • Risk Scoring  │
│   Management    │    │ • Execution     │    │ • Pattern       │
│ • Real-time UI  │    │ • Events        │    │   Analysis      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │                         ▲
                              │                         │
                              └─────────────────────────┘
                                   Risk Assessment
```

## 📋 Prerequisites

- **Node.js** (v16 or higher)
- **npm** or **yarn**
- **Python** (v3.8 or higher)
- **MetaMask** browser extension
- **Git**

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/ai-safewallet.git
cd ai-safewallet
```

### 2. Install Dependencies
```bash
# Install root dependencies
npm install

# Install all project dependencies
npm run install:all
```

### 3. Environment Setup
```bash
# Copy environment templates
cp .env.example .env
cp frontend/.env.example frontend/.env
cp ai/.env.example ai/.env

# Edit the .env files with your configuration
```

### 4. Start Development Environment
```bash
# Start all services (blockchain, frontend, AI service)
npm run dev
```

This will start:
- **Hardhat local blockchain** on `http://localhost:8545`
- **React frontend** on `http://localhost:3000`
- **AI risk detection service** on `http://localhost:5000`

### 5. Connect MetaMask
1. Open MetaMask and add a new network:
   - **Network Name**: Hardhat Local
   - **RPC URL**: `http://localhost:8545`
   - **Chain ID**: `31337`
   - **Currency Symbol**: `ETH`

2. Import a test account using one of the private keys from Hardhat

### 6. Deploy Smart Contract
```bash
# Deploy to local network
npm run deploy:local

# The contract address will be displayed and saved to deployments/localhost.json
```

### 7. Update Configuration
Update the contract address in `frontend/.env`:
```env
REACT_APP_WALLET_CONTRACT_ADDRESS=0x...
```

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
