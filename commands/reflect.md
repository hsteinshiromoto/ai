---
description: "Send the queued learnings to ~/.claude/rules/ (claude-reflect)"
---
Invoke the `claude-reflect:reflect` skill with the arguments `$ARGUMENTS`.

Use the Skill tool: `skill: "claude-reflect:reflect"`, `args: "$ARGUMENTS"`.

This file exists only to restore the short `/reflect` name. Claude Code
namespaces plugin commands as `/claude-reflect:reflect`, but the plugin's
documentation still uses the bare form.

**`~/.claude/CLAUDE.md` is read-only.** It is a symlink into `/nix/store`, so a
write fails with EROFS. The plugin names it as the global tier and offers to
apply there, but that offer cannot succeed. Send a global learning to
`~/.claude/rules/*.md` instead, which is the plugin's global rule tier and stays
writable. Run `/reflect --targets` first to see where the plugin intends to
write.
