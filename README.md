# python monorepo zed issue example

This is an example of a python monorepo with zed. It contains two packages, `bar` and `foo`. `foo` depends on `bar`. 

## Issues

1. Within zed, the `foo` package cannot find the `bar` package.

## Attempted solutions

1. `extraPaths` setting in zed settings.json
2. `pyrightconfig.json` with `extraPaths` setting
3. adding `__init__.py` files to `bar` and `foo` packages
4. adding `bar` to `pyproject.toml` of `foo` as a dependency, create venv in `foo` and install `bar` in it with `pip install -e ../bar`
