# Things Found While Searching for an Aperiodic Convex Pair

From the repository root, build the standalone page and check the Fibonacci construction.

```sh
mise exec -- conda run --no-capture-output -n arisearch python atlas/build.py
mise exec -- conda run --no-capture-output -n arisearch node atlas/fibonacci-test.cjs
```

Open `dist/index.html` in a browser. Pull requests to main run these checks. A successful build on main deploys the page through GitHub Pages.

## Adding a verified tiling

Compare the construction against the catalog for an equivalent repeat or a relabeling. Add a record to an appropriate JSON array in `catalog/` alongside its research certificate. Use a unique permanent lowercase hyphenated `id`, a display `name`, a `group`, a repository-relative source path in `doc`, and the two translation vectors in `basis`. Supply the motif polygons in `faces` with a corresponding species index in `kinds`. Include any distinction from earlier constructions in `details`. The ID is the permanent URL fragment, even if the display name changes.

The builder checks area, edge coverage across lattice translations, and graph coloring. Research certificates establish the exact claims. For a singly periodic construction, supply its generating rule, renderer and verification in place of a two-vector lattice motif.
