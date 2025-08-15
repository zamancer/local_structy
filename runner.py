#!/usr/bin/env python3
"""
Coding Challenge Runner
Usage:
  python runner.py run <exercise_name>     # Run the code directly
  python runner.py submit <exercise_name>  # Test against test cases
  python runner.py solution <exercise_name> # Run solution against test cases
"""

import sys
import importlib.util
from pathlib import Path


def load_exercise_module(exercise_name):
    """Load the exercise module dynamically."""
    exercise_path = Path(f"exercises/{exercise_name}/exercise.py")
    if not exercise_path.exists():
        print(f"Error: Exercise '{exercise_name}' not found at {exercise_path}")
        return None

    spec = importlib.util.spec_from_file_location("exercise", exercise_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_solution_module(exercise_name):
    """Load the solution module dynamically."""
    solution_path = Path(f"exercises/{exercise_name}/solution.py")
    if not solution_path.exists():
        print(f"Error: Solution '{exercise_name}' not found at {solution_path}")
        return None

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_exercise(exercise_name):
    """Run the exercise code directly (like Structy's Run button)."""
    module = load_exercise_module(exercise_name)
    if module:
        print(f"Running {exercise_name}...")
        # The exercise file should have runnable code at module level


def submit_exercise(exercise_name):
    """Test the exercise against test cases (like Structy's Submit button)."""
    module = load_exercise_module(exercise_name)
    if not module:
        return

    # Look for test cases
    test_path = Path(f"exercises/{exercise_name}/tests.py")
    if not test_path.exists():
        print(f"No tests found for {exercise_name}")
        return

    # Load test module
    spec = importlib.util.spec_from_file_location("tests", test_path)
    test_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(test_module)

    # Run tests
    if hasattr(test_module, "run_tests"):
        print(f"Testing {exercise_name}...")
        test_module.run_tests(module)
    else:
        print("No run_tests function found in tests.py")


def run_solution(exercise_name):
    """Run the solution against test cases."""
    module = load_solution_module(exercise_name)
    if not module:
        return

    # Look for test cases
    test_path = Path(f"exercises/{exercise_name}/tests.py")
    if not test_path.exists():
        print(f"No tests found for {exercise_name}")
        return

    # Load test module
    spec = importlib.util.spec_from_file_location("tests", test_path)
    test_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(test_module)

    # Run tests
    if hasattr(test_module, "run_tests"):
        print(f"Testing solution for {exercise_name}...")
        test_module.run_tests(module)
    else:
        print("No run_tests function found in tests.py")


def main():
    if len(sys.argv) != 3:
        print("Usage: python runner.py [run|submit|solution] <exercise_name>")
        return

    command = sys.argv[1]
    exercise_name = sys.argv[2]

    if command == "run":
        run_exercise(exercise_name)
    elif command == "submit":
        submit_exercise(exercise_name)
    elif command == "solution":
        run_solution(exercise_name)
    else:
        print("Invalid command. Use 'run', 'submit', or 'solution'")


if __name__ == "__main__":
    main()
