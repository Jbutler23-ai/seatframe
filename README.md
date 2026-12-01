# Seatframe

Seatframe is an early Python project for CPU rendering and visibility queries over large fictional venues. The main work is keeping geometry, clipping, occlusion and scene updates correct as a venue changes. Seat previews are the way to inspect that engine.

## Starting point

The starter has one fictional seating section, a perspective camera and static SVG previews for game and concert layouts. It also has a separate scalar reference that checks a sightline against one opaque triangle using rational arithmetic.

The reference counts triangle edges as hits and excludes the eye and target endpoints. It rejects coplanar segments and degenerate geometry instead of calling them clear. It is not connected to the SVG preview. The preview is still a wireframe with no hidden surface removal.

There is no full renderer, spatial index, complete venue, route planner, animation or editor yet. All scenes and fixtures use generated geometry and invented data.

## Run

Use Python 3.11 or newer from this directory. There are no runtime dependencies.

```sh
python -m seatframe examples/demo-arena.json --section 101 --row 4 --seat 8 --layout game --output game.svg
python -m seatframe examples/demo-arena.json --section 101 --row 4 --seat 8 --layout concert --output concert.svg
python -m unittest discover -s tests -v
```

Open the SVG files in a browser. Output paths must be new files in an existing directory. Coordinates use meters, with x across the section, y toward the playing area and z up. Seat and row numbers start at 1.

## Work ahead

The [plan](docs/plan.md) covers the rendering and visibility engine. The [proposed benchmarks](docs/benchmarks.md) define scene size, route updates, image timing and correctness checks. Routing is a check that geometry edits and layout revisions remain consistent, rather than the main application.

The targets include 100,000 seats and 250,000 unique triangles with bounded chair instances. None of the scale or timing targets has been measured. The project runs offline on the CPU and uses no real venue data or external assets. Code and fixtures use the [MIT license](LICENSE).
