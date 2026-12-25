# :black_nib: This is the repository of my personal blog

[![CI](https://github.com/surt91/blog/actions/workflows/main.yml/badge.svg)](https://github.com/surt91/blog/actions/workflows/main.yml)

Visit it at [blog.schawe.me](https://blog.schawe.me).

## :hammer_and_wrench: Setup

Ensure that [`uv`](https://docs.astral.sh/uv/) is available.

1. `git clone https://github.com/surt91/blog.git`
2. `cd blog`
3. `git submodule update --init --recursive`
4. `uv run make publish`
5. upload the static files in the `output` directory to some web server, GitHub Actions does this for [GitHub pages](https://pages.github.com/)

## :writing_hand: Usage

`uv run make devserver` serves the site at [localhost:8000](http://localhost:8000)
and regenerates it after every change. `uv run make` lists the other commands.

The theme and the plugins are in the submodule
[`themes/purepelican`](https://github.com/surt91/purepelican), which is shared with my [academic website](https://github.com/surt91/portfolio).
