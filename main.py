import io

def printImage(imagename):
    with io.open(f"art/{imagename}.txt", "r") as testfile:
        print(testfile.read())

printImage("test")
print("Hello testv2 peoples")