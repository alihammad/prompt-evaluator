"""
Example: Meal Plan Evaluator

This example demonstrates how to use the Prompt Evaluator framework
to evaluate meal planning prompts for athletes.

Run this script:
    python examples/meal_plan_evaluator.py
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from prompt_evaluation_engine import PromptEvaluator, add_user_message, chat


def main():
    """Run a complete evaluation of a meal planning prompt."""
    
    print("=" * 70)
    print("MEAL PLAN EVALUATOR EXAMPLE")
    print("=" * 70)
    print()
    
    # Initialize evaluator
    evaluator = PromptEvaluator(max_concurrent_tasks=1)
    
    # Define the task
    task_description = "Write a concise, nutritionally balanced 1-day meal plan for a single athlete"
    
    print(f"Task: {task_description}")
    print()
    
    # Define input parameters
    prompt_inputs_spec = {
        "height": "The athlete's height in centimeters",
        "weight": "The athlete's weight in kilograms",
        "goal": "The athlete's specific goal (e.g., weight loss, muscle gain, endurance training)",
        "restrictions": "Any specific dietary restrictions or allergies (e.g., gluten-free, nut-free, lactose intolerant)"
    }
    
    print("Generating diverse test cases...")
    print()
    
    # Generate dataset
    dataset = evaluator.generate_dataset(task_description=task_description, prompt_inputs_spec=prompt_inputs_spec, num_cases=3, output_file="dataset.json")
    
    print(f"✓ Generated {len(dataset)} test cases")
    print()
    
    # Define the prompt to evaluate
    def run_prompt(prompt_inputs):
        """Your meal planning prompt."""
        prompt = f"""
        Generate a one day meal plan for an athlete with the following characteristics:
        
        <athlete_information>
        - Height: {prompt_inputs['height']} cm
        - Weight: {prompt_inputs['weight']} kg
        - Goal: {prompt_inputs['goal']}
        - Restrictions: {prompt_inputs['restrictions']}
        </athlete_information>
        
        Guidelines:
        1. Include accurate daily caloric total and macronutrient breakdown (protein, carbs, fats)
        2. Provide meals with exact food, portion sizes, and timing
        3. Specify when to eat each meal (e.g., breakfast, lunch, dinner, snacks)
        4. Use only foods that fit the dietary restrictions provided
        5. List all portion sizes in grams or milliliters
        6. Keep budget-friendly and practical for a single athlete
        7. Ensure the plan aligns with the athlete's specific goal
        """
        
        messages = []
        add_user_message(messages, prompt)
        return chat(messages)
    
    print("Running evaluation...")
    print()
    
    # Run evaluation
    results = evaluator.run_evaluation(run_prompt_function=run_prompt, dataset_file="dataset.json", extra_criteria="""
        MANDATORY:
        - Must include daily caloric total
        - Must provide macronutrient breakdown (protein, carbs, fats)
        - Must respect dietary restrictions
        - Must include specific portion sizes
        - Must provide meal timing
        
        OPTIONAL:
        - Could include micronutrient breakdown
        - Could provide shopping list
        - Could include preparation tips
        """, json_output_file="meal_plan_evaluation_results.json", html_output_file="meal_plan_evaluation_report.html")
    
    print()
    print("=" * 70)
    print("EVALUATION COMPLETE")
    print("=" * 70)
    print()
    
    # Display summary
    scores = [result["score"] for result in results]
    if scores:
        avg_score = sum(scores) / len(scores)
        min_score = min(scores)
        max_score = max(scores)
        pass_count = sum(1 for s in scores if s >= 7)
        
        print(f"📊 Results Summary:")
        print(f"   Total Test Cases: {len(results)}")
        print(f"   Average Score:   {avg_score:.1f} / 10")
        print(f"   Min Score:       {min_score} / 10")
        print(f"   Max Score:       {max_score} / 10")
        print(f"   Pass Rate (≥7):  {pass_count}/{len(results)} ({100*pass_count/len(results):.1f}%)")
        print()
        
        print("📁 Output files:")
        print("   • meal_plan_evaluation_results.json")
        print("   • meal_plan_evaluation_report.html (view in browser)")
        print()
        
        print("✓ Evaluation complete! Check the HTML report for detailed results.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nEvaluation cancelled.")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
