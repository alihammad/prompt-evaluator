# 🎉 Web UI is Ready!

## Overview

Your Prompt Evaluator now has a **beautiful, intuitive web interface**! 

No more terminal prompts. No more awkward command-line navigation. Just a clean, minimalistic web UI that makes evaluating your prompts effortless.

---

## ⚡ Quick Start (30 seconds)

### Option 1: Using the script (easiest)

```bash
cd ~/projects/prompt-evaluator
chmod +x run_web_ui.sh
./run_web_ui.sh
```

### Option 2: Manual start

```bash
cd ~/projects/prompt-evaluator
source venv/bin/activate
python web_app.py
```

Then open: **http://localhost:5000** in your browser

---

## 📖 What's New

### Files Created

| File | Purpose |
|------|---------|
| `web_app.py` | Flask backend server |
| `templates/index.html` | Web UI (HTML/CSS/JavaScript) |
| `run_web_ui.sh` | One-click startup script |
| `START_WEB_UI.md` | Quick start guide |
| `WEB_UI_GUIDE.md` | Detailed instructions |
| `WEB_UI_SUMMARY.md` | Feature overview |
| `WEB_UI_DESIGN.md` | Visual design guide |

### What It Does

✅ Takes your task description and generates diverse test cases
✅ Runs your prompt against each test case
✅ Grades outputs using Claude AI
✅ Shows real-time progress
✅ Displays results with downloadable JSON and HTML reports
✅ No terminal input required
✅ Clean, minimalistic interface

---

## 🎨 Design Features

### Visual
- **Light color scheme** with whites, soft grays, and calm blues
- **Minimalistic layout** - nothing unnecessary
- **Responsive design** - works on desktop, tablet, mobile
- **Smooth animations** - progress bar, loading spinner, transitions

### User Experience
- **Form-based input** - fill fields like any web app
- **Real-time feedback** - see what's happening during evaluation
- **Direct download links** - one-click access to results
- **Parameter management** - easy add/remove interface

### Technical
- **No page reloads** - everything happens smoothly
- **Background processing** - server runs evaluation while UI stays responsive
- **Timestamped outputs** - each evaluation gets unique files
- **Clean error handling** - helpful error messages

---

## 📝 How to Use

### 1. Start the server
```bash
./run_web_ui.sh
# or
python web_app.py
```

### 2. Open browser
Go to: **http://localhost:5000**

### 3. Fill the form

**Task Description** (required)
- What should your prompt do?
- Example: "Extract key topics from text"

**Input Parameters** (required)
- What inputs does your prompt need?
- Example: `{content}` = "The text to analyze"
- Click "+ Add Parameter" to add more

**Number of Test Cases** (1-20)
- How many scenarios to test?
- Start with 3 for quick testing

**Extra Criteria** (optional)
- Special grading requirements?
- Example: "Must be under 200 words"

**Prompt Template** (required)
- Your actual prompt with `{parameter}` placeholders
- Example: "Summarize this in 100 words: {content}"

### 4. Start Evaluation
Click "Start Evaluation" and watch the progress bar

### 5. View Results
- See summary statistics
- Download JSON results
- View interactive HTML report

---

## 🎯 Example Workflow

### Scenario: Topic Extraction from Text

**1. Task Description:**
```
Extract and list the main topics from a given text passage
```

**2. Parameters:**
- `content` → "The text passage to analyze"
- `max_topics` → "Maximum number of topics to extract"

**3. Settings:**
- Test Cases: 5
- Criteria: "Must list at least 2 topics, max 5 topics"

**4. Prompt:**
```
Extract the main topics from this text:

{content}

Limit to {max_topics} topics maximum.
List each topic on a new line.
```

**5. Start Evaluation**
- System generates 5 diverse text samples
- Runs your prompt on each
- Grades based on your criteria
- Shows results: Average score 8.2/10, 80% pass rate

**6. Download**
- JSON with all test results
- HTML report for stakeholders

---

## 📊 Results You Get

### Summary Statistics
- **Total Test Cases**: Number evaluated
- **Average Score**: Mean performance (0-10)
- **Pass Rate**: % scoring ≥7
- **Score Range**: Min-Max achieved

### Download Options
- **JSON Results**: Detailed data for analysis
  - Test case inputs
  - Your prompt's outputs
  - Scoring and reasoning
  - All in machine-readable format

- **HTML Report**: Beautiful interactive report
  - All results in visual format
  - Color-coded scores
  - Easy sharing with team
  - Professional presentation

---

## 🛠️ Technical Details

### Backend (Flask)
- Handles form submissions
- Manages evaluation workflow
- Provides REST API endpoints
- Runs evaluations in background threads

### Frontend (HTML/CSS/JavaScript)
- Clean, minimalistic UI
- Real-time progress updates
- Smooth form validation
- Responsive grid layout

### Data Flow
1. User fills form → Browser
2. Submit → Flask server
3. Start background evaluation
4. Poll status every 500ms
5. Update progress bar
6. Show results when complete
7. Display download links

### File Storage
Each evaluation creates timestamped files:
```
evaluation_outputs/
├── dataset_20240817_143022.json       # Generated test cases
├── results_20240817_143022.json       # Detailed evaluation results
└── report_20240817_143022.html        # Interactive HTML report
```

---

## ⚙️ System Requirements

- Python 3.8+
- Flask (installed via `pip install -r requirements.txt`)
- Anthropic API key (in `.env` file)
- Modern web browser
- Internet connection

### Setup Verification

