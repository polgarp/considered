# Considered

Agentic design skills go stale with new model capabilities and don't work together well with other skills. They don't work as a system.

Considered is an evolving design framework for AI agents to make systematic decisions. One skill includes the process (the **workshop**) and the guidance to be applied (**jigs**). Choices trace to a clear rationale, kept in a per-project **record**. To learn and improve, it absorbs other design skills via **ingestion**: blind tests new guidelines to either reject or keep.

## Install

**Workshop and jigs** (the guidance gathered so far). Claude Code:

```
/plugin install considered --marketplace polgarp/considered
```

Other agents that read Agent Skills: copy or symlink the `considered/` folder into its skills folder.

**Workshop only** (no jigs, grow your own through ingest):

```
git clone https://github.com/polgarp/considered
python3 considered/scripts/export.py <your-skills-folder> --workshop-only
```

## Use

Ask for design work as usual. Considered picks one verb:

- **frame:** what's the problem, for whom
- **direct:** stance and system
- **make:** build it
- **judge:** critique it
- **refine:** improve what exists

On first run it offers a short interview to record your taste. Your taste and history live in `~/.considered/`, so updates never touch them.

## Grow it

Hand it a design skill, an article or your own notes and ask it to ingest them. See `considered/workshop/verbs/ingest.md`.

The testbench that backs ingest decisions (clean runs, blind comparisons) is optional and Claude Code only: `addons/claude-code/`. Make your own if you use a different harness.

## Credits and licence

Ideas came from the sources in [CREDITS.md](CREDITS.md), rewritten in this framework's voice. Apache-2.0.
