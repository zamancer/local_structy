def run_tests(module):
    """Run test cases for day01-slicing-basics exercise."""
    extract_elements = module.extract_elements
    slice_practice = module.slice_practice
    array_split_halves = module.array_split_halves
    safe_slice = module.safe_slice

    passed = 0
    failed = 0

    def test_case(func_name, args, expected, test_num):
        nonlocal passed, failed
        try:
            if func_name == "extract_elements":
                result = extract_elements(*args)
            elif func_name == "slice_practice":
                result = slice_practice(*args)
            elif func_name == "array_split_halves":
                result = array_split_halves(*args)
            elif func_name == "safe_slice":
                result = safe_slice(*args)

            if result == expected:
                print(f"✓ Test {test_num}: {func_name}{args} = {result}")
                passed += 1
            else:
                print(
                    f"✗ Test {test_num}: {func_name}{args} = {result}, expected {expected}"
                )
                failed += 1
        except Exception as e:
            print(
                f"✗ Test {test_num}: {func_name}{args} raised {type(e).__name__}: {e}"
            )
            failed += 1

    print("Testing extract_elements function:")
    print("-" * 40)

    # Basic operations tests
    test_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    test_case("extract_elements", (test_array, "first_3"), [1, 2, 3], 1)
    test_case("extract_elements", (test_array, "last_3"), [8, 9, 10], 2)
    test_case("extract_elements", (test_array, "middle"), [3, 4, 5, 6], 3)
    test_case("extract_elements", (test_array, "every_second"), [1, 3, 5, 7, 9], 4)
    test_case(
        "extract_elements", (test_array, "reverse"), [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 5
    )

    # Edge cases for extract_elements
    test_case(
        "extract_elements", ([1, 2], "first_3"), [1, 2], 6
    )  # Shorter than requested
    test_case("extract_elements", ([1], "last_3"), [1], 7)  # Much shorter
    test_case("extract_elements", ([], "reverse"), [], 8)  # Empty array

    print("\nTesting slice_practice function:")
    print("-" * 40)

    expected_dict = {
        "first_3": [1, 2, 3],
        "last_3": [8, 9, 10],
        "middle": [3, 4, 5, 6],
        "every_second": [1, 3, 5, 7, 9],
        "reverse": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
    }
    test_case("slice_practice", (test_array,), expected_dict, 9)

    # Test with shorter array
    short_array = [1, 2, 3]
    expected_short = {
        "first_3": [1, 2, 3],
        "last_3": [1, 2, 3],
        "middle": [3],  # Element at index 2
        "every_second": [1, 3],
        "reverse": [3, 2, 1],
    }
    test_case("slice_practice", (short_array,), expected_short, 10)

    print("\nTesting array_split_halves function:")
    print("-" * 40)

    test_case("array_split_halves", ([1, 2, 3, 4, 5, 6],), ([1, 2, 3], [4, 5, 6]), 11)
    test_case("array_split_halves", ([1, 2, 3, 4, 5],), ([1, 2], [3, 4, 5]), 12)
    test_case("array_split_halves", ([1],), ([], [1]), 13)
    test_case("array_split_halves", ([],), ([], []), 14)
    test_case("array_split_halves", ([1, 2],), ([1], [2]), 15)
    test_case("array_split_halves", ([1, 2, 3, 4],), ([1, 2], [3, 4]), 16)

    print("\nTesting safe_slice function:")
    print("-" * 40)

    # Normal cases
    test_case("safe_slice", (test_array, 1, 4, 1), [2, 3, 4], 17)
    test_case("safe_slice", (test_array, 0, 5, 2), [1, 3, 5], 18)
    test_case("safe_slice", (test_array, -3, None, 1), [8, 9, 10], 19)
    test_case("safe_slice", (test_array, None, 3, 1), [1, 2, 3], 20)
    test_case(
        "safe_slice", (test_array, None, None, -1), [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 21
    )

    # Edge cases
    test_case("safe_slice", (test_array, 10, 20, 1), [], 22)  # Out of bounds
    test_case("safe_slice", (test_array, -100, -50, 1), [], 23)  # Very negative indices
    test_case(
        "safe_slice", (test_array, 5, 2, 1), [], 24
    )  # Start > end with positive step
    test_case(
        "safe_slice", (test_array, 1, 4, 0), [], 25
    )  # Step of 0 should return empty
    test_case("safe_slice", ([], 0, 1, 1), [], 26)  # Empty array

    # Negative step cases
    test_case("safe_slice", (test_array, 8, 3, -1), [9, 8, 7, 6, 5], 27)
    test_case("safe_slice", (test_array, None, None, -2), [10, 8, 6, 4, 2], 28)

    print(f"\n{'=' * 50}")
    print(f"Results: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 All tests passed! Great job mastering array slicing!")
        print("\nNext steps:")
        print("- Try to complete all functions in under 5 minutes")
        print("- Move on to day02-slicing-advanced")
    else:
        print(f"❌ {failed} test(s) failed")
        print("\nTips:")
        print("- Review Python slicing syntax: arr[start:end:step]")
        print("- Remember: start is inclusive, end is exclusive")
        print("- Use negative indices to count from the end")
        print("- Check the instructions.md file for examples")
