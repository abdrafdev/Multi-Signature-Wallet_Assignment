#!/usr/bin/env node

/**
 * Quick setup script for AI-SafeWallet development environment
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

console.log('🔐 AI-SafeWallet Setup Script');
console.log('==============================\n');

// Check if Node.js version is compatible
const nodeVersion = process.version;
const majorVersion = parseInt(nodeVersion.slice(1).split('.')[0]);
if (majorVersion < 16) {
  console.error('❌ Node.js version 16 or higher is required');
  process.exit(1);
}

console.log('✅ Node.js version check passed');

// Check if required directories exist
const requiredDirs = ['contracts', 'ai', 'frontend', 'test', 'scripts'];
for (const dir of requiredDirs) {
  if (!fs.existsSync(dir)) {
    console.error(`❌ Missing required directory: ${dir}`);
    process.exit(1);
  }
}

console.log('✅ Directory structure check passed');

// Setup environment files if they don't exist
const envFiles = [
  { src: '.env.example', dest: '.env' },
  { src: 'frontend/.env.example', dest: 'frontend/.env' },
  { src: 'ai/.env.example', dest: 'ai/.env' }
];

console.log('\n📄 Setting up environment files...');
for (const { src, dest } of envFiles) {
  if (!fs.existsSync(dest) && fs.existsSync(src)) {
    fs.copyFileSync(src, dest);
    console.log(`✅ Created ${dest}`);
  } else if (fs.existsSync(dest)) {
    console.log(`⚠️  ${dest} already exists, skipping`);
  }
}

// Install dependencies
console.log('\n📦 Installing dependencies...');
try {
  console.log('Installing root dependencies...');
  execSync('npm install', { stdio: 'inherit' });
  
  console.log('Installing frontend dependencies...');
  execSync('cd frontend && npm install', { stdio: 'inherit', shell: true });
  
  console.log('✅ JavaScript dependencies installed');
} catch (error) {
  console.error('❌ Error installing JavaScript dependencies:', error.message);
  process.exit(1);
}

// Check Python installation
console.log('\n🐍 Checking Python installation...');
try {
  const pythonVersion = execSync('python --version 2>&1 || python3 --version 2>&1', { encoding: 'utf8' });
  console.log('✅ Python found:', pythonVersion.trim());
  
  // Try to install Python dependencies
  console.log('Installing Python dependencies...');
  try {
    // Try pip first, then pip3
    let pipCommand = 'pip';
    try {
      execSync('pip --version', { stdio: 'pipe' });
    } catch {
      pipCommand = 'pip3';
    }
    
    console.log(`Using ${pipCommand} to install dependencies...`);
    execSync(`cd ai && ${pipCommand} install -r requirements.txt`, { stdio: 'inherit', shell: true });
    console.log('✅ Python dependencies installed');
  } catch (pipError) {
    console.log('⚠️  Could not install Python dependencies automatically.');
    console.log('This might be due to version compatibility issues.');
    console.log('');
    console.log('Manual installation options:');
    console.log('1. cd ai && pip install -r requirements.txt');
    console.log('2. cd ai && pip3 install -r requirements.txt');
    console.log('3. Create virtual environment: python -m venv venv && venv\\Scripts\\activate && pip install -r requirements.txt');
  }
} catch (error) {
  console.log('⚠️  Python not found. Please install Python 3.8+ for AI features.');
}

// Compile smart contracts
console.log('\n⚡ Compiling smart contracts...');
try {
  execSync('npx hardhat compile', { stdio: 'inherit' });
  console.log('✅ Smart contracts compiled');
} catch (error) {
  console.error('❌ Error compiling contracts:', error.message);
}

// Create necessary directories
const additionalDirs = ['deployments', 'ai/models'];
for (const dir of additionalDirs) {
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
    console.log(`✅ Created directory: ${dir}`);
  }
}

console.log('\n🎉 Setup completed successfully!\n');

console.log('📋 Next steps:');
console.log('1. Update your .env files with your configuration');
console.log('2. Start the development environment: npm run dev');
console.log('3. In a new terminal, deploy the contract: npm run deploy:local');
console.log('4. Update frontend/.env with the deployed contract address');
console.log('5. Open http://localhost:3000 in your browser');

console.log('\n📚 Documentation:');
console.log('- README.md for complete setup guide');
console.log('- Check the troubleshooting section if you encounter issues');

console.log('\n🔗 Useful commands:');
console.log('- npm run dev          # Start all services');
console.log('- npm run test         # Run smart contract tests');
console.log('- npm run compile      # Compile contracts');
console.log('- npm run deploy:local # Deploy to local network');

console.log('\n⚠️  Remember to:');
console.log('- Install MetaMask browser extension');
console.log('- Add the local Hardhat network to MetaMask');
console.log('- Import a test account from Hardhat');

console.log('\nHappy coding! 🚀');
