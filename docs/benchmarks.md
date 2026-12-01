# Proposed qualification gates

These are targets for the planned engine. None has been measured or passed by the starter. The existing SVG demo uses a 960 by 540 viewport and is not the renderer under qualification.

## Machine and scene

Use a proposed benchmark machine with four logical CPU cores available to the application and 16 GiB of installed RAM. This is a test profile, not a platform guarantee. Record the actual CPU model, operating system, Python version and core affinity. Disable GPU rendering. Use a fixed 1280 by 720 viewport with opaque materials, one pixel sample and one directional light; no textures or shadows in this gate.

The fixed synthetic corpus must contain all of the following.

- 100,000 seat records with stable identifiers, eye points and entry anchors.
- 250,000 unique triangles in total. This includes 249,988 static building and event triangles and one shared chair proxy capped at 12 triangles.
- 100,000 instances of that chair proxy. Keep transforms and instance bounds, rather than storing expanded meshes. Full expansion would be 1,449,988 triangle placements and is not free geometry outside the budget.
- 10,000 walking graph vertices, 30,000 directed edges and 500 points of interest included in those vertices. Seat entry anchors refer to graph vertices; the 100,000 seats are not additional persistent graph vertices.

Include curved tiers, rails, overhangs, narrow portals, blocked seats and disconnected routes. Publish generator parameters, seeds, event layouts and content hashes. All coordinates stay within the reference helper's supported range. No real venue data or external assets are used.

The combined application memory ceiling is 2 GiB, including Python, workers and the local browser with its helper processes. Sample and sum resident memory every 50 ms throughout loading and measurement. Shared pages counted in multiple processes remain counted; record the operating system metric. Do not report only the main Python process. Bound temporary disk use and record its peak separately.

## Timing

Load the baseline scene once before measurement. Record loading, scene compilation and index construction as separate timings. Complete no work that depends on a later edit before its timer starts. Timing uses monotonic wall time and includes worker transfer and client revision checks.

Run 100 sequential edits generated with seed 20261130. Save the exact edit list with the results. Use 34 stage moves, 33 door toggles and 33 edge closures or reopenings. Each edit changes one item and is followed by one fixed seat to point of interest route query. Include both reachable and unreachable results. Run the same recorded sequence for every implementation being compared.

The route timer starts when the edit command enters the engine. It ends when the client accepts the correct route or unreachable result for that revision. It includes dependency invalidation, affected geometry and graph updates, queue delay, one route search, serialization and rejection of stale results. The proposed p95 limit is one second. Report all 100 timings, including failed requests; the 95th sorted timing is p95. A failed or incorrect request fails the gate rather than disappearing from the sample.

After each edit, request one uncached still from a recorded seat. Measure through receipt of the complete image and revision metadata at the client, including queue delay and rendering. The proposed p95 limit is two seconds over the same 100 revisions. Use the full declared geometry and settings. Do not substitute the current wireframe preview or remove required occluders to meet the time.

## Geometry and visibility

Check compiled seat positions against independent fixtures within 1e-6 meters. Project known points within one pixel of independent pinhole calculations at the fixed viewport. Preserve seat identifiers, eye settings and layout revision through save, load and undo.

Compare at least 10,000 recorded sightline segments against an independent scan of all relevant triangles with no spatial index. Include thin rails, reversed triangle winding, shared edges, vertex contacts and nearly grazing segments. Triangle edges are closed and the eye and target endpoints are open. Hit distances must agree within 1e-6 meters. Every query must agree on blocked or clear; samples within 1e-6 meters of an edge or endpoint are reported separately and are not silently removed from the gate.

Use small correctness scenes capped at 256 triangles for those 10,000 segments. Separately compare 128 fixed segments in the full venue against a scan of every triangle placement, including chair instances. Record the reference runtime separately from the accelerated query timings. This keeps the detailed boundary corpus bounded while still checking full scene indexing and instances.

The current rational helper preserves supplied integer and binary float coordinates exactly. It is a starting reference, not a claim that the future floating point engine is exact. Coplanar overlap handling must be completed before qualification. Degenerate geometry must be rejected explicitly. An unsupported case cannot be reported as clear.

A fixed set of samples establishes visibility only for those segments. A percentage based on field or stage samples is an estimate, not exact visibility over the continuous surface. Record sample positions and density alongside any such percentage.

## Route and view consistency

For each edit, rebuild a separate reference graph and run a simple shortest path search without cached routes. Compare reachability and shortest cost within 1e-6 meters; equal cost paths may use different vertices. Check that every returned edge is open and permitted, including the seat anchor connection.

Known small scenes must match independent projected points and obstruction masks. Rendered route points must match independently projected graph coordinates within one pixel. The view, route and labels must all identify the same layout revision.

Repeat save, load and undo sequences and inject delayed worker results from older revisions. Such results must never appear with a newer seat label or route. Interrupted saves must leave the last complete revision usable. These correctness checks are required even when the timing targets pass.
