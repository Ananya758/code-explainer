# Code Explainer and Bug Finder

Paste Python code to get an explanation, likely bugs, fixes and test cases.

## Screenshot
![App showing a detected bug](screenshot.png)

**Built with:** Python, Streamlit, Gemini API

## How to run
1. Install the libraries: `pip install -r requirements.txt`
2. Set the `GEMINI_API_KEY` environment variable
3. Start the app: `streamlit run app.py`

## Testing
The planted bug was identified in 18 of 19 small buggy programs that got a response.
It missed a duplicate-value case. One buggy program and five correct programs are still untested.

## Limitations
- Python only
- AI results can be wrong, so check them
- The free API tier has a daily request limit
