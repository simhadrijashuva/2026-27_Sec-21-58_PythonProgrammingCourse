# Unit 4C Task 4: Copy sample.txt into copy.txt

source = "sample.txt"
destination = "copy.txt"
with open(source, "r") as src:
    content = src.read()
with open(destination, "w") as dest:
    dest.write(content)
print("Copied from", source, "to", destination)
