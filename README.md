# Local Structy

A simple Python project for practicing coding challenges similar to Structy and LeetCode platforms. This repository provides a structured environment to work on coding problems with both quick execution and comprehensive testing capabilities.

## Features

- **Run Mode**: Execute your code directly to see immediate output.
- **Submit Mode**: Test your solution against comprehensive test cases.
- **Reference Solutions**: Keep both your working attempts and reference implementations.

## Setup and Installation

### Prerequisites

- Python 3.x installed on your system

### Initial Setup

1. **Clone the repository** (or download as ZIP):

   ```bash
   git clone <your-repo-url>
   cd local_structy
   ```

2. **Create and activate a virtual environment**:

   ```bash
   # Create virtual environment
   python3 -m venv venv

   # Activate virtual environment
   # On macOS/Linux:
   source venv/bin/activate

   # On Windows:
   # venv\Scripts\activate
   ```

3. **Install dependencies** (if any):

   ```bash
   pip install -r requirements.txt
   ```

4. **Verify setup**:
   ```bash
   python3 runner.py run anagram
   ```

> **Note**: Remember to activate your virtual environment (`source venv/bin/activate`) each time you work on the project.

## Project Structure

```
local_structy/
├── README.md                    # This file
├── runner.py                    # Main runner script
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore patterns
├── venv/                        # Virtual environment (ignored by git)
└── exercises/
    └── problem_name/
        ├── exercise.py         # Your working solution
        ├── solution.py         # Reference implementation (optional)
        ├── tests.py            # Test cases
        └── instructions.md     # Problem description
```

## How to Run Exercises

### Running Your Code

#### Run Mode (Quick Execution)

Execute your code directly to see immediate output:

```bash
python3 runner.py run <exercise_name>
```

This will run the code in `exercises/<exercise_name>/exercise.py` and show any print statements or example executions.

#### Submit Mode (Test Against Cases)

Test your solution against all test cases:

```bash
python3 runner.py submit <exercise_name>
```

This will run your `exercise.py` code against the test cases defined in `tests.py` and show pass/fail results.

#### Solution Mode (Test Reference Solution)

Test the reference solution against all test cases:

```bash
python3 runner.py solution <exercise_name>
```

This will run the `solution.py` code against the test cases to show you how the reference implementation performs.

### Example

```bash
# Run the anagram exercise directly
python3 runner.py run anagram

# Test the anagram exercise against all test cases
python3 runner.py submit anagram

# Test the reference solution against all test cases
python3 runner.py solution anagram
```

## Creating New Exercises

1. **Create the exercise directory**:

   ```bash
   mkdir -p exercises/new_problem
   ```

2. **Add the required files**:

   - `exercise.py` - Your working solution
   - `instructions.md` - Problem description and examples
   - `tests.py` - Test cases with a `run_tests(module)` function
   - `solution.py` - Reference implementation (optional)

3. **Test your setup**:
   ```bash
   python3 runner.py run new_problem
   python3 runner.py submit new_problem
   python3 runner.py solution new_problem  # if solution.py exists
   ```

## File Templates

### exercise.py

```python
def your_function(param1, param2):
    """
    Problem description here.
    """
    # Your implementation here
    pass

# Example usage for run mode
if __name__ == "__main__":
    print("Testing your_function:")
    print(f"your_function(example1) = {your_function(example1)}")
```

### tests.py

```python
def run_tests(module):
    """Run test cases for the exercise."""
    your_function = module.your_function

    test_cases = [
        ((input1, input2), expected_output),
        # Add more test cases...
    ]

    passed = 0
    failed = 0

    for i, (args, expected) in enumerate(test_cases, 1):
        try:
            result = your_function(*args)
            if result == expected:
                print(f"✓ Test {i}: your_function{args} = {result}")
                passed += 1
            else:
                print(f"✗ Test {i}: your_function{args} = {result}, expected {expected}")
                failed += 1
        except Exception as e:
            print(f"✗ Test {i}: your_function{args} raised {type(e).__name__}: {e}")
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {failed} test(s) failed")
```

## Available Exercises

- **anagram**: Check if two strings are anagrams of each other
- **multiply-roman-binary**: Multiply Roman numerals by binary numbers
- **social-network-spread**: Calculate influence spread in social networks with depth limits
