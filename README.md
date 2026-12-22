# Code Explainer and Bug Finder

Paste Python code to get an explanation, likely bugs, fixes and test cases.

**Built with:** Python, Streamlit, Gemini API

## How to run
1. Install the libraries: `pip install -r requirements.txt`
2. Set the `GEMINI_API_KEY` environment variable
3. Start the app: `streamlit run app.py`

## Testing
The bug was identified in 17 of 17 small test programs that got a response.
The remaining tests are pending.

## Limitations
- Python only
- AI results can be wrong, so check them
- The free API tier has a daily request limit