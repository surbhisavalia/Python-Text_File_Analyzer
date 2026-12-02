
import shutil
import os
from datetime import datetime

import text_analysis as analysis


class TextFileAnalyzer:

    def __init__(self, filename):

        self.filename = filename
        self.text = ""

    # Function to read file
    def read_file(self):

        try:

            with open(self.filename, 'r', encoding='utf-8') as file:
                self.text = file.read()

            print("\nFile loaded successfully!")

            if self.text == "":
                print("Warning: The file is empty.")

            return True

        except FileNotFoundError:

            print("Error: File not found!")
            return False

        except UnicodeDecodeError:

            print("Error: Please provide a valid text file.")
            return False

        except OSError as e:

            print("File error:", e)
            return False

    # Option 1: Display file
    def display_file(self):

        print("\n----- FILE CONTENTS -----")

        if self.text == "":
            print("File is empty.")
        else:
            print(self.text)

    # Option 2: Backup file
    def backup_file(self):

        backup_name = input("\nEnter backup file name: ").strip()

        if not backup_name:
            print("Invalid file name!")
            return

        try:

            # Do not overwrite original file
            if os.path.abspath(backup_name) == os.path.abspath(self.filename):
                print("Backup name cannot be the original file name!")
                return

            # Do not overwrite an existing backup
            if os.path.exists(backup_name):
                print("Backup file already exists!")
                return

            shutil.copy2(self.filename, backup_name)

            print("Backup created successfully:", backup_name)

        except OSError as e:

            print("Backup error:", e)

    # Option 3: File statistics
    def statistics(self):

        lines, words, characters = analysis.file_statistics(
            self.text
        )

        print("\n----- FILE STATISTICS -----")
        print("Lines:", lines)
        print("Words:", words)
        print("Characters:", characters)

    # Option 4: Unique words
    def show_unique_words(self):

        words = analysis.unique_words(self.text)

        print("\n----- UNIQUE WORDS -----")

        if len(words) == 0:
            print("No words found.")
        else:
            print(", ".join(words))

    # Option 5: Word frequency
    def show_frequency(self):

        frequency = analysis.word_frequency(self.text)

        print("\n----- WORD FREQUENCY -----")

        if len(frequency) == 0:
            print("No words found.")
            return

        for word, count in sorted(frequency.items()):
            print(word, ":", count)

        print("\n----- TOP 5 FREQUENT WORDS -----")

        top_words = analysis.top_five_words(self.text)

        for word, count in top_words:
            print(word, ":", count)

    # Option 6: Search a word
    def search_word(self):

        word = input("\nEnter word to search: ").strip()

        if not word or not word.isalpha():
            print("Please enter a valid word!")
            return

        count = analysis.search_word(self.text, word)

        print("\n'{}' occurs {} times.".format(
            word.lower(), count
        ))

    # Option 7: Extract email IDs
    def show_emails(self):

        emails = analysis.extract_emails(self.text)

        print("\n----- EMAIL IDs -----")

        if len(emails) == 0:
            print("No email IDs found.")
        else:
            for email in emails:
                print(email)

    # Option 8: Save report
    def save_report(self):

        report_name = input(
            "\nEnter report file name: "
        ).strip()

        if not report_name:
            print("Invalid file name!")
            return

        try:

            # Protect the original input file
            if os.path.abspath(report_name) == os.path.abspath(self.filename):
                print("Report cannot overwrite the original file!")
                return

            lines, words, characters = analysis.file_statistics(
                self.text
            )

            frequency = analysis.word_frequency(self.text)

            unique = analysis.unique_words(self.text)

            emails = analysis.extract_emails(self.text)

            top_words = analysis.top_five_words(self.text)

            current_time = datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )

            with open(report_name, 'w', encoding='utf-8') as file:

                file.write("===== TEXT FILE ANALYZER REPORT =====\n\n")

                file.write("Date and Time: " + current_time + "\n")
                file.write("Input File: " + self.filename + "\n\n")

                file.write("FILE STATISTICS\n")
                file.write("Lines: {}\n".format(lines))
                file.write("Words: {}\n".format(words))
                file.write("Characters: {}\n\n".format(characters))

                file.write("UNIQUE WORDS\n")
                file.write(", ".join(unique) + "\n\n")

                file.write("WORD FREQUENCY\n")

                for word, count in sorted(frequency.items()):
                    file.write("{} : {}\n".format(word, count))

                file.write("\nTOP 5 FREQUENT WORDS\n")

                for word, count in top_words:
                    file.write("{} : {}\n".format(word, count))

                file.write("\nEMAIL IDs\n")

                if emails:
                    for email in emails:
                        file.write(email + "\n")
                else:
                    file.write("No email IDs found.\n")

            print("\nReport saved successfully:", report_name)

        except OSError as e:

            print("Unable to save report:", e)


# Main function
def main():

    print("===== TEXT FILE ANALYZER =====")

    filename = input("\nEnter file name: ").strip()

    if not filename:
        print("Please enter a file name.")
        return

    analyzer = TextFileAnalyzer(filename)

    # Load the file
    if not analyzer.read_file():
        return

    # Menu-driven program
    while True:

        print("\n===== TEXT FILE ANALYZER =====")
        print("1. Display file")
        print("2. Backup file")
        print("3. File statistics")
        print("4. Unique words")
        print("5. Word frequency")
        print("6. Search a word")
        print("7. Extract email IDs")
        print("8. Save report")
        print("0. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                analyzer.display_file()

            elif choice == 2:
                analyzer.backup_file()

            elif choice == 3:
                analyzer.statistics()

            elif choice == 4:
                analyzer.show_unique_words()

            elif choice == 5:
                analyzer.show_frequency()

            elif choice == 6:
                analyzer.search_word()

            elif choice == 7:
                analyzer.show_emails()

            elif choice == 8:
                analyzer.save_report()

            elif choice == 0:
                print("\nThank you for using Text File Analyzer!")
                break

            else:
                print(
                    "Invalid choice. Please enter a number from 0 to 8."
                )

        except ValueError:
            print("Invalid input! Please enter a number.")


if __name__ == "__main__":
    main()
