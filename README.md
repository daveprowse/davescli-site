# Prowse.Tech Zensical Setup    

Hi there, this repository contains my prowse.tech website content. I'm sharing it publicly for anyone who might want to utilize any of the tools and functionality I embedded in the site. 

The website is developed with [Zensical](https://zensical.org/docs/get-started/). While Zensical is normally used purely for product/software documentation, I liked the look and feel of it compared to other static site generators like Hugo and Astra. Plus, I've used Material for Mkdocs (also by Squidfunk and team) for a long time and it was an easy crossover. I've added a good amount of javascript functionality. In a bit of a breach of edicate I moved the `javascripts` directory into `assets`. 

Currently. I build the site locally and host it with gh-pages on GitHub. If you would like to emulate what I do, follow the steps below!

> Note: I gitignore the following: site, .cache, .venv, and .vscode directories and my `.git-push.sh` script which automatically adds, commits, and pushes the repo as well as builds the Zensical site and pushes it to gh-pages. You'll need to create your own environment to make it all work!

---

## Installation

These steps set up the site on a fresh Linux machine (tested on Python 3.13).

### 1. System packages

You need Git and Python 3.11 or newer with venv support.

```
sudo apt install git python3 python3-venv     # Debian / Ubuntu
sudo dnf install git python3                  # Fedora
```

### 2. Clone this repo and the labs repo side by side

```
git clone https://github.com/daveprowse/prowse-tech-zensical.git
cd prowse-tech-zensical
```

> Note: The lab pages pull content from a separate local repo: `daves-linux-labs` through snippet includes, and the config looks for it at `../daves-linux-labs`. Remove the snippet includes on your system!

### 3. Create a virtual environment and install the Python packages

```
python3 -m venv .venv
source .venv/bin/activate
pip install zensical ghp-import
```

### 4. Preview the site locally

```
zensical serve
```

Then open http://localhost:8000.

> Note: The link card extension I use lives in `extensions/`, so Python has to be told where to find it. Without `PYTHONPATH=extensions` the build fails with a `ModuleNotFoundError`. 
> 
> ```
> PYTHONPATH=extensions zensical serve
> ```
> 
> Then open http://localhost:8000. To skip typing it each time, run `export PYTHONPATH=extensions` once per terminal session.

### 5. Build and publish to GitHub Pages

Build the site how you wish with `zensical build`. The following shows how I do it for my site:

```
zensical build --clean
ghp-import -n -p -f site
```

> Note: If using PYTHONPATH:
>```
>PYTHONPATH=extensions zensical build --clean
>ghp-import -n -p -f site
>```

The build goes to `site/`, and `ghp-import` pushes it to the `gh-pages` branch. Use `git push` as usual to save the source.

### Notes

- `link-cards.json` is the cache of link preview card data. Keep it in the repo. New course cards are added to it by hand.
- After changing anything in `extensions/`, delete the `.cache/` folder before the next build.
- `site/`, `.cache/` and `.venv/` are not tracked by Git.
- Optional, migration only: the scripts in `tools/` (Ghost conversion) also need `pip install beautifulsoup4 markdownify`. The site itself does not.
- `tools/move_post.py`: move or rename a post or category folder and fix all links and SUMMARY.md (`python tools/move_post.py SRC DEST --dry-run` first).

