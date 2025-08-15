def run_tests(module):
    """Run test cases for the social-network-spread exercise."""
    influencedNodes = module.influencedNodes

    test_cases = [
        # Example 1: Linear influence chain
        # Graph: 0 → 1 → 2 → 3 → 4
        # k=2 means: level 0 (node 0) + 2 levels of influence (nodes 1,2)
        ((5, [[0, 1], [1, 2], [2, 3], [3, 4]], 2, 0), 3),
        
        # Example 2: Tree structure with branching
        # Graph:     0
        #           / \
        #          1   2
        #         /|   |\
        #        3 4   5 6
        # k=2 means: level 0 (node 0) + 2 levels of influence (all other nodes)
        ((7, [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]], 2, 0), 7),
        
        # Example 3: Limited influence depth
        # Graph: 0 → 1 → 2 → 3 → 4 → 5
        # k=3 means: node 0 + 3 levels (nodes 1,2,3)
        ((6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], 3, 0), 4),
        
        # Example 4: Isolated node (no outgoing edges)
        # Graph: 0   1 → 2 → 3
        # k=5 means: only node 0 can be reached
        ((4, [[1, 2], [2, 3]], 5, 0), 1),
        
        # Example 5: Complex network with multiple paths
        # Multiple paths to same nodes, cycles possible
        ((6, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [4, 5], [1, 5]], 3, 0), 6),
        
        # Edge case tests
        # k=0: No influence spread
        ((5, [[0, 1], [1, 2], [2, 3], [3, 4]], 0, 0), 1),
        
        # k=1: One level of influence
        ((5, [[0, 1], [1, 2], [2, 3], [3, 4]], 1, 0), 2),
        
        # Very large k
        ((5, [[0, 1], [1, 2], [2, 3], [3, 4]], 100, 0), 5),
        
        # Additional edge cases
        # Single node network
        ((1, [], 5, 0), 1),
        
        # Empty edges with multiple nodes
        ((3, [], 2, 1), 1),
        
        # Star topology (central node influences all)
        ((5, [[0, 1], [0, 2], [0, 3], [0, 4]], 1, 0), 5),
        
        # Disconnected components
        ((6, [[0, 1], [2, 3], [4, 5]], 2, 0), 2),
        
        # Different starting nodes
        ((5, [[0, 1], [1, 2], [2, 3], [3, 4]], 2, 2), 3),  # Start from middle
        ((5, [[0, 1], [1, 2], [2, 3], [3, 4]], 2, 4), 1),  # Start from end
        
        # Bidirectional-like patterns (still directed)
        ((4, [[0, 1], [1, 0], [1, 2], [2, 3]], 3, 0), 4),
        
        # Large k with small graph
        ((3, [[0, 1], [1, 2]], 1000, 0), 3),
    ]

    passed = 0
    failed = 0

    for i, (args, expected) in enumerate(test_cases, 1):
        try:
            result = influencedNodes(*args)
            if result == expected:
                n, edges, k, initial = args
                print(f"✓ Test {i}: influencedNodes(n={n}, k={k}, initial={initial}) = {result}")
                passed += 1
            else:
                n, edges, k, initial = args
                print(f"✗ Test {i}: influencedNodes(n={n}, k={k}, initial={initial}) = {result}, expected {expected}")
                failed += 1
        except Exception as e:
            n, edges, k, initial = args
            print(f"✗ Test {i}: influencedNodes(n={n}, k={k}, initial={initial}) raised {type(e).__name__}: {e}")
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 All tests passed!")
    else:
        print(f"❌ {failed} test(s) failed")