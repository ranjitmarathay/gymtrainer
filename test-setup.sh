#!/bin/bash

echo "=== Gym Trainer Setup Test ==="
echo ""

# Test 1: Check if we're in the right directory
echo "1. Checking directory structure..."
if [ -d "GymTrainer" ] && [ -d "backend" ]; then
    echo "   ✅ Project directories found"
else
    echo "   ❌ Missing directories"
    exit 1
fi

# Test 2: Check backend dependencies
echo ""
echo "2. Checking backend setup..."
cd backend
if [ -d "venv" ]; then
    echo "   ✅ Virtual environment exists"
    source venv/bin/activate
    if python -c "import flask, openai" 2>/dev/null; then
        echo "   ✅ Python dependencies installed"
    else
        echo "   ❌ Python dependencies missing - run: pip install -r requirements.txt"
    fi
    deactivate
else
    echo "   ❌ Virtual environment missing - run: python3 -m venv venv"
fi
cd ..

# Test 3: Check React Native dependencies
echo ""
echo "3. Checking React Native setup..."
cd GymTrainer
if [ -d "node_modules" ]; then
    echo "   ✅ Node modules installed"
else
    echo "   ❌ Node modules missing - run: npm install"
fi

if [ -d "ios/Pods" ]; then
    echo "   ✅ iOS pods installed"
else
    echo "   ⚠️  iOS pods not installed - run: cd ios && pod install"
fi
cd ..

echo ""
echo "=== Test Complete ==="
echo ""
echo "To run the app:"
echo "  Terminal 1: cd backend && source venv/bin/activate && python app.py"
echo "  Terminal 2: cd GymTrainer && npx react-native run-ios"
