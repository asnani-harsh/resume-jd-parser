# Resume & Job Description Parser

A Python script that uses an LLM (via the Groq API) to extract structured data from a job description and from a folder of resumes (PDF or DOCX), then scores each resume against the job and ranks the candidates.

## Features

- **Job description parsing:** Extracts the role, required and preferred skills, minimum experience, education requirements, and responsibilities into a structured `JobD` object.
- **Resume parsing:** Reads PDF (`pypdf`) and DOCX (`python-docx`) files, including table content in DOCX, and extracts name, contact details, experience, skills, education, projects, and certifications.
- **Matching and scoring:** Asks the LLM to compare each resume with the job description and return a score from 0 to 100 with details.
- **Ranking:** Prints the top 2 and bottom 2 candidates.

## How it works

1. Loads the Groq API key from a `.env` file.
2. Sends the hardcoded job description to the LLM with a JSON schema generated from the `JobD` Pydantic model. The response is validated into a `JobD` object.
3. Reads every `.pdf` and `.docx` file in the `resumes/` folder.
4. For each resume:
   - Extracts its text.
   - Sends it to the LLM with the `Resume` schema and validates the response.
   - Sends the parsed resume and the job to the LLM to get a `MatchResult` (score and details).
   - Waits 5 seconds before and after each LLM call to reduce the chance of rate limiting.
5. Sorts candidates by score and prints the top 2 and bottom 2.

## Project structure

```
Resume Job Description Parser/
├── Resume_Parser.py          # main script
├── resumes/         # put PDF and DOCX resumes here
├── .env             # API key (do not commit)
└── .gitignore
```

## Requirements

- Python 3.9 or newer (the code uses `float | None` and `list[str]` type hints, which need Python 3.10+ at runtime unless `from __future__ import annotations` is added)
- A Groq API key from [console.groq.com](https://console.groq.com)

Install the dependencies:

```bash
pip install python-dotenv groq pydantic pypdf python-docx
```

## Setup

1. Create a `.env` file in the project folder:

   ```
   Groq_API_KEY=your_api_key_here
   ```

   The script reads the variable name `Groq_API_KEY` exactly as written. The name is case-sensitive. If you prefer `GROQ_API_KEY`, change the `os.getenv(...)` call and the error message to match.

2. Create a `resumes/` folder next to the script and add your resume files.

3. Run the script from the project folder, so the relative path `resumes/` resolves correctly:

   ```bash
   python3 Resume_Parser.py
   ```

## Configuration

| Setting | Location | Default |
|---|---|---|
| LLM model | `model = "openai/gpt-oss-20b"` | `openai/gpt-oss-20b` |
| Job description | `job_description = """..."""` | PayPal Software Engineer posting |
| Resume folder | `Path("resumes")` | `resumes/` |
| Delay between LLM calls | `time.sleep(5)` | 5 seconds |

## Output

The script prints:

- Each processed resume name, with its score and details.
- The job's minimum experience and education requirements.
- Top 2 candidates and worst 2 candidates, with their scores and details.

Example:

```
Processing resume: jane_doe.pdf
Score: 78.0, Details: {...}

Top 2 candidates:
Name: Jane Doe, Score: 78.0, Details: {...}
```

## Known limitations

- **Hardcoded job description:** The job text is written directly in the script. To match a different job, replace the `job_description` string.
- **Fewer than 4 resumes:** `top_2` and `worst_2` can overlap if there are fewer than four resumes. Add a check if you need them to be distinct.
- **Unreadable PDFs:** Scanned PDFs with no text layer return empty text, and the LLM receives nothing to parse. OCR is not included.
- **Other file types:** Only `.pdf` and `.docx` files are processed. Other files in the folder are skipped.
- **No error handling for API failures:** A rate-limit or network error stops the script. Malformed JSON from the LLM also raises an exception.
- **Model availability:** Groq model names change over time. If you get a `model_not_found` error, run the model listing command from the Groq API and update the `model` value.
- **Debug prints:** `print(job.minimum_experience)` and `print(job.education_requirements)` are debugging output and can be removed.
- **Cost and speed:** Each resume makes two LLM calls, plus the delays.

## Security

Keep `.env` out of version control. Add it to `.gitignore`, along with `.venv/`.
