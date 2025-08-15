def anagrams(s1, s2):
    """
    Check if two strings are anagrams of each other.

    Args:
        s1 (str): First string
        s2 (str): Second string

    Returns:
        bool: True if strings are anagrams, False otherwise
    """
    pass


print("Anagram checker loaded!")
print("Testing anagram function:")
print(f"anagrams('restful', 'fluster') = {anagrams('restful', 'fluster')}")
print(f"anagrams('cats', 'tocs') = {anagrams('cats', 'tocs')}")
print(
    f"anagrams('monkeyswrite', 'newyorktimes') = {anagrams('monkeyswrite', 'newyorktimes')}"
)
print(f"anagrams('paper', 'reapa') = {anagrams('paper', 'reapa')}")
print(f"anagrams('elbow', 'below') = {anagrams('elbow', 'below')}")
print(f"anagrams('tax', 'taxi') = {anagrams('tax', 'taxi')}")
print("Use 'python runner.py submit anagram' to run full tests")
