# import the library CSV
import csv
# search the word we want to print
word = "Aach"
counter = 0
# read the file
with open("data/sample.csv", encoding="utf-8-sig") as f:
    reader = csv.reader(f)
    # skip the header row
    next(reader)
    for row in reader:
        if row[0] == word:
            counter += 1
            # print the alsatian, german, french equivalent of the word and its source
            print(row[0], row[2], row[3], row[4])
    # print no results if we can't find any
    if counter == 0:
        print(f"No results found for the word {word}")