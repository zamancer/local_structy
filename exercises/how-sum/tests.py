def run_tests(module):
    """Run test cases for the howSum exercise."""
    howSum = module.howSum

    test_cases = [
        # Basic cases from can-sum
        ((7, [5, 3, 4, 7]), "valid_sum"),  # Should return array that sums to 7
        ((7, [2, 4]), None),  # Should return None
        ((8, [2, 3, 5]), "valid_sum"),  # Should return array that sums to 8
        ((300, [7, 14]), None),  # Should return None
        ((0, [1, 2, 3]), "valid_sum"),  # Should return [] (empty array sums to 0)
        ((1, []), None),  # Should return None
        ((5, [5]), "valid_sum"),  # Should return [5]
        ((6, [2, 4]), "valid_sum"),  # Should return array that sums to 6
        ((15, [3, 5]), "valid_sum"),  # Should return array that sums to 15
        ((100, [25, 50]), "valid_sum"),  # Should return array that sums to 100
        ((11, [2, 4, 6, 8]), None),  # Should return None
        ((13, [3, 7]), "valid_sum"),  # Should return array that sums to 13
        ((1000, [7, 14, 21]), None),  # Large case - should return None
        (
            (500, [25, 50, 100, 200]),
            "valid_sum",
        ),  # Large case - should return valid array
        ((300, [1, 5, 10, 25]), "valid_sum"),  # Large case requiring memoization
    ]

    passed = 0
    failed = 0

    for i, (args, expected) in enumerate(test_cases, 1):
        try:
            result = howSum(*args)
            target_sum, numbers = args

            if expected is None:
                # Should return None
                if result is None:
                    print(f"✓ Test {i}: howSum{args} = {result}")
                    passed += 1
                else:
                    print(f"✗ Test {i}: howSum{args} = {result}, expected None")
                    failed += 1
            elif expected == "valid_sum":
                # Should return an array that sums to target_sum
                if result is None:
                    print(
                        f"✗ Test {i}: howSum{args} = None, expected array that sums to {target_sum}"
                    )
                    failed += 1
                elif not isinstance(result, list):
                    print(f"✗ Test {i}: howSum{args} = {result}, expected list")
                    failed += 1
                elif sum(result) != target_sum:
                    print(
                        f"✗ Test {i}: howSum{args} = {result}, sum is {sum(result)}, expected {target_sum}"
                    )
                    failed += 1
                elif not all(num in numbers for num in result):
                    print(
                        f"✗ Test {i}: howSum{args} = {result}, contains numbers not in input array"
                    )
                    failed += 1
                else:
                    print(f"✓ Test {i}: howSum{args} = {result}")
                    passed += 1
        except Exception as e:
            print(f"✗ Test {i}: howSum{args} raised {type(e).__name__}: {e}")
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {failed} test(s) failed")
