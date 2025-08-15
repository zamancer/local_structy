# Anagrams

Write a function `anagrams` that takes in two strings as arguments. The function should return a boolean indicating whether or not the strings are anagrams. Anagrams are strings that contain the same characters, but in any order.

## Examples

```python
anagrams('restful', 'fluster')  # -> True
anagrams('cats', 'tocs')        # -> False
anagrams('monkeyswrite', 'newyorktimes')  # -> True
anagrams('paper', 'reapa')      # -> False
anagrams('elbow', 'below')      # -> True
anagrams('tax', 'taxi')         # -> False
```

## Constraints

- Both strings will contain only lowercase letters
- Consider efficiency for longer strings

## Approach

Think about different ways to solve this:

1. Sort both strings and compare
2. Count character frequencies
3. Use character removal technique
