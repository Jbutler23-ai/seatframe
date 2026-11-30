# Seatframe

Seatframe is the beginning of an offline 3D venue-design and seat-preview system in Python. The goal is to build fictional stadiums and arenas, select a section, row, and seat, compare game and concert views, and find modeled concessions along walking routes.

The project uses synthetic geometry and invented venue data throughout. It does not need real seating charts, venue measurements, ticket feeds, photographs, or third-party datasets.

## Starting point

The code currently has a small fictional seating section, a perspective camera, and static SVG previews for game and concert layouts. The game fixture contains a court; the concert fixture adds a stage. Both use the same seat coordinates. Simple stand outlines provide context.

These are schematic views of 3D geometry. There is no animation, surface occlusion, full seating bowl, realistic lighting, concession routing, or interactive editor yet. The outlines can show through one another. This is not an actual view from a real ticketed seat.

## Run

Use Python 3.11 or newer from this directory. The starter uses only the standard library.

```sh
python -m seatframe examples/demo-arena.json --section 101 --row 4 --seat 8 --layout game --output game.svg
python -m seatframe examples/demo-arena.json --section 101 --row 4 --seat 8 --layout concert --output concert.svg
python -m unittest discover -s tests -v
```

Open the generated SVG files in a browser. Output paths must be new files in an existing directory. Change the row or seat to produce another perspective.

The fixture uses meters: x runs across the section, y runs toward the playing area, and z is up. Seat and row numbers start at 1. Later rows are farther from the playing area and higher. Eye height and vertical field of view are explicit camera settings, not measurements of a particular spectator.

## Work ahead

The [system plan](docs/plan.md) starts with versioned parametric venue packs, then covers curved seating, stable seat identities, event configurations, visibility, software rendering, animation, routing, editing, and validation. Those features are planned; the current starter only draws the small fixture described above.

The starter runs without internet access, a GPU, Docker, sound, accounts, or external services. Code and synthetic fixtures are under the [MIT license](LICENSE).
