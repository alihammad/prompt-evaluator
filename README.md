# Prompt Evaluator

![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

An open-source, automated framework for **evaluating and testing AI prompts** using the Anthropic Claude API. Generate diverse test cases, run your prompts, and receive detailed grading with metrics and beautiful HTML reports.

## Overview

Prompt Evaluator automates the entire workflow for assessing prompt quality:

1. **Generate Test Cases** - Creates diverse, realistic test scenarios based on your task description
2. **Execute Prompts** - Runs your prompt template against each test case
3. **Grade Results** - Uses Claude to rigorously evaluate outputs against your criteria
4. **Generate Reports** - Produces JSON data and interactive HTML visualizations

Perfect for:
- Prompt engineers optimizing prompt performance
- Researchers studying prompt effectiveness
- Teams ensuring consistent prompt quality
- Anyone building prompt-based applications

## Features

✨ **Zero Technical Overhead** - Users provide task descriptions and prompts; implementation details are completely hidden

🔄 **Automatic Test Generation** - Creates diverse scenarios to thoroughly test prompt robustness

⭐ **Smart Grading** - Claude-powered evaluation against customizable criteria

📊 **Rich Reports** - JSON results and beautiful interactive HTML visualizations

⚡ **Parallel Processing** - Concurrent execution for faster evaluation

🎯 **Flexible Criteria** - Define custom grading requirements beyond defaults

## Installation

### From Source

```bash
git clone https://github.com/yourusername/prompt-evaluator.git
cd prompt-evaluator
pip install -r requirements.txt
```

### Via pip (coming soon)

```bash
pip install prompt-evaluator
```

### Prerequisites

- Python 3.8 or higher
- Anthropic API key (get one at [anthropic.com](https://www.anthropic.com))

### Setup

1. Clone or install the project
2. Create a `.env` file in the project root:
   ```bash
   ANTHROPIC_API_KEY=sk-ant-your-key-here
   ```
3. Done! Ready to evaluate prompts.

## Quick Start

### Option 1: Web UI (Recommended for Most Users)

The easiest way to use Prompt Evaluator with a clean, intuitive interface:

```bash
python web_app.py
```

Then open `http://localhost:5000` in your browser.

For detailed web UI instructions, see [WEB_UI_GUIDE.md](WEB_UI_GUIDE.md)

**Web UI Features:**
- 🎨 Clean, minimalistic interface with light colors
- 📝 Simple form for task description and prompt template
- ➕ Easy parameter management
- 📊 Real-time progress tracking
- 📥 Direct download links for JSON and HTML results

### Option 2: Interactive CLI

For command-line lovers:

```bash
python evaluate.py
```

This launches an interactive wizard that guides you through:
1. Describing your task
2. Defining input parameters
3. Setting number of test cases
4. Adding optional grading criteria
5. Entering your prompt template

Example workflow:

```
PROMPT EVALUATOR
===============================================

Describe the task your prompt should accomplish:
> Write concise meal plans for athletes

Define the input parameters:
height: The athlete's height in centimeters
weight: The athlete's weight in kilograms
goal: Fitness goal (muscle gain, weight loss, etc.)
restrictions: Dietary restrictions or allergies
done

How many test cases should be generated? (default: 3): 5

Any extra grading criteria?
> Must include specific portion sizes in grams

[Framework generates test cases, runs evaluation, produces report]

EVALUATION RESULTS
===============================================
Total Test Cases: 5
Average Score:   8.4 / 10
Pass Rate (≥7):  5/5 (100.0%)

✓ Results saved to:
  - evaluation_results.json (detailed scores & reasoning)
  - evaluation_report.html (interactive report)
```

### Programmatic Usage

```python
from prompt_evaluation_engine import PromptEvaluator, add_user_message, chat

# Initialize
evaluator = PromptEvaluator(max_concurrent_tasks=1)

# Generate test cases
dataset = evaluator.generate_dataset(
    task_description="Extract key topics from text passages",
    prompt_inputs_spec={
        "content": "A text passage to analyze",
        "num_topics": "Number of topics to extract"
    },
    num_cases=5,
    output_file="dataset.json"
)

# Define your prompt
def my_prompt(inputs):
    prompt = f"""
    Extract {inputs['num_topics']} key topics from:
    
    {inputs['content']}
    """
    messages = []
    add_user_message(messages, prompt)
    return chat(messages)

# Run evaluation
results = evaluator.run_evaluation(
    run_prompt_function=my_prompt,
    dataset_file="dataset.json",
    extra_criteria="Topics should be distinct and relevant",
    json_output_file="results.json",
    html_output_file="report.html"
)

# Access results
for result in results:
    print(f"Score: {result['score']}/10 - {result['reasoning']}")
```

## Examples

See the `examples/` directory for complete working examples:

- **meal_plan_evaluator.py** - Evaluate meal planning prompts
- **content_summarizer.py** - Test content summarization prompts
- **code_generator.py** - Evaluate code generation prompts
- **data_analyzer.py** - Test data analysis and interpretation prompts

Run any example:

```bash
python examples/meal_plan_evaluator.py
```

## Output Files

### evaluation_results.json
Structured JSON containing all evaluation data:
```json
[
  {
    "output": "Generated response text...",
    "test_case": {
      "scenario": "Test scenario description",
      "prompt_inputs": {
        "input1": "value1",
        "input2": "value2"
      },
      "solution_criteria": ["criterion1", "criterion2"]
    },
    "score": 8,
    "reasoning": "Explanation of score..."
  }
]
```

### evaluation_report.html
Beautiful interactive report showing:
- 📊 Summary statistics (average score, pass rate, min/max)
- 🎨 Color-coded score indicators
- 📋 Detailed results table
- 💡 Grading reasoning for each test case

## Scoring System

| Score Range | Meaning |
|---|---|
| **1-3** | Fails mandatory requirements |
| **4-6** | Meets mandatory requirements, significant issues |
| **7-8** | Meets all requirements, minor issues |
| **9-10** | Meets all criteria perfectly |

## Configuration

### Concurrency
Adjust parallel workers (default: 1, safest):

```python
evaluator = PromptEvaluator(max_concurrent_tasks=3)
```

⚠️ Higher concurrency = faster but risk of API rate limits

### Custom Criteria
Define specific evaluation requirements:

```python
criteria = """
MANDATORY:
- Must include all required fields
- Must maintain factual accuracy
- Must follow formatting guidelines

OPTIONAL:
- Could include additional context
- Could provide examples
"""

results = evaluator.run_evaluation(
    run_prompt_function=my_prompt,
    dataset_file="dataset.json",
    extra_criteria=criteria
)
```

## Architecture

### Core Components

**prompt_evaluation_engine.py**
- `PromptEvaluator` - Main evaluation orchestrator
- `generate_prompt_evaluation_report()` - HTML report generator
- Helper functions for Claude API interaction

**evaluate.py**
- User-friendly CLI interface
- Interactive input collection
- Result summarization
- Entry point for end users

### Design Philosophy

Implementation details are completely hidden from users. Users only:
1. Define their task
2. Specify their prompt
3. Receive results and metrics

This separation ensures simplicity and maintainability.

## API Reference

### PromptEvaluator

#### `__init__(max_concurrent_tasks=3)`
Initialize the evaluator with concurrency settings.

#### `generate_dataset(task_description, prompt_inputs_spec, num_cases, output_file)`
Generate test cases for your task.

**Parameters:**
- `task_description` (str): Clear description of what the prompt does
- `prompt_inputs_spec` (dict): Input parameter definitions
- `num_cases` (int): Number of test cases to generate
- `output_file` (str): Where to save the dataset

**Returns:** List of test cases

#### `run_evaluation(run_prompt_function, dataset_file, extra_criteria, json_output_file, html_output_file)`
Run full evaluation pipeline.

**Parameters:**
- `run_prompt_function` (callable): Function that executes your prompt
- `dataset_file` (str): Path to generated dataset
- `extra_criteria` (str, optional): Additional grading requirements
- `json_output_file` (str): Output JSON file path
- `html_output_file` (str): Output HTML report path

**Returns:** List of evaluation results with scores

### Helper Functions

#### `add_user_message(messages, text)`
Add a user message to the conversation history.

#### `add_assistant_message(messages, text)`
Add an assistant message to the conversation history.

#### `chat(messages, system=None, temperature=1.0, stop_sequences=[])`
Send messages to Claude and get a response.

## Troubleshooting

### API Key Issues

**Error: "ANTHROPIC_API_KEY not found"**

Make sure `.env` exists in your project root:
```
ANTHROPIC_API_KEY=sk-ant-your-actual-key
```

### Rate Limiting

**Error: "Rate limit exceeded"**

Reduce concurrency:
```python
evaluator = PromptEvaluator(max_concurrent_tasks=1)
```

Or reduce test case count.

### Slow Evaluation

- Reduce `num_cases`
- Make your prompt template concise
- Decrease `max_concurrent_tasks`

### Poor Test Quality

- Write more detailed task descriptions
- Define input parameters clearly
- Specify expected behavior in criteria

## Contributing

Contributions welcome! Areas for improvement:

- Additional evaluation metrics
- More sophisticated test case generation
- Advanced filtering and analysis tools
- Performance optimizations
- Documentation improvements

Please open issues or submit PRs!

## Roadmap

- [ ] Web UI for evaluation
- [ ] Prompt versioning and comparison
- [ ] Batch evaluation across multiple prompts
- [ ] Integration with popular LLM frameworks
- [ ] Automated prompt optimization
- [ ] Analytics dashboard
- [ ] PyPI package distribution

## Use Cases

✅ **Prompt Engineering** - Optimize and test prompts before production

✅ **Research** - Evaluate prompt techniques systematically

✅ **Quality Assurance** - Ensure consistent prompt performance

✅ **A/B Testing** - Compare different prompt versions

✅ **Team Workflows** - Standardize prompt evaluation across teams

✅ **Application Development** - Test prompts for production applications

## Limitations

- Test quality depends on how well you define criteria
- Evaluation costs API credits (Claude API)
- Large evaluations take time
- HTML reports best viewed in modern browsers

## License

MIT License - see [LICENSE](LICENSE) file for details

## Support

- 📖 Read the [full documentation](README.md)
- 💬 Check [examples/](examples/) for working code
- 🐛 Report issues on GitHub
- 💡 Suggest features and improvements

## Citation

If you use Prompt Evaluator in your research, please cite:

```bibtex
@software{prompt_evaluator_2026,
  title={Prompt Evaluator: Automated Framework for AI Prompt Evaluation},
  author={Your Name},
  year={2026},
  url={https://github.com/yourusername/prompt-evaluator}
}
```

## Acknowledgments

Built with:
- [Anthropic Claude API](https://www.anthropic.com)
- [Python](https://www.python.org)
- Community feedback and contributions

---

**Happy prompt evaluating! 🚀**

Questions? Open an issue or start a discussion on GitHub.
