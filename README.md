# Character Frequency Counter

A fast, lightweight Python utility that counts character occurrences in strings while preserving the order of first appearance.

## Approach
This program counts character occurrences in a string while preserving the order of first appearance.

## Algorithm
1. Iterate through each character in the input string
2. Track characters seen and their counts using a dictionary
3. Maintain a separate list to record the order of first appearance
4. Create an ordered dictionary based on the first appearance order
5. Format the output as "char:count" pairs separated by commas

## Assumptions
- **Case sensitivity**: The program treats uppercase and lowercase as distinct characters
- **Whitespace**: Spaces and other whitespace characters are included in the count
- **Special characters**: All characters including punctuation and symbols are counted
- **Empty string**: Returns empty output
- **Unicode**: Supports all Unicode characters

## Complexity
- **Time Complexity**: O(n) where n is the string length
	- Single pass through the string
	- Dictionary operations are O(1) average case
- **Space Complexity**: O(k) where k is the number of unique characters
	- Stores each unique character once
	- Minimal overhead for ordering

## Usage
```python
python character_frequency.py
```

The program will prompt you to enter a string:
```
Enter a string to count characters: hello world
Input: "hello world"
Output: h:1, e:1, l:3, o:2, w:1, r:1, d:1
```

## Example
Input: "hello world"
Output: h:1, e:1, l:3, o:2, w:1, r:1, d:1
