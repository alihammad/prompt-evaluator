# Web UI Summary

## What Was Created

Your Prompt Evaluator now has a beautiful, intuitive **Web User Interface**! Here's what's new:

### Files Added

1. **`web_app.py`** - Flask web server handling all evaluation logic
2. **`templates/index.html`** - Clean, minimalistic web interface
3. **`START_WEB_UI.md`** - Quick start guide
4. **`WEB_UI_GUIDE.md`** - Comprehensive web UI documentation
5. **Updated `requirements.txt`** - Added Flask dependency
6. **Updated `README.md`** - Mentions web UI option

### Key Features

✨ **Clean Design**
- Light color scheme (whites, soft grays, subtle blues)
- Minimalistic layout that's easy to understand
- Responsive design that works on desktop and tablet

📝 **Easy Input**
- Simple form for task description
- Intuitive parameter management (add/remove)
- Prompt template editor with placeholders
- Optional advanced grading criteria

⚙️ **Real-time Feedback**
- Progress bar shows evaluation status
- Live status messages
- Automatic polling every 500ms

📊 **Results Display**
- Summary statistics in easy-to-read boxes
- Direct download links for JSON and HTML reports
- One-click access to detailed interactive report

## How to Use

### Step 1: Start the Server

```bash
# From project directory with venv activated:
python web_app.py
```

Output:
```
Starting Prompt Evaluator Web UI...
Open http://localhost:5000 in your browser
```

### Step 2: Open Browser

Go to: **http://localhost:5000**

### Step 3: Fill in the Form

1. **Task Description**: What should your prompt do?
   - Example: "Extract and summarize main topics from text"

2. **Input Parameters**: What inputs does your prompt need?
   - Example: Name: `content`, Description: "The text to analyze"
   - Click "+ Add Parameter" to add more

3. **Number of Test Cases**: How many scenarios to test? (1-20)
   - Start with 3-5 for quick testing

4. **Extra Criteria** (Optional): Special grading requirements?
   - Example: "MANDATORY: Must be under 200 words"

5. **Prompt Template**: Your actual prompt with placeholders
   - Use `{parameter_name}` for inputs
   - Example: "Summarize this in 100 words: {content}"

### Step 4: Start Evaluation

Click **"Start Evaluation"** button

- You'll see a progress bar and status messages
- The system is generating test cases and running your prompt
- This may take 1-5 minutes depending on complexity

### Step 5: View Results

Once complete, you'll see:
- **Total Test Cases**: Number evaluated
- **Average Score**: Mean performance (0-10 scale)
- **Pass Rate**: % that scored ≥7
- **Score Range**: Min-Max scores

**Download your results:**
- 📊 **JSON Results** - Detailed test-by-test output
- 📄 **HTML Report** - Beautiful interactive report

## Design Highlights

### Color Scheme
- **Background**: Soft gradient (light blue to gray)
- **Cards**: Pure white with subtle shadows
- **Text**: Dark gray for readability
- **Accents**: Clean blues for buttons and highlights
- **Success**: Soft greens for good results
- **Errors**: Soft reds for issues

### Typography
- System fonts for fast loading
- Clear hierarchy of heading sizes
- Monospace font for code/templates
- Proper spacing for readability

### UI Elements
- Smooth transitions and hover effects
- Loading spinner with progress percentage
- Responsive grid layout
- Touch-friendly button sizes
- Helpful tooltips and descriptions

## File Structure

```
prompt-evaluator/
├── web_app.py                    # Main Flask application
├── templates/
│   └── index.html               # Web UI (HTML + CSS + JavaScript)
├── evaluation_outputs/          # Generated results (auto-created)
│   ├── dataset_*.json
│   ├── results_*.json
│   └── report_*.html
├── START_WEB_UI.md             # Quick start guide
├── WEB_UI_GUIDE.md             # Detailed documentation
└── README.md                    # Updated with web UI info
```

## What Happens Behind the Scenes

1. **Web Form** → Server receives your inputs
2. **Validation** → Checks all required fields are filled
3. **Background Thread** → Starts evaluation without blocking UI
4. **Test Generation** → Creates diverse test scenarios
5. **Prompt Execution** → Runs your prompt on each test case
6. **Grading** → Uses Claude to score outputs
7. **Report Generation** → Creates JSON and HTML results
8. **File Storage** → Saves with timestamp in `evaluation_outputs/`
9. **UI Update** → Displays results with download links

## API Endpoints (Advanced)

For programmatic access:

```bash
# Start an evaluation
POST /api/evaluate
Content-Type: application/json
{
  "task_description": "...",
  "prompt_inputs": {"param": "description"},
  "num_cases": 3,
  "extra_criteria": "...",
  "prompt_template": "..."
}

# Get status
GET /api/status
# Returns: {status, progress, message, error}

# Get results
GET /api/results
# Returns: {summary: {total, average, pass_rate, ...}, json_file, html_file}

# Download file
GET /download/results_20240817_120000.json
```

## Performance Tips

- **Start Small**: Test with 2-3 cases first
- **Simple Prompts**: Complex prompts take longer
- **Timing**: Each evaluation takes 1-5 minutes typically
- **API Quota**: Watch your Anthropic API usage limits
- **Concurrent**: Current setup uses 1 worker for stability

## Customization

### Change Port
Edit bottom of `web_app.py`:
```python
app.run(debug=True, host="localhost", port=8000)  # Change 5000
```

### Disable Debug Mode
```python
app.run(debug=False, host="localhost", port=5000)
```

### Add Authentication
Extend `web_app.py` with Flask-Login for multi-user access

### Deploy to Cloud
Use Gunicorn or Docker to deploy to Heroku, AWS, etc.

## Keyboard Shortcuts

- **Tab** - Navigate between form fields
- **Enter** - Add parameter (when focused on input)
- **Ctrl+C** - Stop the web server (in terminal)

## Browser Support

Works on:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- Mobile browsers (tablet-optimized)

## Troubleshooting

### "Port 5000 already in use"
```bash
# Find what's using port 5000
lsof -i :5000

# Or just use different port in code
python web_app.py  # Change port in app.run()
```

### "Template not found"
Make sure `templates/` directory exists with `index.html`:
```bash
ls templates/index.html  # Should exist
```

### "API Key not found"
Create `.env` file:
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### Evaluation stuck on "Running"
- Check terminal for error messages
- Try with fewer test cases
- Check your internet connection
- Verify API key is valid

## Next Steps

1. **Run it**: `python web_app.py`
2. **Open browser**: http://localhost:5000
3. **Create evaluation**: Fill form and click "Start Evaluation"
4. **Download results**: Get JSON and interactive HTML report
5. **Iterate**: Run multiple times to test prompt robustness

Enjoy the new intuitive interface! 🎉
