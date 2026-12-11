# Terminal Histogram Plotter

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/) [![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) [![Terminal](https://img.shields.io/badge/Terminal-CLI-black.svg)]()

See the shape of any dataset in the terminal — this tool bins your numbers and draws a vertical ASCII histogram.

## Features

- Vertical ASCII histogram with automatic binning
- Customisable number of bins
- Shows n, min, max and bin count
- Built-in `--demo` mode with sample data

## How to Run

```bash
python3 terminal_histogram_plotter.py
```

Run the built-in demo (no input needed):

```bash
python3 terminal_histogram_plotter.py --demo
```

Requires Python 3.8+ and only the standard library — no extra packages to install.

## Example Output

```
            ##
         ## ##
      ## ## ##
   ## ## ## ##
----------------
  12  19  26  33  40  47  54  61

n=18  min=12  max=70  bins=8
```

## Author

**Shabd Vyas** — Junior AI Engineer
