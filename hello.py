file= open("hello.py", "r")
try:
    file= open("assignment.py", "r")
    content=file.read()
    print(content)
except FileNotFoundError:
    print("Hey, the file is not found")
