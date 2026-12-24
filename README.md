# alsatian-lookup

I wrote this program to help with my master's thesis, "Can LLMs translate
words from Alsatian to French and German?". I have a large data file, and
this tool makes it easier to check it by hand. You type the word you are
looking for, choose the source you want to search in (or all of them), and
the program lists the results with their French and German equivalents and
their source.

## Install

You need [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/seleennsu/alsatian-lookup.git
cd alsatian-lookup
uv sync
```

## Use it in the terminal

```bash
uv run lookup.py Aach
uv run lookup.py Aach --source restaure
uv run lookup.py fourmi --language french
```

`--source` chooses the source and `--language` chooses the language to
search in. The search is not case-sensitive, so you don't have to start
the word with a capital letter. You can also type only part of a word and
still see the results.

## Use it in the browser

```bash
uv run streamlit run app.py
```

Then open the address shown in the terminal (usually http://localhost:8501).

## Run the tests

```bash
uv run pytest
```

## Generate the documentation

```bash
uv run pdoc -d google lookup.py -o site
```

Then open site/lookup.html.

## Data

data/sample.csv is a sample I made from my four sources (COPADIAL,
RESTAURE, DIVITAL and BabelNet), with 5 rows from each. I did not use the
original files because I think it could cause licensing problems. I
contacted COPADIAL to ask for permission, and I am still waiting for an
answer.

The words in data/sample.csv belong to their sources. They are not covered
by the license of the code.

## License

The code is under the MIT license (see [LICENSE](LICENSE)).
