# Engine plan

Build a CPU renderer and visibility engine for large fictional venues. A seat selector and local browser viewer will expose the geometry results. The main challenge is producing correct views and obstruction answers while scene edits invalidate geometry, spatial indexes and cached work.

The current code only projects a small seating bank to SVG and provides one independent segment and triangle reference. The systems below remain to be built.

## Geometry and scene updates

Compile curved tiers, aisles, portals, rails, floors and event equipment from generated parameters. Preserve seat identifiers, transforms and eye points through compilation, editing and saved revisions. Keep chair meshes shared and bound the number and complexity of instances.

A stage move or closed portal can affect both visibility and access. Record those dependencies so edits invalidate the right meshes, index regions and route connections. Failed updates must leave the last valid revision usable.

## Visibility and rendering

- Complete the scalar obstruction reference, including coplanar overlap and explicit boundary rules. Use it to qualify an accelerated triangle query structure.
- Add camera clipping, triangle rasterization, a depth buffer and opaque materials. Check screen projections and small obstruction masks independently.
- Keep rendering and visibility queries on the same geometry revision. A simplified preview must be labelled separately from a view used for a visibility answer.
- Treat field and stage samples as sampled measurements. Do not call a sampled percentage exact visibility over the whole surface.

Support large scenes without expanding every chair into a separate mesh. Bound worker queues, image buffers and caches. Old worker results must be rejected after an edit, even if they finish after a newer request.

## Route consistency

Add a walking graph connected to seat entry anchors, doors and invented concessions. A route must obey current closures and access rules. Return unreachable when no valid route exists.

This graph exercises the same revision and dependency handling as the renderer. Compare route cost with an independent search on a freshly rebuilt reference graph after each edit. Check projected route points against the geometry in the matching view.

## Editing and saved work

Use a local browser interface with bundled HTML, CSS and JavaScript over a Python loopback service. Keep drawing on a 2D canvas with software rendering and no GPU requirement. Add seat picking, camera movement and undo only after scene revisions are explicit.

Save geometry parameters, seat identifiers, graph connections and revision metadata together. Loading, undo and interrupted saves must preserve a complete scene. The viewer must never combine an old image with a newer route or seat label.

## Qualification

The [benchmark specification](benchmarks.md) defines the proposed machine profile, 100,000 seats, triangle and instance budgets, graph scale and 100 recorded edits. It includes a one second p95 limit from edit receipt to a valid route and a two second p95 limit for an uncached still at 1280 by 720.

Those are unmeasured goals. Correctness against independent geometry, obstruction and route references is required before a speed result counts. All inputs stay synthetic, including venue layouts, concessions and test histories. No real stadium reconstruction or ticket service is part of this scope.
