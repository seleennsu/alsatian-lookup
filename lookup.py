# import the library CSV
import csv
import argparse
# search the word we want to print

#describe the command
parser = argparse.ArgumentParser(description="Search a word in Alsatian dictionary...")
#the word is required
parser.add_argument("word", help="the Alsatian word to search for")
#the source is optional
parser.add_argument("--source", default="all", choices=["copadial", "restaure", "divital", "babelnet", "all"], help="which source to search in (default: all)")
#read what the user typed
args = parser.parse_args()

#search the word we want to print
word = args.word
source = args.source

counter = 0
# read the file
with open("data/sample.csv", encoding="utf-8-sig") as f:
    reader = csv.reader(f)
    # skip the header row
    next(reader)
    for row in reader:
        if row[0] == word:
            if source == "all" or row[4].lower() == source:
                counter += 1
                # print the alsatian, german, french equivalent of the word and its source
                print(f"The word {row[0]} means {row[2]} in german, {row[3]} in french in the source named {row[4]}")
    # print no results if we can't find any
    if counter == 0:
        print(f"No results found for the word {word}")
    