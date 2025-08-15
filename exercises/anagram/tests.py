def run_tests(module):
    """Run test cases for the anagram exercise."""
    anagrams = module.anagrams

    test_cases = [
        (("restful", "fluster"), True),
        (("cats", "tocs"), False),
        (("monkeyswrite", "newyorktimes"), True),
        (("paper", "reapa"), False),
        (("elbow", "below"), True),
        (("tax", "taxi"), False),
        (("listen", "silent"), True),
        (("a", "aa"), False),
        (("", ""), True),
        (("ab", "ba"), True),
    ]

    passed = 0
    failed = 0

    for i, (args, expected) in enumerate(test_cases, 1):
        try:
            result = anagrams(*args)
            if result == expected:
                print(f"✓ Test {i}: anagrams{args} = {result}")
                passed += 1
            else:
                print(f"✗ Test {i}: anagrams{args} = {result}, expected {expected}")
                failed += 1
        except Exception as e:
            print(f"✗ Test {i}: anagrams{args} raised {type(e).__name__}: {e}")
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {failed} test(s) failed")
