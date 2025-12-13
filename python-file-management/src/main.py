from file_management.FileHandler import write_to_file, read_all_files, read_files, get_files_metadata, print_files_metadata_table
def main():
    name = input("HI there! What's your name? ")
    print("Hello,", name.title())

if __name__ == "__main__":
    main()
    is_want_to_write = input("Do you want to write to a file? (yes/no): ").strip().lower()
    if is_want_to_write == 'yes':
        filename = input("What file do you want to write? ")
        write_to_file(filename)
    is_read_all = input("Do you want to read all files? (yes/no): ").strip().lower()
    if is_read_all == 'yes':
        read_all_files()
    is_read_specific = input("Do you want to read a specific file? (yes/no): ").strip().lower()
    if is_read_specific == 'yes':
        specific_name = input("Enter the name to search for: ")
        read_files(specific_name)
    requires_all_files_metadata = input("Do you want to get metadata for all files? (yes/no): ").strip().lower()
    if requires_all_files_metadata == 'yes':
        print_files_metadata_table()
        metadata = get_files_metadata()
        for record in metadata:
            print(record)