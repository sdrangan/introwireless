# Demos

One folder per demo. Its page is `docs/demos/<name>/`. Give its unit in `materials.xml`, or the next
release to the portal stops.

Each demo page also links to a copy of the notebook that can be read on the site. After running and
saving a notebook, make the copy again:

```bash
jupyter nbconvert --to html demos/<name>/<notebook>.ipynb --output-dir docs/demos/<name> --output notebook
```
