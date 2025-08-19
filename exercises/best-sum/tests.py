def run_tests(module):
    """Run test cases for the best_sum exercise."""
    best_sum = module.best_sum

    test_cases = [
        # Examples from exercise.py
        ((7, [5, 3, 4, 7]), [7]),  # Expected: [7]
        ((7, [2, 4]), None),  # Expected: None
        ((8, [2, 3, 5]), [3, 5]),  # Expected: [3, 5]
        ((300, [7, 14]), None),  # Expected: None
        ((100, [1, 2, 5, 25]), [25, 25, 25, 25]),  # Expected: [25, 25, 25, 25]
        # Additional test cases
        ((0, [1, 2, 3]), []),  # Edge case: target 0
        ((1, []), None),  # Edge case: empty array
        ((6, [2, 4]), [2, 4]),  # Should prefer shorter combination
        ((10, [1, 5, 10]), [10]),  # Should pick single element over multiple
        ((50, [1, 10, 25]), [25, 25]),  # Should prefer fewer larger numbers
    ]

    passed = 0
    failed = 0

    for i, (args, expected) in enumerate(test_cases, 1):
        try:
            result = best_sum(*args)
            target_sum, numbers = args

            if expected is None:
                # Should return None
                if result is None:
                    print(f"✓ Test {i}: best_sum{args} = {result}")
                    passed += 1
                else:
                    print(f"✗ Test {i}: best_sum{args} = {result}, expected None")
                    failed += 1
            else:
                # Should return shortest valid combination
                if result is None:
                    print(f"✗ Test {i}: best_sum{args} = None, expected {expected}")
                    failed += 1
                elif not isinstance(result, list):
                    print(f"✗ Test {i}: best_sum{args} = {result}, expected list")
                    failed += 1
                elif sum(result) != target_sum:
                    print(
                        f"✗ Test {i}: best_sum{args} = {result}, sum is {sum(result)}, expected {target_sum}"
                    )
                    failed += 1
                elif not all(num in numbers for num in result):
                    print(
                        f"✗ Test {i}: best_sum{args} = {result}, contains numbers not in input array"
                    )
                    failed += 1
                elif len(result) != len(expected):
                    print(
                        f"✗ Test {i}: best_sum{args} = {result} (length {len(result)}), expected length {len(expected)}"
                    )
                    failed += 1
                else:
                    print(f"✓ Test {i}: best_sum{args} = {result}")
                    passed += 1
        except Exception as e:
            print(f"✗ Test {i}: best_sum{args} raised {type(e).__name__}: {e}")
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {failed} test(s) failed")
