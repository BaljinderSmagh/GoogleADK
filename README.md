# Google ADK Project

This project uses Google's API Development Kit for Python to interact with Google APIs.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Unix/macOS
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up Google Cloud credentials:
- Create a project in Google Cloud Console
- Enable desired APIs
- Create credentials and download the JSON file
- Set environment variable:
```bash
export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/credentials.json"
```

## Project Structure

```
GoogleADK/
├── src/              # Source code
├── tests/            # Test files
├── requirements.txt  # Project dependencies
└── README.md        # This file
```


## References
https://github.com/bhancockio/agent-development-kit-crash-course/