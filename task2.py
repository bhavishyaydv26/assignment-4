text=input("Enter text to write to the file: ")
with open("output.txt", "w") as f:
    f.write(text + "\n")
print("Text has been written to 'output.txt'.")
additional_text=input("Enter additional text to append to the file: ")
with open("output.txt", "a") as f:
    f.write(additional_text + "\n")
print("Additional text has been appended to 'output.txt'.")
print("Final content of 'output.txt':")
try:
    with open("output.txt", "r") as f:
        content=f.read()
        print(content)
except FileNotFoundError:
    print("Error: The file 'output.txt' was not found.")