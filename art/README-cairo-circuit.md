# Cairo Circuit

The profile uses original projected 3D meshes, rendered as self-contained SVGs. The hero and project panels animate with SVG transforms and moving orbit marks. GitHub displays these as images, so the artwork has a useful static appearance when animation is unavailable.

Run `python art/build_cairo_circuit.py` from the repository root to regenerate the light and dark panels. The mesh projection helpers live in `art/build_orbit.py`. Run `python art/check_profile.py` to validate local image references and responsive panel markup.

The animated technology icons and the geometric Qur’an illustration were restored from the profile’s earlier `8e02780` revision. The contribution calendar and Arabic examples are retained from the later Cairo Index design. The project directory, contact details, and technical descriptions are based on the repositories and profile history.

Panels use proportional SVG view boxes and percentage image widths. The profile uses a single column so panels can shrink with the available width. Small technology icons retain their dimensions and wrap with the surrounding text.
