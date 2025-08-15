# Multiply Roman by Binary

This problem combines number system conversions with basic arithmetic operations.

## Problem Statement

Write a function `multiply_roman_by_binary(roman, binary_str)` that:

1. Takes a Roman numeral string (e.g., "XIV", "MCMXC")
2. Takes a binary number string (e.g., "1011", "101")
3. Converts both to decimal numbers
4. Returns their product as a decimal integer

## Function Breakdown

The solution requires implementing three functions:

### 1. `roman_to_int(s)` - Roman Numeral to Decimal Conversion

**Input**: String representing a Roman numeral (e.g., "XIV")
**Output**: Integer decimal equivalent (e.g., 14)

**Roman Numeral Rules:**

- Basic values: I=1, V=5, X=10, L=50, C=100, D=500, M=1000
- **Subtractive notation**: When a smaller numeral appears before a larger one, subtract it
  - IV = 4 (5-1), IX = 9 (10-1)
  - XL = 40 (50-10), XC = 90 (100-10)
  - CD = 400 (500-100), CM = 900 (1000-100)

### 2. `binary_to_decimal(binary_str)` - Binary to Decimal Conversion

**Input**: String representing a binary number (e.g., "1011")
**Output**: Integer decimal equivalent (e.g., 11)

**Binary Conversion Process:**

- Process each bit from left to right
- For each bit: multiply current result by 2, then add the bit value
- Example: "1011" → 0×2+1=1 → 1×2+0=2 → 2×2+1=5 → 5×2+1=11

### 3. `multiply_roman_by_binary(roman, binary_str)` - Main Function

**Input**: Roman numeral string and binary string
**Output**: Product of their decimal values

**Process:**

1. Convert Roman numeral to decimal
2. Convert binary string to decimal
3. Multiply the results
4. Return the product

## Examples

```python
multiply_roman_by_binary("X", "101")      # 10 × 5 = 50
multiply_roman_by_binary("IV", "11")      # 4 × 3 = 12
multiply_roman_by_binary("MCMXC", "1101") # 1990 × 13 = 25870
multiply_roman_by_binary("III", "111")    # 3 × 7 = 21
```

## Algorithm Details

### Roman to Integer Algorithm

1. Create a mapping of Roman symbols to values
2. Iterate through the string with index tracking
3. For each character:
   - Check if it's smaller than the next character (subtractive case)
   - If yes: add (next_value - current_value) and skip both characters
   - If no: add current_value and move to next character

### Binary to Decimal Algorithm

1. Initialize result = 0
2. For each digit in the binary string:
   - Multiply current result by 2 (left shift)
   - Add 1 if digit is '1', add 0 if digit is '0'

## Complexity Analysis

**Time Complexity:**

- Roman conversion: O(n) where n is length of Roman string
- Binary conversion: O(m) where m is length of binary string
- Overall: O(n + m)

**Space Complexity:**

- O(1) - only using constant extra space for variables and the Roman values dictionary

## Edge Cases to Consider

1. **Single character Romans**: "I", "V", "X"
2. **Complex Romans with subtractions**: "MCMXC", "CDXLIV"
3. **Binary edge cases**: "0", "1", "0000"
4. **Large numbers**: Test with maximum valid Roman numerals (up to 3999: "MMMCMXCIX")

## Common Pitfalls

1. **Roman subtraction rules**: Remember that only specific pairs can be subtracted (IV, IX, XL, XC, CD, CM)
2. **Binary processing order**: Process from left to right, not right to left
3. **String handling**: Ensure proper bounds checking when looking ahead in Roman conversion
