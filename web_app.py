"""
Web UI for Prompt Evaluator

Provides a clean, intuitive web interface for evaluating AI prompts.
Run with: python web_app.py
"""

from flask import Flask, render_template, request, jsonify, send_file, url_for
import json
import os
from pathlib import Path
from prompt_evaluation_engine import PromptEvaluator, add_user_message, chat
import threading
from datetime import datetime

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create output directory
OUTPUT_DIR = Path("evaluation_outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

# Global state for progress tracking
evaluation_state = {
    "status": "idle",
    "progress": 0,
    "message": "",
    "dataset_file": None,
    "json_file": None,
    "html_file": None,
    "error": None
}


@app.route("/")
def index():
    """Serve the main page."""
    return render_template("index.html")


@app.route("/api/evaluate", methods=["POST"])
def evaluate():
    """Start an evaluation job."""
    global evaluation_state
    
    try:
        data = request.json
        
        # Validate inputs
        task_description = data.get("task_description", "").strip()
        if not task_description:
            return jsonify({"error": "Task description is required"}), 400
        
        prompt_inputs_spec = data.get("prompt_inputs", {})
        if not prompt_inputs_spec:
            return jsonify({"error": "At least one input parameter is required"}), 400
        
        num_cases = int(data.get("num_cases", 3))
        if num_cases < 1 or num_cases > 20:
            num_cases = 3
        
        extra_criteria = data.get("extra_criteria", "").strip() or None
        prompt_template = data.get("prompt_template", "").strip()
        if not prompt_template:
            return jsonify({"error": "Prompt template is required"}), 400
        
        # Generate unique timestamp for this evaluation
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        dataset_file = OUTPUT_DIR / f"dataset_{timestamp}.json"
        json_file = OUTPUT_DIR / f"results_{timestamp}.json"
        html_file = OUTPUT_DIR / f"report_{timestamp}.html"
        
        # Reset state
        evaluation_state = {
            "status": "running",
            "progress": 0,
            "message": "Generating dataset...",
            "dataset_file": str(dataset_file),
            "json_file": str(json_file),
            "html_file": str(html_file),
            "error": None
        }
        
        # Run evaluation in background thread
        thread = threading.Thread(
            target=run_evaluation_task,
            args=(
                task_description,
                prompt_inputs_spec,
                num_cases,
                extra_criteria,
                prompt_template,
                str(dataset_file),
                str(json_file),
                str(html_file),
            )
        )
        thread.daemon = True
        thread.start()
        
        return jsonify({"status": "started"})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/status")
def status():
    """Get current evaluation status."""
    return jsonify(evaluation_state)


@app.route("/api/results")
def results():
    """Get results after evaluation completes."""
    if evaluation_state["status"] != "completed":
        return jsonify({"error": "Evaluation not completed"}), 400
    
    try:
        with open(evaluation_state["json_file"], "r") as f:
            results_data = json.load(f)
        
        scores = [r["score"] for r in results_data]
        avg_score = sum(scores) / len(scores) if scores else 0
        pass_count = sum(1 for s in scores if s >= 7)
        pass_rate = 100 * pass_count / len(scores) if scores else 0
        
        return jsonify({
            "summary": {
                "total": len(results_data),
                "average": round(avg_score, 1),
                "min": min(scores) if scores else 0,
                "max": max(scores) if scores else 0,
                "pass_rate": round(pass_rate, 1),
                "pass_count": pass_count
            },
            "json_file": url_for("download_file", filename=Path(evaluation_state["json_file"]).name),
            "html_file": url_for("download_file", filename=Path(evaluation_state["html_file"]).name)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/download/<filename>")
def download_file(filename):
    """Download generated files."""
    try:
        file_path = OUTPUT_DIR / filename
        if not file_path.exists():
            return jsonify({"error": "File not found"}), 404
        
        if filename.endswith(".html"):
            return send_file(file_path, mimetype="text/html")
        elif filename.endswith(".json"):
            return send_file(file_path, mimetype="application/json", as_attachment=True)
        else:
            return send_file(file_path)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def run_evaluation_task(task_description, prompt_inputs_spec, num_cases, extra_criteria, 
                        prompt_template, dataset_file, json_file, html_file):
    """Run the evaluation in background."""
    global evaluation_state
    
    try:
        evaluator = PromptEvaluator(max_concurrent_tasks=1)
        
        # Step 1: Generate dataset
        evaluation_state["message"] = "Generating test cases..."
        evaluation_state["progress"] = 10
        
        dataset = evaluator.generate_dataset(
            task_description=task_description,
            prompt_inputs_spec=prompt_inputs_spec,
            num_cases=num_cases,
            output_file=dataset_file,
        )
        
        evaluation_state["progress"] = 30
        evaluation_state["message"] = "Defining prompt function..."
        
        # Step 2: Define run_prompt function
        def run_prompt(prompt_inputs):
            """Execute the user's prompt with given inputs."""
            try:
                prompt = prompt_template
                for key, value in prompt_inputs.items():
                    prompt = prompt.replace(f"{{{key}}}", str(value))
                
                messages = []
                add_user_message(messages, prompt)
                return chat(messages)
            except Exception as e:
                return f"Error running prompt: {str(e)}"
        
        # Step 3: Run evaluation
        evaluation_state["message"] = "Running evaluation..."
        evaluation_state["progress"] = 50
        
        results = evaluator.run_evaluation(
            run_prompt_function=run_prompt,
            dataset_file=dataset_file,
            extra_criteria=extra_criteria,
            json_output_file=json_file,
            html_output_file=html_file,
        )
        
        evaluation_state["progress"] = 95
        evaluation_state["message"] = "Finalizing results..."
        evaluation_state["status"] = "completed"
        evaluation_state["progress"] = 100
        
    except Exception as e:
        evaluation_state["status"] = "error"
        evaluation_state["error"] = str(e)
        evaluation_state["progress"] = 0


if __name__ == "__main__":
    print("Starting Prompt Evaluator Web UI...")
    print("Open http://localhost:5000 in your browser")
    app.run(debug=True, host="localhost", port=5000)
