# import the library CSV
import csv
import argparse

def search(word, source, path, language="alsatian"):
    """ Look for a word in the file and return the rows where it appears.

    We can choose the source and the language."""
    results = []
    #read the file
    with open(path, encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        #skip the header row
        next(reader)
        for row in reader:
            if language == "german":
                cell = row[2]
            elif language == "french":
                cell = row[3]
            else:
                cell = row[0]
            
            if word.lower() in cell.lower():
                if source == "all" or row[4].lower() == source:
                    results.append(row)



    return results



def count_by_source(path):
    """Count how many words there are in the source.

    Returns the source names and their counts in two lists."""

    names =[]
    counts = []
    with open(path, encoding="utf-8-sig") as f:
        reader = csv.reader(f)

        next(reader)
        for row in reader:
            source = row[4]
            found = False

            for i in range(len(names)):
                if names[i] == source:
                    counts[i] = counts[i] + 1
                    found = True 
            if found == False:
                names.append(source)
                counts.append(1)
    return names, counts



if __name__ == "__main__":
    #describe the command
    parser = argparse.ArgumentParser(description="Search a word in Alsatian dictionary...")
    #the word is required
    parser.add_argument("word", help="the word to search for")
    #the source is optional
    parser.add_argument("--source", default="all", choices=["copadial", "restaure", "divital", "babelnet", "all"], help="which source to search in (default: all)")
    #read what the user typed
    parser.add_argument("--language", default="alsatian", choices=["alsatian", "german", "french"])
    args = parser.parse_args()

    #search the word
    results = search(args.word, args.source, "data/sample.csv", args.language)
    #no results if empty
    if len(results) == 0:
        print(f"No results found for the word {args.word}")
    #print every row found
    for row in results:
        #print the alsatian, german, french of the word and its source
        print(f"The word {row[0]} means {row[2]} in german, {row[3]} in french in the source named {row[4]}") 
    