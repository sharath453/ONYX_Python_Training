def group_by_length(words):
    result = {}
    for word in words:
        length = len(word)
        if length not in result:
            result[length] = []
        result[length].append(word)
        return result
    
    words = input("Enter words separated by spaces: ").split()
    grouped = group_by_length(words)
    print("Grouped words by length:", grouped)