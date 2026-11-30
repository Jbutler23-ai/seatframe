# Seatframe system plan

Build an offline system for designing fictional stadiums and arenas and inspecting their seat views. A user will create seating tiers, select a section, row, and seat, move from an overview into that view, compare event layouts, inspect modeled obstructions, and locate invented concessions along permitted walking routes.

The repository currently contains one fictional seating-bank fixture, a perspective camera, and static game/concert SVG previews. It does not yet have a complete bowl, occlusion, animation, routing, or an editor. Everything below is planned. Each area may need several implementation and validation sessions.

## Synthetic inputs and coverage

Generate venue geometry from explicit dimensions and editable parameters. Use invented section identifiers, seat numbering, concessions, access rules, and event layouts. All examples, regression fixtures, and scale corpora remain synthetic. No real venue reconstruction, third-party dataset, downloaded asset, or ticket inventory is required.

Start with straight banks and curved tiers, then build contrasting fictional football bowls, asymmetric baseball parks, and basketball/hockey conversions. Include narrow aisles, overhangs, discontinuous numbering, obstructed seats, and disconnected routes. These variations should exercise different geometry and constraints rather than rename copies of one bowl.

Keep small hand-calculated fixtures separate from larger seeded generated scenes. Save generator parameters and seeds so failures can be reproduced. Reference coordinates, ray intersections, and route results must come from independent calculations or simple reference implementations, not the optimized path under test.

Record each pack's synthetic origin, units, parameters, revision, supported configurations, and validation evidence. One fictional building retains a stable identity across its event configurations. Unsupported seats or layouts must remain unavailable rather than pointing to a nearby substitute. A successful check establishes consistency with the synthetic model, not accuracy at an actual venue.

## Geometry and seat identity

Develop a versioned format for parametric seating tiers, curved rows, aisles, portals, floors, overhangs, rails, columns, screens, and generated meshes. Compile editable parameters into a scene graph and collision geometry. Preserve stable section/row/seat identifiers through compilation and edits; do not assume numbering is continuous or that adjacent numbers are physically adjacent.

Map seats to floor coordinates, orientation, and a configurable eye offset. Check units, axes, transforms, bounds, duplicate identifiers, impossible row spacing, and intersections. Import/export must preserve the same seat positions and route connections. Define migrations and reject unsupported versions before replacing a usable pack.

First milestone: define a versioned venue pack and compile straight and curved synthetic tiers with explicit seat identities. Compare their positions with hand-calculated fixtures. An independent reader should recover the same seat positions from an exported pack, while the existing demonstration input remains usable. This milestone is not implemented yet.

## Event layouts

Represent sports surfaces, stages, floor seats, standing areas, production towers, suspended equipment, closed sections, and route restrictions as explicit configurations over the building. Baseball geometry and temporary concert seating cannot be approximated by renaming the basketball court.

Layout edits must update visibility, seat availability in the model, routing, and cached views together. A modeled seat being selectable is not a claim that a ticket is available for sale. Check edits that remove a selected seat, change its view, or disconnect its access route. Keep the last valid revision when an update fails.

## Cameras, sightlines, and animation

Implement seat-oriented cameras, adjustable eye height and field of view, near-plane clipping, picking, and overview-to-seat transitions. Use explicit assumptions for seated or standing spectators. Projecting from the middle of a section is not a substitute for resolving a selected seat.

Build a spatial index for ray/triangle intersections and obstruction queries. Compare the accelerated path against an independent brute-force reference. Distinguish opaque obstructions from glass and netting; define what the visualization does with each material. Measure visibility toward specified regions of the field or stage rather than issuing one unexplained seat-quality score.

Camera paths should avoid solid geometry, end at the selected eye point, and remain tied to the same layout revision. Any crowd posture or equipment variants must be explicit synthetic inputs. A modeled sightline is not a prediction of what a spectator will experience at a real event.

## Offline rendering and interaction

Keep geometry processing, visibility, and a software renderer in Python. Add clipping, a depth buffer, materials, shading, spatial culling, and levels of detail. Use instanced seating geometry instead of a complete unique mesh for every chair. Separate the cheaper interactive preview from slower cached stills.

The local interface will use bundled HTML, CSS, and JavaScript with a 2D canvas and a Python loopback service. It must run without a GPU, WebGL, downloaded assets, or a cloud renderer. Render time and image quality need measurement before promising photorealism or a frame rate.

Move compilation and rendering into cancellable workers. Bound queues and caches, discard stale results, and include venue revision, layout, seat, eye settings, and rendering settings in cache keys. Changing layouts rapidly must not show an old stage view under a new seat label.

## Concessions and walking routes

Represent concourses, portals, stairs, ramps, elevators, doors, and concessions as a graph connected to seats. Route by allowed paths and levels, not straight-line distance. Support step-free route preferences, closed links, and restricted ticket areas. A step-free route is a modeled option, not a certification of accessibility.

Return an explicit unreachable result when no permitted path exists. Keep route distance separate from any walking-time estimate. Invent concession names and opening/closure conditions, store them with the same layout revision, and include closures in route fixtures. These are simulated conditions, not live opening-status claims.

## Checks and scale

- Seat-coordinate fixtures must agree with independently calculated positions within 1e-6 meters. Export/import must preserve identifiers and supported-layout membership.
- Known camera fixtures must place reference points within one pixel of independently calculated projections at a fixed viewport. Near-plane and degenerate-camera cases must fail or clip deliberately.
- At least 10,000 seeded rays across the synthetic corpus must agree with brute-force obstruction checks, using declared distance tolerances and rules for edge contacts. Thin rails and nearly grazing rays belong in the corpus.
- Route fixtures must return the expected path or unreachable result after closures and access changes. Compare accelerated routing with a basic reference search and manually specified cases.
- Layout changes, undo/redo, interrupted saves, malformed packs, and stale worker responses must not mix revisions or replace a valid project with partial output.
- Qualify a synthetic venue with 100,000 seat records, 250,000 scene triangles, and 500 points of interest within 1 GiB of total application process memory, including workers and the viewer. Bound cached views and rendered image size. This is an unmeasured target, not the capacity of the current starter.
- Record load time, selected-seat render time, query time, image settings, corpus, hardware, and memory together. Run the supported workflow on Windows and Linux.

These checks are future acceptance gates, not results established by the starter. They qualify behavior on declared synthetic geometry only. Real-venue coverage and measured seat-view accuracy are outside this project scope.

## Work sequence

Begin with the venue format, parametric tiers, and independent geometry fixtures. Then add configurable concert layouts, camera transitions, obstruction queries, and software rendering. Build the walking graph and local editor against those shared revisions. Follow with worker coordination, caching, pack migration, failure testing, and scale qualification across the synthetic corpus.

Completing an early milestone leaves the larger system ahead. Keep the current starter small; add each subsystem only when its inputs, failure behavior, and checks are defined.
