from functions.get_files_info import get_files_info
import os

def main():
    # print(get_files_info("calculator", "."))
    # print(get_files_info("calculator", "/bin"))
    # print(get_files_info("calculator", "../"))
    # print(get_files_info("calculator", "main.py"))

    result = get_files_info("calculator", "lorem.txt")

    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")

if __name__ == "__main__":
    main()