# import the library CSV
import csv
import argparse
# search the word we want to print


def search(word, source, path):
    results = []
    #read the file
    with open(path, encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        #skip the header row
        next(reader)
        for row in reader:
            #keep the same word only
            if row[0].lower() == word.lower():
                #keep the valid source only
                if source == "all" or row[4].lower() == source:
                    #remember this row
                    results.append(row) 
    #give the rows back
    return results

def count_by_source(path):
    names =[]
    counts = []
    with open(path, encoding="utf-8") as f:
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
    parser.add_argument("word", help="the Alsatian word to search for")
    #the source is optional
    parser.add_argument("--source", default="all", choices=["copadial", "restaure", "divital", "babelnet", "all"], help="which source to search in (default: all)")
    #read what the user typed
    args = parser.parse_args()

#search the word
    results = search(args.word, args.source, "data/sample.csv")
    #no results if empty
    if len(results) == 0:
        print(f"No results found for the word {args.word}")
    #print every row found
    for row in results:
        #print the alsatian, german, french of the word and its source
        print(f"The word {row[0]} means {row[2]} in german, {row[3]} in french in the source named {row[4]}") 
    