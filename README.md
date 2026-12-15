# 🧠 AI Code Reviewer

An AI-powered code review web app built with **Python**, **Streamlit**, and the **Google Gemini API**. Paste code or upload a source file to receive feedback about bugs, security, performance, readability, and possible improvements.

## Features

- Paste code or upload a source file
- Select a review focus: complete, bugs, security, performance, or code quality
- Choose feedback detail: quick, standard, or detailed
- Supports common languages including Python, JavaScript, Java, C/C++, SQL, and more
- Markdown-formatted review results
- Download the review as a `.md` file
- API key stored in an environment file (not in source code)
- Input validation and friendly error messages

## Tech stack

- Python 3.10+
- Streamlit
- Google Gen AI Python SDK
- Gemini API

## Project structure

```text
ai-code-reviewer/
├── app.py
├── reviewer.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── tests/
    └── test_reviewer.py
```

## Run locally (Windows)

1. Install Python 3.10 or newer.
2. Download or clone this repository and open the project folder in VS Code.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Create your local environment file:

   ```powershell
   Copy-Item .env.example .env
   ```

6. Open `.env` and replace `your_gemini_api_key_here` with your own Gemini API key.
7. Start the app:

   ```powershell
   streamlit run app.py
   ```

Streamlit will show a local URL (usually `http://localhost:8501`) in your terminal.

## Run locally (macOS / Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your Gemini API key
streamlit run app.py
```

## Get a Gemini API key

Create an API key in [Google AI Studio](https://aistudio.google.com/app/apikey), then add it to your local `.env` file.

**Important:** Never paste your API key into `app.py`, commit `.env`, or publish it in screenshots. The `.gitignore` file excludes `.env` by default. API availability, quotas, and model access depend on your Google account and current Google AI Studio terms.

## Example use

1. Select **Python** and **Bug detection**.
2. Paste a function or upload a `.py` file.
3. Click **Review my code**.
4. Read the findings and download the Markdown report if needed.

## Tests

Install pytest if it is not already installed:

```bash
python -m pip install pytest
python -m pytest
```

## Limitations

- The app sends the submitted code to the Gemini API for analysis. Do not submit secrets, personal data, or confidential code.
- It reviews code as text and does not execute, compile, or run tests on it.
- AI reviews can be incorrect or incomplete. Verify recommendations and run your own tests.
- The current version reviews one pasted snippet or one uploaded file at a time.

## Future improvements

- Add GitHub repository and pull-request integration
- Add multi-file project review
- Add downloadable PDF reports
- Add review history and user accounts
- Add static-analysis tools such as Ruff, Bandit, ESLint, or Semgrep
- Add support for additional AI providers

## Contributing

Contributions are welcome. Fork the repository, create a feature branch, make your changes, and open a pull request.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
