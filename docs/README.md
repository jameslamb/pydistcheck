# docs

This page describes how to test and develop changes to ``pydistcheck``'s documentation.

## Build Locally

To build the documentation locally, create a virtual environment.

```shell
python -m venv .docs-venv
source .docs-venv/bin/activate
pip install -r ./requirements.txt
pip install -e ../
```

Generate the documentation.

```shell
make clean html
```

Open `_build/html/index.html` in a web browser to view the local copy of the documentation.
