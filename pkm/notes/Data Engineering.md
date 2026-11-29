---
title: Data Engineering
created: Friday 21st March 2026 00:35
aliases:
  - DE
tags:
  - data-engineering
  - etl
verified: 2026-11-28

---
**Data Engineering** is the discipline of designing, building, and maintaining the infrastructure and systems that collect, store, transform, and deliver data reliably at scale. It bridges raw data sources and the consumers of that data — including [[Data Applications|data applications]], [[Machine Learning]] models, and [[Business Intelligence]] dashboards.

Data engineers are responsible for building [[Data Orchestration|data pipelines]] (ETL/ELT), managing [[Databases|databases]] and data lakes, ensuring [[Data Governance|data quality and governance]], and enabling efficient [[Data Extraction|data extraction]] from heterogeneous sources. They work closely with [[Data Platforms]] and streaming systems like [[Kafka]] to move and process data at scale.

| Tool/Resource                                                                               | Description                                                   |
| ------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| [NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology) | Builds a certified semantic layer (concepts, mappings, joins, metric SQL, lineage) from database metadata and serves it to agents over MCP |

## Articles

- [[How to structure your data transformations]] — Clean/Prep/Core/Mart: four layers inside the transformation code, each reading only the one below.
- [[NVIDIA Auto Ontology - ontologies that agents can query]] — the six elements (concept, mapping, relationship, metric, lineage, certification) and `check_answerable`: refuse to answer what the data does not cover.
- [[SpreadsheetLLM - Encoding Spreadsheets for Large Language Models]] — SpreadsheetLLM introduces SheetCompressor, a three-stage encoding pipeline that reduces spreadsheet token count by 96x...
