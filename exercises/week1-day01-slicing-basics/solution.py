def extract_elements(arr, operation):
    """
    Extract elements from array based on operation type.

    Args:
        arr: List of integers
        operation: String - one of "first_3", "last_3", "middle", "every_second", "reverse"

    Returns:
        List of integers based on the specified operation
    """
    if operation == "first_3":
        return arr[:3]
    elif operation == "last_3":
        return arr[-3:]
    elif operation == "middle":
        return arr[2:6]
    elif operation == "every_second":
        return arr[::2]
    elif operation == "reverse":
        return arr[::-1]
    else:
        return []


def slice_practice(arr):
    """
    Apply all slicing operations to array and return results dictionary.

    Args:
        arr: List of integers

    Returns:
        Dict with operation names as keys and sliced results as values
    """
    return {
        "first_3": arr[:3],
        "last_3": arr[-3:],
        "middle": arr[2:6],
        "every_second": arr[::2],
        "reverse": arr[::-1],
    }


def array_split_halves(arr):
    """
    Split array into two halves using slicing.

    Args:
        arr: List of integers

    Returns:
        Tuple of (first_half, second_half) where first_half is smaller for odd lengths
    """
    midpoint = len(arr) // 2
    return (arr[:midpoint], arr[midpoint:])


def safe_slice(arr, start, end, step):
    """
    Perform slicing with given parameters, handling edge cases gracefully.

    Args:
        arr: List of integers
        start: Starting index (can be None, negative, or out of bounds)
        end: Ending index (can be None, negative, or out of bounds)
        step: Step size (can be None, negative, or zero)

    Returns:
        Sliced list, or empty list if parameters are invalid
    """
    # Handle step of 0 (invalid)
    if step == 0:
        return []

    try:
        return arr[start:end:step]
    except (TypeError, ValueError):
        return []


# Example usage for run mode
if __name__ == "__main__":
    # Test array
    test_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print("=== Array Slicing Practice - SOLUTION ===")
    print(f"Original array: {test_array}")
    print()

    # Test extract_elements function
    print("Testing extract_elements:")
    operations = ["first_3", "last_3", "middle", "every_second", "reverse"]
    for op in operations:
        result = extract_elements(test_array, op)
        print(f"  {op}: {result}")
    print()

    # Test slice_practice function
    print("Testing slice_practice:")
    result_dict = slice_practice(test_array)
    for key, value in result_dict.items():
        print(f"  {key}: {value}")
    print()

    # Test array_split_halves function
    print("Testing array_split_halves:")
    test_arrays = [[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5], [1], []]
    for arr in test_arrays:
        halves = array_split_halves(arr)
        print(f"  {arr} → {halves}")
    print()

    # Test safe_slice function
    print("Testing safe_slice:")
    test_cases = [
        (test_array, 1, 4, 1),
        (test_array, 10, 20, 1),
        (test_array, -2, None, 1),
        (test_array, None, None, -1),
        (test_array, 1, 4, 0),
    ]
    for arr, start, end, step in test_cases:
        result = safe_slice(arr, start, end, step)
        print(f"  safe_slice([1,2,3...], {start}, {end}, {step}) → {result}")
