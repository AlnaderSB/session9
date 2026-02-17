try:
    open("text.txt")
    print("File opened successfully")
except FileNotFoundError:
    print("File not found")