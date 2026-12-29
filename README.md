# Contact Sheet Grid Planner

Plan the positions of filenames on a contact sheet. It prints CSV only; no photos are read, changed, or generated. Supply 1–100 columns, then filenames as arguments.

**How it works:** `divmod(index, columns)` gives the zero-based row and column; add one for readable coordinates. Python's CSV writer escapes filenames when needed.

```sh
python grid_plan.py 2 a.jpg b.jpg c.jpg
```
Output:
```csv
filename,row,column
a.jpg,1,1
b.jpg,1,2
c.jpg,2,1
```
No third-party packages needed. On Windows, `py grid_plan.py 2 a.jpg b.jpg c.jpg` works if the launcher is installed.
