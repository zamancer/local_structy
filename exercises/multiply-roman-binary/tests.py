def run_tests(module):
    """Run test cases for the multiply-roman-binary exercise."""
    multiply_roman_by_binary = module.multiply_roman_by_binary

    test_cases = [
        # Basic examples from instructions
        (("X", "101"), 50),  # 10 * 5 = 50
        (("IV", "11"), 12),  # 4 * 3 = 12
        (("MCMXC", "1101"), 25870),  # 1990 * 13 = 25870
        (("III", "111"), 21),  # 3 * 7 = 21
        # Single character Romans
        (("I", "1"), 1),  # 1 * 1 = 1
        (("V", "10"), 10),  # 5 * 2 = 10
        (("X", "11"), 30),  # 10 * 3 = 30
        (("L", "1000"), 400),  # 50 * 8 = 400
        (("C", "1"), 100),  # 100 * 1 = 100
        (("D", "10"), 1000),  # 500 * 2 = 1000
        (("M", "1"), 1000),  # 1000 * 1 = 1000
        # Complex Romans with subtractions
        (("IX", "100"), 36),  # 9 * 4 = 36
        (("XL", "10"), 80),  # 40 * 2 = 80
        (("XC", "11"), 270),  # 90 * 3 = 270
        (("CD", "101"), 2000),  # 400 * 5 = 2000
        (("CM", "110"), 5400),  # 900 * 6 = 5400
        (("CDXLIV", "1010"), 4440),  # 444 * 10 = 4440
        # Binary edge cases
        (("V", "0"), 0),  # 5 * 0 = 0
        (("II", "1"), 2),  # 2 * 1 = 2
        (("III", "0000"), 0),  # 3 * 0 = 0
        (("VII", "1111"), 105),  # 7 * 15 = 105
        # Large numbers
        (("MMMCMXCIX", "1"), 3999),  # 3999 * 1 = 3999 (max valid Roman)
        (("MMMCMXCIX", "10"), 7998),  # 3999 * 2 = 7998
        (("M", "1111111111"), 1023000),  # 1000 * 1023 = 1023000 (large binary)
        # Mixed complexity
        (("XLII", "101010"), 1764),  # 42 * 42 = 1764
        (("LXIV", "1000000"), 4096),  # 64 * 64 = 4096
        (("CXXV", "1001"), 1125),  # 125 * 9 = 1125
        # Additional edge cases
        (("MCDXLIV", "1111"), 21660),  # 1444 * 15 = 21660
        (("DCCC", "101"), 4000),  # 800 * 5 = 4000
        (("CMLII", "1100"), 11424),  # 952 * 12 = 11424
    ]

    passed = 0
    failed = 0

    for i, (args, expected) in enumerate(test_cases, 1):
        try:
            result = multiply_roman_by_binary(*args)
            if result == expected:
                print(f"✓ Test {i}: multiply_roman_by_binary{args} = {result}")
                passed += 1
            else:
                print(
                    f"✗ Test {i}: multiply_roman_by_binary{args} = {result}, expected {expected}"
                )
                failed += 1
        except Exception as e:
            print(
                f"✗ Test {i}: multiply_roman_by_binary{args} raised {type(e).__name__}: {e}"
            )
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {failed} test(s) failed")
