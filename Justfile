# Run every check that CI runs.
test: personas prose floorplan

# Check the persona frontmatter, the names and the required sections.
personas:
    uv run --with pyyaml python3 scripts/validate_agents.py --self-test
    uv run --with pyyaml python3 scripts/validate_agents.py

# Check the prose against the STE rules in styles/.
prose:
    #!/usr/bin/env bash
    set -euo pipefail
    # shortcut: falls back to nix when vale is not installed, which also covers
    # the "Without Nix" install path. Drop the fallback when every host has vale.
    if command -v vale >/dev/null 2>&1; then
        vale .
    else
        nix run nixpkgs#vale -- .
    fi

# Run the tests of the drawio-floorplan scripts.
floorplan:
    uv run --with pytest pytest skills/drawio-floorplan/scripts/test_floorplan.py
