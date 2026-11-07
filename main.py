import io

with io.open("art/test.txt", "r") as testfile:
    print(testfile.read())