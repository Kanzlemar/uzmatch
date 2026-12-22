# Contributing to UzMatch

You can write issues in English or Uzbek. O‘zbekcha qo‘llanma uchun [CONTRIBUTING.uz.md](CONTRIBUTING.uz.md) sahifasiga qarang. A short example of a missed match or a false match is useful even without a patch.

## Pick a first contribution

[Start with issues that have no assignee or comments](https://github.com/ravshanbek-ds/uzmatch/issues?q=is%3Aopen%20is%3Aissue%20label%3A%22good%20first%20issue%22%20no%3Aassignee%20comments%3A0). If you already have a use case, try [HTML highlighting](https://github.com/ravshanbek-ds/uzmatch/issues/35) or [handling CLI exit codes](https://github.com/ravshanbek-ds/uzmatch/issues/37).

| If you like | Try | Target branch |
| --- | --- | --- |
| Python and data | [Rebuild saved search keys after an upgrade](https://github.com/ravshanbek-ds/uzmatch/issues/36) | `main` |
| Python tests | [Check match positions around repeated apostrophes](https://github.com/ravshanbek-ds/uzmatch/issues/19) | `main` |
| Browser accessibility | [Improve the copy button on phones](https://github.com/ravshanbek-ds/uzmatch/issues/12) | `gh-pages` |
| Writing in Uzbek | [Guide a new contributor through their first PR](https://github.com/ravshanbek-ds/uzmatch/issues/16) | `main` |

[Browse open tasks](https://github.com/ravshanbek-ds/uzmatch/issues?q=is%3Aopen%20is%3Aissue%20label%3A%22good%20first%20issue%22). Check the comments for work in progress. If the issue is free, leave a short note about what you plan to try. Work from the target branch listed above and open your pull request against that same branch. Include the issue number and what you tested. For demo tasks, use the issue's browser checks instead of the Python commands below.

**Oʻzbekcha** · Ochiq vazifani tanlang va avval izohlarni oʻqing. Hali hech kim boshlamagan boʻlsa, qanday yechimni sinab koʻrmoqchi ekaningizni yozing. Savolingizni oʻzbekcha berishingiz mumkin.

## Show the problem

1. Use invented text. Include both the source and the exact query, preserving apostrophes.
2. Include your Python and UzMatch versions and the options you used.
3. Give the expected substring, its offsets and the actual result. For an ambiguous rule, include a nearby word that should stay distinct.

## Run the tests

With Python 3.10 or newer, run these commands at the repository root.

```sh
python -m unittest discover -s tests -v
python -m examples.catalog
```

For development checks, install Ruff and mypy in a virtual environment.

```sh
python -m pip install ruff mypy
ruff check .
ruff format --check .
mypy --strict uzmatch
```

Please keep each pull request focused. Add a failing example before changing matching behavior. Check that `text[hit.start:hit.end] == hit.text` and document any new option in both guides. Discuss changes to the default search key first, since people may have stored it in a database.
