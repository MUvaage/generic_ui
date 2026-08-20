# generic_ui

Public, non-sensitive tests of [Panel](https://panel.holoviz.org/) and
[Panel Material UI](https://panel-material-ui.holoviz.org/).

## Agent skills

The [`skills/`](skills/) folder contains standalone [Agent Skills](https://agentskills.io/)
pulled from [MarcSkovMadsen/holoviz-mcp](https://github.com/MarcSkovMadsen/holoviz-mcp)
(BSD-3-Clause). Each `SKILL.md` gives an AI assistant best-practice guidance for a part of
the HoloViz ecosystem:

- `panel` — core Panel development
- `panel-material-ui` — Panel Material UI components
- `panel-custom-components` — custom Panel components
- `panel-holoviews` / `holoviews` / `hvplot` — plotting
- `param` — parameterized classes
- `holoviz-mcp-cli` — holoviz-mcp CLI

## Setup

```bash
pip install -e ".[dev]"
```
