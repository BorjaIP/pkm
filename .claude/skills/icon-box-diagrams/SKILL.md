---
name: icon-box-diagrams
description: "Use when drawing system diagrams with real tool logos."
version: 1.0.0
author: Borja, Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [diagram, svg, architecture, icons, artifact]
---

# Icon box diagrams

## When to Use

The user wants a diagram of how systems connect (who uses what, where it runs, where data lives) that a person understands at a glance, with the official logos of the tools (MLflow, Airflow, AWS, Kubernetes, Keycloak...). Typical targets: an Artifact Manager page, a doc, a PR. Not for flowcharts of code or detailed sequence diagrams.

## Design rules (the user rejected a dense diagram once: "it tells me nothing")

- Schematic: boxes and arrows, at most ~16 boxes, at most 4 words per label, 1-3 short sub-lines inside a box. No IDs, ARNs, paragraphs or secret names in the picture; put detail in tables below it.
- Left to right in 3 columns: who uses it, the central system with where it is deployed and where its data lives, what hangs off it (serving, downstream callers).
- Arrow labels are verbs of what the app really does (log runs, register, load model, run inference here, reads artifacts), taken from the code, not guessed. Use a different colour/style when the behaviour differs (inference inside the app vs through a service).
- Real logos where they exist; where they do not (internal apps, Metaflow), use a plain rounded box with text and a generic mark (Python, Docker). Never invent a logo.
- At most two small badges (e.g. a yellow change flag, a purple future feature) and a one-line legend.
- Large text (>= 16 px, the generator defaults to 20-25), gaps >= 32 px.
- Find the facts in code first: who calls what, which operation. A diagram built from memory misleads.

## Procedure

1. Collect facts (read-only): callers, hosts, operations, where the data lives. Mark inferred vs verified.
2. Write a JSON spec like `templates/example-spec.json` (columns, nodes with `icon`, `sublabels`, colours; edges with `label`, `colour`, `width`, `style`; legend). A list of specs builds several diagrams.
3. Build: `python3 scripts/build_diagram.py --icons assets/icons --out <dir> spec.json`. It prints box/icon counts and reports box overlaps.
4. Render and LOOK at it: `rsvg-convert -w 1800 x.svg -o x.png` (brew has it; `qlmanage -t -s 1800` is the fallback), then view the PNG. Fix overlaps by editing the spec (column widths, `gap_after`, `label_fraction`, `elbow_step`).
5. Publish. The Artifact Manager (static HTML) cannot load external images or scripts: icons must be inlined, which the generator does with unique id prefixes (`id_prefix` per diagram, so several SVGs in one page do not collide). Do not use Mermaid there.

## Icons

`assets/icons/` has Simple Icons (CC0) and official AWS architecture icons already downloaded: mlflow, mlflow-official (wordmark), apacheairflow, postgresql, kubernetes, keycloak, argo, jenkins, docker, python, scikitlearn, snowflake, datadog, grafana, github, cloudflare, prometheus, aws-s3, aws-aurora, aws-eks, aws-batch, aws-step-functions, aws-secrets-manager. To add one:
- Simple Icons: `https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/<slug>.svg` (404 for some brands such as Amazon and Slack).
- AWS official set: `https://raw.githubusercontent.com/weibeld/aws-icons-svg/main/q1-2022/Architecture-Service-Icons_01312022/<Arch_Category>/64/Arch_<Service-Name>_64.svg`; list paths with the GitHub tree API.
- MLflow wordmark: `https://raw.githubusercontent.com/mlflow/mlflow/master/assets/logo.svg`.
Simple Icons paths have no fill: set the brand hex in the spec's `icon_colours`. Add a footnote that logos are trademarks of their owners used for identification.

## Pitfalls

- Judge the generator by its own output line, not by a piped `| head` exit code.
- Always render and view the result: the generator avoids box overlaps but not awkward arrow routing.
- The worker that publishes the artifact needs the Fever Data MCP: use Claude Code (see `ticket-harness-routing` and `claude-code` for the invocation), give it the SVG and the spec, and ask it to read the page back after publishing.
- Keep the artifact private until the user shares it.

Worked example: `templates/example-spec.json` is the MLflow architecture diagram (who uses MLflow, Aurora, S3, model serving) plus a second 'where it runs' diagram.

## Related skill

`stack-diagram` (upstream caru-ini/stack-diagram, installed alongside) draws cloud-style stack diagrams from a sentence with logos fetched at build time and PNG rendering via Playwright. Use it for generic stacks; use this skill for Fever system maps built from a JSON spec with the bundled icons.
