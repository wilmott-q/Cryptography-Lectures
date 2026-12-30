# Cryptography (MATH20512)

Lecture notes, slides and seminars by Dr Colin Wilmott, Nottingham Trent University.

## Just want to read them?

Open `docs/index.html` in a web browser. It links to every topic and works without the internet.

In the slides, use the arrow keys or the space bar. `F` is full screen and `Esc` is an overview. Each slide deck in `docs/slides/` is a single file that can be copied or emailed by itself.

## What is here

| Folder or file | Contents |
|:---|:---|
| `topics/` | One Jupyter notebook for each topic: the lecture notes, then the seminar questions with hidden solutions |
| `slides/` | One Jupyter notebook of slides for each topic |
| `docs/` | The finished website, made from those notebooks |
| `figures/` | Pictures used in both |
| `build.py` | Makes the website again after an edit |

## Changing something

You need Python 3.10 or later. The first time only, open a terminal in this folder and type:

    pip install -r requirements.txt

Then:

1. Type `jupyter lab` and open a notebook from `topics/` or `slides/`.
2. Double-click some text to edit it. Press Shift and Enter to finish, or to run a code cell.
3. Save the notebook.
4. Type `python build.py`. This updates `docs/`.

The notes and the slides are separate, so make a change in both if it affects both.

## Putting it online

GitHub can show the `docs/` folder as a website. In the repository, choose Settings, then Pages, then "Deploy from a branch", then `main` and `/docs`.

## Software included

The slides use [reveal.js](https://revealjs.com) (MIT licence), and both use [MathJax](https://www.mathjax.org) (Apache 2.0 licence).
