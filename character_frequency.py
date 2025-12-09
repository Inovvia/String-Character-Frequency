def count_characters(input_string):
    """
    Count character occurrences in a string in order of first appearance.
    
    Args:
        input_string (str): The string to analyze
        
    Returns:
        dict: Dictionary with characters as keys and counts as values,
              ordered by first appearance
    """
    char_count = {}
    order_seen = []
    
    for char in input_string:
        if char not in char_count:
            char_count[char] = 1
            order_seen.append(char)
        else:
            char_count[char] += 1
    
    # Create ordered dictionary preserving first appearance order
    ordered_count = {char: char_count[char] for char in order_seen}
    return ordered_count


def format_output(char_count):
    """
    Format character count dictionary into the required output string.
    
    Args:
        char_count (dict): Dictionary with character counts
        
    Returns:
        str: Formatted string like "h:1, e:1, l:3, o:2, w:1, r:1, d:1"
    """
    return ", ".join(f"{char}:{count}" for char, count in char_count.items())


def main():
    """
    Main function to demonstrate character frequency counting.
    """
    # Ask user for input string
    input_string = input("Enter a string to count characters: ")
    
    print(f"Input: \"{input_string}\"")
    
    # Count characters
    char_count = count_characters(input_string)
    
    # Format and display output
    output = format_output(char_count)
    print(f"Output: {output}")


if __name__ == "__main__":
    main()