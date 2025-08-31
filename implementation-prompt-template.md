# Generic Exercise Implementation Prompt

Use this prompt template when you want Claude to implement any specific exercise from your DSA training plan.

## Prompt Template:

```
I need you to implement a complete coding exercise for my DSA practice repository. Here are the details:

**Exercise Directory**: exercises/[EXERCISE_NAME]/
**Repository Structure**: This follows the local_structy format from my README.md

**Your Task**:
1. Read the instructions.md file to understand what needs to be implemented
2. Create a complete exercise.py file with empty function templates (with TODOs)
3. Create a complete solution.py file with working implementations
4. Create a comprehensive tests.py file with the run_tests(module) function
5. Make sure all files follow the existing patterns in the repository

**Important Notes**:
- The instructions.md file already exists and contains all the requirements
- Follow the exact function signatures specified in the instructions
- Write comprehensive test cases that cover all examples and edge cases mentioned
- Use the same testing format as other exercises in the repo
- All implementations should be in English (comments, variable names, etc.)
- Include example usage in both exercise.py and solution.py files
- Test the solution.py against the tests to ensure everything works

**Exercise to Implement**: [EXERCISE_NAME]

Please implement all the required files (exercise.py, solution.py, tests.py) based on the instructions.md file that already exists in that directory.
```

## How to Use This Prompt:

1. **Replace `[EXERCISE_NAME]`** with the specific exercise directory name, e.g.:

   - `week1-day02-slicing-advanced`
   - `week1-day03-array-search`
   - `week1-day04-search-conditions`
   - etc.

2. **Copy the prompt** and send it to Claude

3. **Claude will**:
   - Read the existing instructions.md
   - Create exercise.py with empty function templates
   - Create solution.py with complete working implementations
   - Create tests.py with comprehensive test cases
   - Ensure everything works together

## Example Usage:

```
I need you to implement a complete coding exercise for my DSA practice repository. Here are the details:

**Exercise Directory**: exercises/week1-day02-slicing-advanced/
**Repository Structure**: This follows the local_structy format from my README.md

**Your Task**:
1. Read the instructions.md file to understand what needs to be implemented
2. Create a complete exercise.py file with empty function templates (with TODOs)
3. Create a complete solution.py file with working implementations
4. Create a comprehensive tests.py file with the run_tests(module) function
5. Make sure all files follow the existing patterns in the repository

**Important Notes**:
- The instructions.md file already exists and contains all the requirements
- Follow the exact function signatures specified in the instructions
- Write comprehensive test cases that cover all examples and edge cases mentioned
- Use the same testing format as other exercises in the repo
- All implementations should be in English (comments, variable names, etc.)
- Include example usage in both exercise.py and solution.py files
- Test the solution.py against the tests to ensure everything works

**Exercise to Implement**: week1-day02-slicing-advanced

Please implement all the required files (exercise.py, solution.py, tests.py) based on the instructions.md file that already exists in that directory.
```

## Expected Deliverables from Claude:

✅ `exercise.py` - Empty function templates with TODOs and example usage
✅ `solution.py` - Complete working implementations with example usage  
✅ `tests.py` - Comprehensive test suite with run_tests(module) function
✅ Verification that solution.py passes all tests
✅ Proper error handling and edge case coverage

## Benefits of This Approach:

- **Consistent**: Same format for all exercises
- **Complete**: Gets all required files at once
- **Tested**: Claude verifies implementations work
- **Ready to Use**: Can immediately practice with `python3 runner.py run [exercise]`
