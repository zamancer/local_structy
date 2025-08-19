def run_tests(module):
    """Run test cases for the canSum exercise."""
    canSum = module.canSum

    test_cases = [
        ((7, [5, 3, 4, 7]), True),
        ((7, [2, 4]), False),
        ((8, [2, 3, 5]), True),
        ((300, [7, 14]), False),
        ((0, [1, 2, 3]), True),
        ((1, []), False),
        ((5, [5]), True),
        ((6, [2, 4]), True),
        ((15, [3, 5]), True),
        ((100, [25, 50]), True),
        ((11, [2, 4, 6, 8]), False),
        ((13, [3, 7]), True),
        ((1000, [7, 14, 21]), False),
        ((300, [7, 14]), False),
        ((500, [25, 50, 100, 200]), True),
    ]

    passed = 0
    failed = 0

    for i, (args, expected) in enumerate(test_cases, 1):
        try:
            result = canSum(*args)
            if result == expected:
                print(f"✓ Test {i}: canSum{args} = {result}")
                passed += 1
            else:
                print(f"✗ Test {i}: canSum{args} = {result}, expected {expected}")
                failed += 1
        except Exception as e:
            print(f"✗ Test {i}: canSum{args} raised {type(e).__name__}: {e}")
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {failed} test(s) failed")
