# BART API Endpoint Timer

A Python tool for measuring and reporting BART API endpoint response times.

## Project Structure

```
bart/
├── src/
│   ├── api_client.py       # Reusable API client
│   └── endpoint_timer.py   # Main script for measuring endpoint response times
├── tests/
│   ├── conftest.py         # Pytest fixtures and configuration
│   └── test_example.py     # Tests for endpoint timer functionality
├── config/                  # Configuration files
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
├── pytest.ini              # Pytest configuration
└── requirements.txt        # Python dependencies
```

## Setup

### 1. Activate the virtual environment

```bash
cd ~/src/bart
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example environment file and update with your BART API key:

```bash
cp .env.example .env
```

Edit [.env](.env) with your configuration:
- `API_BASE_URL`: https://api.bart.gov/api (default)
- `API_KEY`: Your BART API key
- `TIMEOUT`: Request timeout in seconds (default: 30)

## Usage

### Measure endpoint response times

Run the main script to measure all BART API endpoints and display results sorted by response time:

```bash
python src/endpoint_timer.py
```

This will output:
- Individual endpoint response times as they're measured
- A sorted summary of all endpoints by duration
- Any failed requests with error details

## Running Tests

### Run all tests

```bash
pytest
```

### Run specific test file

```bash
pytest tests/test_example.py
```

### Run tests by marker

```bash
pytest -m smoke          # Run only smoke tests
```

Tests verify that the endpoint timer correctly:
- Measures all configured endpoints
- Returns successful responses
- Sorts results by duration

## VSCode Tips

### Open the project in VSCode

From the terminal:
```bash
code ~/src/bart
```

### Recommended VSCode Extensions
- Python (Microsoft)
- Pylance
- Python Test Explorer

### Running tests in VSCode
1. Open the Testing panel (test tube icon in the sidebar)
2. Click "Configure Python Tests" if prompted
3. Select "pytest" as the test framework
4. Select "tests" as the directory containing tests
5. Tests will appear in the Testing panel and you can run them individually

### Debugging tests
1. Set breakpoints by clicking left of line numbers
2. Right-click a test in the Testing panel
3. Select "Debug Test"
