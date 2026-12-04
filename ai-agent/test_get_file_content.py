from functions.get_file_content import get_file_content
import os


def main():
    print(get_file_content("calculator", "lorem.txt"))
    print(get_file_content("calculator", "nonexistent.txt"))
    print(get_file_content("calculator", "../outside.txt"))
    print(get_file_content("calculator", "/etc/passwd"))
    print(get_file_content("calculator", "lorem.txt"))

if __name__ == "__main__":
    main()