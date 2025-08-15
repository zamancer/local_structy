def anagrams(s1, s2):
    """
    Check if two strings are anagrams of each other.

    Args:
        s1 (str): First string
        s2 (str): Second string

    Returns:
        bool: True if strings are anagrams, False otherwise
    """
    if len(s1) != len(s2):
        return False

    count = {}

    for char in s1:
        count[char] = count.get(char, 0) + 1

    for char in s2:
        if char not in count:
            return False
        count[char] -= 1
        if count[char] == 0:
            del count[char]

    return len(count) == 0