```bash
# Check Python version
python3 --version  # Should be 3.8+

# Check virtual environment
source venv/bin/activate
which python  # Should show path to venv/bin/python

# Check dependencies
pip list | grep -E "flask|anthropic"

# Check API key
cat .env | grep ANTHROPIC_API_KEY  # Should show your key
```

---

## 🚀 Starting the Server

### Method 1: Run Script (Recommended)
```bash
chmod +x run_web_ui.sh
./run_web_ui.sh
```

### Method 2: Manual Start
```bash
source venv/bin/activate
python web_app.py
```

### Expected Output
```
Starting Prompt Evaluator Web UI...
Open http://localhost:5000 in your browser
 * Running on http://localhost:5000
 * Debug mode: on
```

### Stopping the Server
Press `Ctrl+C` in the terminal

---

## 🔍 Status Codes & Messages

During evaluation, you'll see these messages:

| Progress | Message |
|----------|---------|
| 0-30% | "Generating test cases..." |
| 30% | "Defining prompt function..." |
| 30-90% | "Running evaluation..." |
| 90-100% | "Finalizing results..." |
| 100% | ✓ Evaluation Complete |

---

## 💡 Tips & Tricks

### For Best Results
- ✅ Write clear, specific task descriptions
- ✅ Use descriptive parameter names
- ✅ Start with 2-3 test cases for testing
- ✅ Define extra criteria for your needs
- ✅ Run multiple evaluations to test robustness

### For Faster Evaluation
- ⚡ Use fewer test cases (2-3 instead of 10+)
- ⚡ Simplify your prompt template
- ⚡ Avoid very long input examples
- ⚡ Check your internet connection

### For Better Insights
- 📊 Download JSON results for data analysis
- 📄 Share HTML report with team members
- 🔄 Run same task multiple times
- 📈 Track improvements over versions

---

## 🐛 Troubleshooting

### Problem: "Port 5000 already in use"
**Solution**: Another app is using the port
```bash
# Option 1: Kill the process
lsof -i :5000 | grep LISTEN | awk '{print $2}' | xargs kill -9

# Option 2: Use different port
# Edit web_app.py, change: port=5000 → port=5001
# Then access: http://localhost:5001
```

### Problem: "Template not found"
**Solution**: `templates/index.html` is missing
```bash
# Check if it exists
ls templates/index.html

# Should output: templates/index.html
# If not, re-clone or re-download the project
```

### Problem: "Module not found: anthropic"
**Solution**: Dependencies not installed
```bash
pip install -r requirements.txt
# Wait for installation to complete
```

### Problem: "ANTHROPIC_API_KEY not found"
**Solution**: API key not configured
```bash
# Create .env file
echo "ANTHROPIC_API_KEY=sk-ant-your-key-here" > .env

# Or set environment variable
export ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### Problem: Evaluation hangs or times out
**Solution**: Try these steps
```bash
# 1. Try with fewer test cases (2 instead of 10)
# 2. Check internet connection
# 3. Verify API key is valid
# 4. Look at terminal for error messages
# 5. Try a simpler prompt first
```

---

## 📚 Documentation

For more details, see:

- **[WEB_UI_GUIDE.md](WEB_UI_GUIDE.md)** - Full usage guide
- **[START_WEB_UI.md](START_WEB_UI.md)** - Startup instructions
- **[WEB_UI_DESIGN.md](WEB_UI_DESIGN.md)** - Design specifications
- **[WEB_UI_SUMMARY.md](WEB_UI_SUMMARY.md)** - Feature overview
- **[README.md](README.md)** - Project overview

---

## ✨ What Makes This Different

### vs. CLI (Command Line)
| Aspect | Web UI | CLI |
|--------|--------|-----|
| Learning Curve | ⭐ Easy | ⭐⭐ Moderate |
| Speed | ⭐ Quick | ⭐⭐ Faster typing |
| Visual Feedback | ⭐⭐⭐ Great | ⭐ Text only |
| Parameter Mgmt | ⭐⭐⭐ Intuitive | ⭐ Type manually |
| Reports | ⭐⭐⭐ Click links | ⭐ File paths |
| Accessibility | ⭐⭐⭐ Browser | ⭐⭐ Terminal |

**Best for:** First-time users, non-technical people, quick evaluations

### vs. Python API
| Aspect | Web UI | API |
|--------|--------|-----|
| Setup | ⭐ One command | ⭐⭐ More code |
| Customization | ⭐ Limited | ⭐⭐⭐ Full |
| Speed | ⭐ Moderate | ⭐⭐⭐ Fast |
| Automation | ⭐⭐ Basic | ⭐⭐⭐ Advanced |

**Best for:** Ease of use and sharing results

---

## 🎬 Next Steps

1. **Start the server** 
   ```bash
   ./run_web_ui.sh
   ```

2. **Open browser**
   → http://localhost:5000

3. **Create your first evaluation**
   - Fill in your task
   - Add parameters
   - Enter your prompt
   - Start evaluation

4. **Download results**
   - Get JSON data
   - View HTML report

5. **Iterate and improve**
   - Run multiple times
   - Adjust your prompt
   - Track improvements

---

## 📞 Support

If you encounter issues:

1. Check [Troubleshooting](#-troubleshooting) section
2. Review documentation files
3. Check terminal output for error messages
4. Verify `.env` file has correct API key
5. Ensure all dependencies are installed

---

## 🎉 Ready to Go!

You now have:
- ✅ Beautiful web interface
- ✅ One-command startup
- ✅ Real-time progress tracking
- ✅ Automatic report generation
- ✅ Easy result downloads

**Start evaluating!**

```bash
./run_web_ui.sh
```

Then open: **http://localhost:5000**

Enjoy! 🚀
