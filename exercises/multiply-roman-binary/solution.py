def multiply_roman_by_binary(roman, binary_str):
    decimal_roman = roman_to_int(roman)
    decimal_binary = binary_to_decimal(binary_str)
    return decimal_roman * decimal_binary


def roman_to_int(s):
    # Dictionary with Roman values
    roman_values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

    total = 0  # Final result
    i = 0  # Traversal index

    while i < len(s):
        current_value = roman_values[s[i]]

        # Check if there's a next character
        if i + 1 < len(s):
            next_value = roman_values[s[i + 1]]

            # If current value is less than next, it's a case like IV or IX
            if current_value < next_value:
                total += next_value - current_value
                i += 2  # Skip both characters
                continue

        # If not a special case, simply add the current value
        total += current_value
        i += 1

    return total


def binary_to_decimal(binary_str):
    result = 0  # Accumulate decimal value here

    for digit in binary_str:
        # Multiply current number by 2 (shift left)
        result = result * 2

        # If digit is '1', add 1
        if digit == "1":
            result += 1
        # If it's '0', don't do anything extra

    return result
