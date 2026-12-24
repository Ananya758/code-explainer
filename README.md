# Code Explainer and Bug Finder

Paste Python code to get an explanation, likely bugs, fixes and test cases.

**Built with:** Python, Streamlit, Gemini API

## Screenshot
![App showing a detected bug](screenshot.png)

## How to run
1. Install the libraries: `pip install -r requirements.txt`
2. Set the `GEMINI_API_KEY` environment variable
3. Start the app: `streamlit run app.py`

## Testing
Tested on 25 small Python programs using gemini-3.6-flash, across several runs
(requests that failed with API errors were retried).

- Planted bug identified in 19 of 20 buggy programs
- No bugs reported for 4 of 5 correct programs
- The fifth was flagged for an edge case (empty generator input)
- The missed duplicate-value bug was detected on a later retest, after adding
  a docstring that described the intended behaviour

## Limitations
- Python only
- AI results can be wrong, so check them
- The free API tier has a daily request limit
