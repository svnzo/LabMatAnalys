# Learn

## Prerequisite

* Install uv, juv

## Required dep (ipykernel)

juv add 001.ipynb ipykernel

## Add dependencies

juv add 001.ipynb pandas numpy

## Before

1. Create virtual environment (venv), for example from 001-python-numpy-tutorial.ipynb

juv venv --no-kernel --from 001.ipynb

2. Select python from venv

CMD + SHIFT + P

> Python: Select Interpreter

Choose ./.venv/bin/python

3. Select jupyter kernel (!!!Be in notebook tab!!!)

CMD + SHIFT + P

> Notebook: Select Notebook Kernel

Choose ./.venv/bin/python