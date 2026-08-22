# Web UI Guide

## Quick Start

### 1. Install Dependencies

```bash
cd prompt-evaluator
pip install -r requirements.txt
```

### 2. Start the Web Server

```bash
python web_app.py
```

The UI will be available at `http://localhost:5000`

## Using the Web UI

### Step 1: Task Definition
Enter a clear description of what your prompt should accomplish. This helps the system generate relevant test cases.

**Example:**
> "Extract and summarize the main topics from a given text passage"

### Step 2: Input Parameters
Add all input parameters your prompt template will need. Each parameter requires:
- **Name**: The placeholder name (e.g., `content`)
- **Description**: What this parameter represents (e.g., "The text to analyze")

Click "+ Add Parameter" for each input parameter your prompt needs.

### Step 3: Evaluation Settings
- **Number of Test Cases**: How many diverse test scenarios to generate (1-20, default: 3)
- **Extra Grading Criteria** (Optional): Mandatory requirements or special grading rules

### Step 4: Your Prompt Template
Paste your prompt template here. Use `{parameter_name}` placeholders for your inputs.

**Example:**
```
Analyze the following text and extract its main topics:

{content}

Format your response as a bulleted list.
```

### Step 5: Start Evaluation
Click "Start Evaluation" to begin. The process includes:
1. Generating diverse test cases
2. Running your prompt against each case
3. Grading outputs using Claude
4. Compiling results

A progress bar shows the current status and estimated completion time.

## Results

After evaluation completes, you'll see:

- **Total Test Cases**: Number of scenarios evaluated
- **Average Score**: Mean score across all tests (0-10 scale)
- **Pass Rate**: Percentage of tests with score ≥ 7
- **Score Range**: Minimum and maximum scores obtained

### Download Options

- **JSON Results**: Detailed test-by-test results with outputs, scores, and reasoning
- **HTML Report**: Interactive report viewable in any browser with visualization

## Tips

✅ **Write Clear Task Descriptions** - Be specific about what your prompt should do

✅ **Use Descriptive Parameter Names** - Makes it easier to reference in your prompt template

✅ **Start Small** - Test with 2-3 cases first, then increase if needed

✅ **Define Criteria** - Use "Extra Grading Criteria" for specific requirements your prompt must meet

✅ **Run Multiple Times** - Different test cases are generated each time, helping you evaluate robustness

## File Outputs

Generated files are saved in the `evaluation_outputs/` directory with timestamps:
- `dataset_YYYYMMDD_HHMMSS.json` - Generated test cases
- `results_YYYYMMDD_HHMMSS.json` - Detailed evaluation results
- `report_YYYYMMDD_HHMMSS.html` - Interactive HTML report

## Troubleshooting

**"ModuleNotFoundError: No module named 'anthropic'"**
- Install dependencies: `pip install -r requirements.txt`

**"Connection refused" or "Failed to connect"**
- Ensure the web server is running: `python web_app.py`
- Check that port 5000 is available

**"ANTHROPIC_API_KEY not set"**
- Create a `.env` file in the project root:
  ```
  ANTHROPIC_API_KEY=your_api_key_here
  ```

**Evaluation hangs or times out**
- Try with fewer test cases
- Check your internet connection
- Verify your API key has sufficient quota

## Environment Variables

Set up a `.env` file in the project root:

```bash
# Your Anthropic API key
ANTHROPIC_API_KEY=sk-...

# Optional: Set model (default: claude-haiku-4-5)
CLAUDE_MODEL=claude-haiku-4-5
```

## Performance Tips

- **Concurrent Tasks**: The web UI uses 1 concurrent task by default for stability. Increase in `web_app.py` if needed.
- **Test Case Complexity**: Simpler prompts evaluate faster. Complex prompts with large inputs take longer.
- **API Rate Limits**: Be aware of your Anthropic API rate limits when running many evaluations.

## API Endpoints

The web app provides these REST endpoints:

- `POST /api/evaluate` - Start an evaluation
- `GET /api/status` - Get current evaluation progress
- `GET /api/results` - Get results after completion
- `GET /download/<filename>` - Download result files

## Browser Compatibility

Works best on modern browsers:
- Chrome/Chromium 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Keyboard Shortcuts

- Tab through form fields for easy navigation
- Enter to add parameters (when focused on parameter fields)
- Click links to download or view results
