# Spot-check rubric

A spot check is done by reviewer agents (a stronger model with web access), not by a person. They get a random sample, what the writer saw, and what the writer produced. They do not see the judge's scores. They may only read.

## Written guides

Brief: check each entry against the project's README or model card and the comments the writer saw; fetch project pages to verify doubtful general-knowledge claims. General knowledge is allowed in the explanation fields if it is correct for that project. Install commands and examples must be real ones for this project. The community view and sentiment must reflect only the comments, about this project, without merging people, overstating or reversing views. Judge strictly.

| Grade | Meaning |
|---|---|
| Fine | Nothing wrong found |
| Minor | A small imprecision a reader would not be misled by |
| Seriously wrong | False or invented, guessed from the name, a distorted community view, comments about something else, or a wrong or misleading command |

Every minor or serious grade must quote the sentence and give the evidence.

## Copied commands, examples and links

Brief: verify each against the project page and the package registry. Run nothing.

| Grade | Meaning |
|---|---|
| Fine | Works as far as can be told by reading |
| Minor | A small gap, such as an extra dependency or download |
| Seriously wrong | Cannot work as written, installs something else, needs a missing step such as a clone, fails against the current release, is harmful, or the links are mostly about something else |

## The bar

At most 1 seriously wrong entry in 20. Samples this small only separate "clearly fine" from "clearly not".
