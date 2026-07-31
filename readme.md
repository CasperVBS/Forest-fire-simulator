
# Forest Fire Simulator

A simple forest fire simulation using Python and `tkinter`.

## Description

This project creates a window with randomly placed trees. Trees can catch fire and the fire spreads to nearby trees based on a distance threshold.

## Requirements

- Python 3
- `tkinter` (usually included with Python)

Install dependencies with:

```bash
pip install psutil
```

## Usage

Run the main script:

```bash
python main.py
```

## Controls

- `Fire chance`: initial chance for a tree to start burning
- `Delay (sec)`: pause between simulation updates
- `Fire spread`: distance threshold for fire spread

## Notes

- The simulation draws each tree as a green circle.
- Burning trees are shown in red.
- The fire spreads to trees within the configured distance.
- Performance may decrease with a large number of trees.

## Files

- `main.py` — main simulation script

## Acknowledgements

- This README was created with the assistance of AI.