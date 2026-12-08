# TXON_01 - Basic Prompting & Text Summarizer

A beginner Python script that takes a short text (typed in the console or loaded from a `.txt` file) and uses Google Gemini to produce a clean 3-bullet summary. The summary can be printed in the terminal or saved to a file.

## Tech Stack

- Python 3.8+
- Google Gemini API (via `google-genai`)
- python-dotenv for loading the API key

## Setup

1. Clone the repository and open the folder:

   ```bash
   git clone https://github.com/<your-username>/TXON_01.git
   cd TXON_01
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # Mac/Linux
   ```

3. Install the requirements:

   ```bash
   pip install -r requirements.txt
   ```

4. Get a free Gemini API key from https://aistudio.google.com/apikey.

5. Create a file named `.env` in the project folder and add your key:

   ```
   GEMINI_API_KEY=your_key_here
   ```

   Never commit this file. It is already listed in `.gitignore`.

## Run

```bash
python summarizer.py
```

Choose `1` to paste or type text (finish with Ctrl+Z and Enter on Windows, or Ctrl+D on Mac/Linux), or choose `2` to load a `.txt` file. The script prints three bullet points and asks whether to save them to a file.

## How It Works

- **System prompt:** tells the model to act as a concise assistant that never adds information beyond the text.
- **User prompt:** asks for exactly 3 bullet points, one short sentence each, starting with `- `.
- **Temperature 0.3:** keeps the output focused and consistent.
- **Input:** read from the console with `sys.stdin`, or from a file with `open()`.
- **Output:** printed to the terminal, and optionally written to a file.

## Project Structure

```
TXON_01/
├── summarizer.py
├── requirements.txt
├── README.md
└── .gitignore
```
