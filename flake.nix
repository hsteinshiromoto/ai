{
  description = "Claude agents, skills and commands, and the MCP servers that they need";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "aarch64-darwin"
        "aarch64-linux"
        "x86_64-linux"
      ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      packages = forAllSystems (
        pkgs:
        let
          blender-mcp = pkgs.callPackage ./blender-mcp.nix { };
        in
        {
          inherit blender-mcp;
          default = blender-mcp;
        }
      );

      homeManagerModules = {
        blender-mcp = import ./home-manager.nix self;
        default = self.homeManagerModules.blender-mcp;
      };

      # The tools that `just test` runs.
      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShell {
          packages = with pkgs; [
            just
            uv
            vale
          ];
        };
      });

      formatter = forAllSystems (pkgs: pkgs.nixfmt-rfc-style);
    };
}
