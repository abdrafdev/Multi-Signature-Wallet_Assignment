# Python Dependencies Setup Guide

If you're having trouble installing Python dependencies automatically, follow this manual setup guide.

## Option 1: Standard Installation

```bash
cd ai
pip install -r requirements.txt
```

Or try with pip3:
```bash
cd ai
pip3 install -r requirements.txt
```

## Option 2: Virtual Environment (Recommended)

### Windows
```bash
cd ai
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### macOS/Linux
```bash
cd ai
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Option 3: Install Individual Packages

If requirements.txt fails, install packages individually:

```bash
pip install flask>=3.0.0
pip install flask-cors>=4.0.0
pip install flask-limiter>=3.0.0
pip install scikit-learn>=1.3.0
pip install numpy>=1.24.0
pip install pandas>=2.0.0
pip install joblib>=1.3.0
pip install web3>=6.0.0
pip install python-dotenv>=1.0.0
pip install requests>=2.31.0
```

## Common Issues and Solutions

### Issue: numpy/scikit-learn build errors on Windows
**Solution**: Install pre-compiled wheels
```bash
pip install --only-binary=all scikit-learn numpy pandas
```

### Issue: Python 3.12 compatibility
**Solution**: Use compatible package versions
```bash
pip install numpy>=1.26.0 scikit-learn>=1.4.0
```

### Issue: Permission errors
**Solution**: Use user installation
```bash
pip install --user -r requirements.txt
```

### Issue: Old pip version
**Solution**: Upgrade pip first
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Verification

After installation, verify everything works:

```bash
cd ai
python -c "import flask, sklearn, numpy, pandas; print('All packages installed successfully!')"
```

## Running the AI Service

Once dependencies are installed:

```bash
cd ai
python app.py
```

The AI service should start on http://localhost:5000

## Alternative: Using conda

If you have Anaconda or Miniconda:

```bash
cd ai
conda create -n ai-safewallet python=3.11
conda activate ai-safewallet
pip install -r requirements.txt
```
