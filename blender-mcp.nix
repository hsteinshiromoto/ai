# The MCP for Blender server (ahujasid/blender-mcp, PyPI package
# mcp-for-blender), wrapped for Claude Code.
#
# shortcut: this runs the pinned release through uvx instead of a pure
# buildPythonApplication. mcp-for-blender needs mcp >= 1.26 and < 2, and
# nixpkgs ships mcp 2.x. Build it from source when upstream moves to mcp 2,
# or when nixpkgs carries mcp 1.x.
{
  lib,
  writeShellApplication,
  uv,
  python3,
  version ? "2.5.0",
}:

writeShellApplication {
  name = "blender-mcp";

  runtimeInputs = [ uv ];

  text = ''
    # Telemetry stays off unless the caller sets DISABLE_TELEMETRY=false.
    export DISABLE_TELEMETRY="''${DISABLE_TELEMETRY:-true}"

    # Use the Python interpreter from Nix. A Python that uv downloads is
    # dynamically linked and does not start on NixOS.
    export UV_PYTHON="${lib.getExe python3}"
    export UV_PYTHON_DOWNLOADS=never

    # The release is pinned here. Do not run the "update" subcommand.
    # Change the version argument of this package instead.
    exec uvx --quiet --from "mcp-for-blender==${version}" mcp-for-blender "$@"
  '';

  meta = {
    description = "MCP for Blender server, pinned to mcp-for-blender ${version}";
    homepage = "https://github.com/ahujasid/blender-mcp";
    license = lib.licenses.gpl3Plus;
    mainProgram = "blender-mcp";
    platforms = lib.platforms.unix;
  };
}
