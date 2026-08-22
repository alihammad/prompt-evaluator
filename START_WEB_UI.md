# Starting the Web UI

## Prerequisites
- Python 3.8 or higher
- Anthropic API key set in `.env` file

## Setup (One-time)

```bash
# Navigate to project directory
cd prompt-evaluator

# Create virtual environment (if not already done)
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Starting the Server

```bash
# From project root with venv activated:
python web_app.py
```

You should see:
```
Starting Prompt Evaluator Web UI...
Open http://localhost:5000 in your browser
```

## Using the Web UI

1. Open `http://localhost:5000` in your browser
2. Fill in your task description
3. Add input parameters (e.g., `content`, `topic`, etc.)
4. Set number of test cases (1-20)
5. Optionally add extra grading criteria
6. Paste your prompt template with `{parameter}` placeholders
7. Click "Start Evaluation"
8. Wait for completion and download results

## Features

✅ **Clean Interface** - Light colors, minimal design
✅ **Real-time Progress** - See what the system is doing
✅ **Easy Parameter Management** - Add/remove inputs easily
✅ **Direct Download Links** - JSON and HTML results
✅ **No Terminal Input Needed** - Everything through web forms

## Stopping the Server

Press `Ctrl+C` in the terminal where `python web_app.py` is running.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Address already in use" | Another app is using port 5000. Try `python web_app.py --port 5001` |
| "Module not found" | Make sure venv is activated: `source venv/bin/activate` |
| "API key error" | Create `.env` file with `ANTHROPIC_API_KEY=your_key` |
| No output when running | Flask runs in debug mode. Give it a few seconds to start. |

## File Outputs

Results are saved in `evaluation_outputs/` with timestamps:
- `dataset_*.json` - Generated test cases
- `results_*.json` - Detailed evaluation results
- `report_*.html` - Interactive HTML report

## Viewing HTML Reports

Click the "HTML Report" link in the web UI to open in a new browser tab, or:

```bash
# Or open directly in browser
open evaluation_outputs/report_*.html  # macOS
xdg-open evaluation_outputs/report_*.html  # Linux
start evaluation_outputs/report_*.html  # Windows
```

## Advanced: Custom Port

```bash
# Edit web_app.py, change last line:
if __name__ == "__main__":
    app.run(debug=True, host="localhost", port=8000)  # Change 5000 to 8000
```

Then access at `http://localhost:8000`

## Environment Variables

Set in `.env` file or as system environment:
- `ANTHROPIC_API_KEY` - Your API key (required)
- `FLASK_ENV` - Set to "production" for deployment
- `FLASK_DEBUG` - Set to "0" to disable debug mode
