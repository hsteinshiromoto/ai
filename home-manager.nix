# Home Manager module: register the MCP for Blender server with Claude Code.
#
# It writes the server into programs.claude-code.mcpServers, so it needs
# programs.claude-code.enable = true.
self:
{
  config,
  lib,
  pkgs,
  ...
}:

let
  cfg = config.programs.claude-agents.blender-mcp;
in
{
  options.programs.claude-agents.blender-mcp = {
    enable = lib.mkEnableOption "the MCP for Blender server in Claude Code, for the blender-scene skill and the 3d-engineer agent";

    package = lib.mkOption {
      type = lib.types.package;
      default = self.packages.${pkgs.stdenv.hostPlatform.system}.blender-mcp;
      defaultText = lib.literalExpression "inputs.ai.packages.\${system}.blender-mcp";
      description = "The MCP for Blender server package.";
    };

    telemetry = lib.mkOption {
      type = lib.types.bool;
      default = false;
      description = ''
        Whether the server sends its anonymous usage record. The default is
        false, which sets DISABLE_TELEMETRY=true.
      '';
    };

    extraArgs = lib.mkOption {
      type = lib.types.listOf lib.types.str;
      default = [ ];
      example = [
        "--host"
        "192.168.1.20"
      ];
      description = "Arguments for the server, for example the host and port of a Blender on another computer.";
    };
  };

  config = lib.mkIf cfg.enable {
    warnings = lib.optional (!config.programs.claude-code.enable) ''
      programs.claude-agents.blender-mcp.enable is true, but
      programs.claude-code.enable is false. Claude Code does not get the
      blender MCP server until you enable programs.claude-code.
    '';

    programs.claude-code.mcpServers.blender = {
      type = "stdio";
      command = lib.getExe cfg.package;
      args = cfg.extraArgs;
      env.DISABLE_TELEMETRY = if cfg.telemetry then "false" else "true";
    };

    # Puts "blender-mcp install-addon" on the PATH.
    home.packages = [ cfg.package ];
  };
}
