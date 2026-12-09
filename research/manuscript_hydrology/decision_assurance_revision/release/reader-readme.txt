The self-contained reading-copy.html opens directly offline. Its optional
external evidence links may need connectivity. Decision Assurance uses the
same figures and equations as the previous manuscript edition.

From the extracted folder, build both readers without modifying Source:
  bash decision-assurance/clean-reader.sh "$PWD" "$(mktemp -d)"
Use Python with lxml, Pandoc 3.1.11.1, Node and Playwright Core. Set
CHROMIUM_PATH to an installed Chromium. The script checks reader identity,
all inherited figures and tables, linked evidence, and focused interactions.
It does not test production service or claim accessibility certification.
