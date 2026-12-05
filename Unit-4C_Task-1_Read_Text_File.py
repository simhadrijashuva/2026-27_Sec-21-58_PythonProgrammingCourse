# Unit 4C Task 1: Read and display sample.txt

filename = "sample.txt"
with open(filename, "r") as file:
    content = file.read()
print(content)
