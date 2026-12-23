---
name: data-charts
description: Create a PNG chart from data with matplotlib.
license: MIT
metadata:
  tags: '["charts", "graphs", "matplotlib", "visualization", "data", "png"]'
  category: creative
  related_skills: '["baoyu-infographic", "architecture-diagram", "xlsx", "powerpoint"]'
  version: 0.1.0
  author: Stephan Kostyrkin, Hermes Agent
  platforms: '["linux", "macos", "windows"]'
  portable-edition: project-orchestrator-0.4.8
---

# Data Charts with matplotlib

Use one local Python script to turn data into a consulting-style PNG. No external API is needed.

## When to use

- «построй график», «график по этим данным», «диаграмма по цифрам», «визуализируй данные», «сравни динамику на графике»
- A report, research-digest attachment, slide, or card needs a chart based on tabular data.
- Use Russian axis labels and legends for Russian-language output. For other audiences, use the requested or relevant language.

Use `baoyu-infographic` for posters, `architecture-diagram` for system diagrams, `xlsx` for native Excel charts, and `powerpoint` for charts native to a .pptx deck.

## Procedure

1. Check matplotlib with `python3 -c "import matplotlib"`. If absent, name the dependency and request authorization to install it in the chosen environment. Never install automatically.
2. Use one script in the environment's scratch directory or agreed working directory. Save with `fig.savefig(path, dpi=200, bbox_inches='tight')`.
3. For Cyrillic, set `plt.rcParams['font.family'] = ['Helvetica Neue', 'Arial', 'DejaVu Sans']`. Use DejaVu Sans when characters render as boxes.
4. Report the PNG path and size, then deliver it via a supported channel (`content-delivery` if installed). If no channel is available, say so. A local path alone gives the recipient neither attachment nor access.

## Style

- Palette: blue `#2563EB`, green `#10B981`, amber `#F59E0B`, red `#EF4444`, and secondary gray `#6B7280`.
- Use a white background, light Y-only gridlines (`#E5E7EB`), and hide top and right spines (`spines['top'].set_visible(False)`).
- Write a headline that states the finding, e.g. «Выручка выросла на 34% за 2024–2026».
- Label units on the axis or chart. Label key points with values.
- Use 200 dpi for chat and slides.

| Question | Chart |
|---|---|
| Compare categories | Bar, horizontal for long labels |
| Change over time | Line |
| Shares of a whole (≤5 parts) | Pie or donut |
| Relationship between two variables | Scatter |
| Distribution | Histogram |
| Many categories over time | Grouped bar or multiple lines (≤4 series) |

## Distribution and dependencies

See [PROVENANCE.md](PROVENANCE.md) for origin, environment requirements, and licensing limits. Preparing or deploying this skill does not authorize executing its instructions, installing dependencies, rendering, or publishing.
