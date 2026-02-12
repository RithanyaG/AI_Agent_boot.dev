from functions.write_file import write_file

def main():
    print("Test: overwrite existing file")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

    print("\nTest: write new file in subdirectory")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

    print("\nTest: forbidden write")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

if __name__ == "__main__":
    main()
