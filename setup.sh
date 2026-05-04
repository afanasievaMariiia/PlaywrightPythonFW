#!/bin/bash
# Installation & Verification Script for Playwright Python Framework

echo "=================================="
echo "Playwright Python Framework Setup"
echo "=================================="
echo ""

# Step 1: Install Dependencies
echo "Step 1: Installing dependencies..."
pip install -r requirements.txt
echo "✅ Dependencies installed"
echo ""

# Step 2: Install Playwright Browsers
echo "Step 2: Installing Playwright browsers..."
playwright install chromium
echo "✅ Browsers installed"
echo ""

# Step 3: Verify Installation
echo "Step 3: Verifying installation..."
echo ""

echo "Checking Python version..."
python --version
echo ""

echo "Checking pip packages..."
pip list | grep -E "pytest|playwright|pytest-html|pytest-xdist|allure"
echo ""

# Step 4: Test Framework Structure
echo "Step 4: Verifying framework structure..."
echo ""

echo "Checking pages directory..."
ls -la pages/ | grep -E "\.py"
echo ""

echo "Checking tests directory..."
ls -la tests/ | grep -E "\.py"
echo ""

echo "Checking utils directory..."
ls -la utils/ | grep -E "\.py"
echo ""

echo "Checking configuration files..."
ls -la *.ini conftest.py pytest.ini requirements.txt 2>/dev/null
echo ""

# Step 5: Run a Sample Test
echo "Step 5: Running sample test (if desired)..."
echo ""
echo "To run tests, use:"
echo "  pytest tests/test_hdfc_blogs.py -v"
echo ""
echo "To generate HTML report:"
echo "  pytest tests/test_hdfc_blogs.py --html=reports/html/report.html --self-contained-html"
echo ""
echo "To generate Allure report:"
echo "  pytest tests/test_hdfc_blogs.py --alluredir=reports/allure-results"
echo "  allure serve reports/allure-results"
echo ""

echo "=================================="
echo "✅ Setup Complete!"
echo "=================================="
echo ""
echo "Framework is ready to use!"
echo "Start writing your tests in tests/ directory"
echo "Create page objects in pages/ directory"
echo ""

