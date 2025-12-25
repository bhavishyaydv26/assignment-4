try:
    # 1. Opens the text file for reading
    with open("sample.txt", "r") as file:
        print("Reading file content:")
        
        # 2. Prints its content line by line with formatting
        for index, line in enumerate(file, start=1):
            # .strip() removes trailing newlines for cleaner output
            print(f"Line {index}: {line.strip()}")

# 3. Handles errors gracefully if the file does not exist
except FileNotFoundError:
    print(f"Error: The file 'sample.txt' was not found.")