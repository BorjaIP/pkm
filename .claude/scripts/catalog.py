#!/usr/bin/env python3
"""Regenerate the two generated pages of the vault from its notes:

  wiki/catalog.md    one row per page: [[Page]] | one-line summary (TL;DR or first paragraph) | tags | created
  wiki/tag-index.md  every tag with how many notes use it

Usage (from the repository root):
  python .claude/scripts/catalog.py            # rewrite both files
  python .claude/scripts/catalog.py --check    # only report drift (exit code 1 if something is out of date)
"""
import collections
import datetime
import re
import sys
from pkmlib import VAULT, Page, iter_pages, read_text, write_text, utf8_stdout, summary_of, get_scalar

SECTIONS = [
    ("Notes — Concepts (Zettelkasten)", lambda p: p.area == "notes", "concept notes", "concept note"),
    ("Articles — Papers", lambda p: p.area == "articles/papers", "paper summaries", "paper summary"),
    ("Articles — Webs", lambda p: p.area == "articles/webs", "web articles", "web article"),
    ("Articles — Code", lambda p: p.area == "articles/code", "code articles", "code article"),
    ("Articles — Videos", lambda p: p.area == "articles/videos", "video notes", "video note"),
    ("Wiki — Remembered (Agent territory)", lambda p: p.rel.startswith("wiki/remembered/"), "remembered entries", "remembered entry"),
    ("Wiki — Queries (Agent territory)", lambda p: p.rel.startswith("wiki/queries/"), "archived queries", "archived query"),
    ("Wiki — Lint Reports (Agent territory)", lambda p: p.rel.startswith("wiki/lint-reports/"), "lint reports", "lint report"),
    ("Wiki — Reference (Agent territory)", lambda p: p.rel in ("wiki/tag-index.md", "wiki/ontology.md", "wiki/roadmap.md", "wiki/metrics.md"), "reference pages", "reference page"),
    ("Private — Notes imported from Apple Notes (not published)", lambda p: p.rel.startswith("private/notes/"), "Apple Notes", "Apple Note"),
]

TAIL = """## How to Update This Catalog

This file is **generated**. Regenerate it after any batch of changes (ingest, remember, query-archive, lint fixes), from the repository root:

```bash
python .claude/scripts/catalog.py          # rewrite wiki/catalog.md and wiki/tag-index.md
python .claude/scripts/catalog.py --check  # report drift only
```

- Summaries come from each page's `# TL;DR` (or its first prose paragraph), truncated to ~140 characters.
- To improve a summary, edit the page itself, not this file.
- Logs (`log.md` and `wiki/logs/`) and `wiki/catalog.md` itself are **not catalogued**.
- `private/notes/` (notes imported from Apple Notes) is catalogued in its own section; the rest of `private/` is not. A summary that looks like a credential is withheld. The tag index counts `notes/`, `articles/papers/`, `articles/webs/` and `articles/videos/`.
"""

MEANING = {
    "llm": "Large language models", "gpt": "GPT family and ChatGPT-style models", "ml": "Machine learning",
    "deep-learning": "Deep learning, neural networks", "ai": "Artificial intelligence in general",
    "rag": "Retrieval-augmented generation", "retrieval": "Information retrieval and search",
    "k8s": "Kubernetes", "mlops": "ML operations: pipelines, serving, tracking",
    "ci-cd": "Continuous integration and delivery", "db": "Databases", "os": "Operating systems",
    "ssl": "TLS/SSL and certificates", "mtls": "Mutual TLS authentication", "iac": "Infrastructure as code",
    "etl": "Extract, transform, load and data pipelines",
    "privacy": "Privacy-enhancing technologies (PET), secure computation",
    "federated-learning": "Federated learning", "business-intelligence": "BI and reporting",
    "computer-science": "General computer science", "computer-architecture": "Hardware/computer architecture",
    "knowledge-graph": "Knowledge graphs", "vector-search": "Vector/ANN search and vector databases",
    "tool-use": "LLMs using tools and function calling", "agents": "AI agents", "multi-agent": "Multi-agent systems",
    "fine-tuning": "Fine-tuning and adaptation of models", "rlhf": "Reinforcement learning from human feedback",
    "embeddings": "Text/vector embeddings", "gpu": "GPU training and optimisation",
    "orchestration": "Workflow and pipeline orchestration", "serving": "Model serving",
    "observability": "Monitoring, metrics and tracing", "api-gateway": "API gateways and ingress",
    "grpc": "gRPC and protobuf", "networking": "Networking", "security": "Security", "tools": "Tools and utilities",
    "architecture": "Software and system architecture", "microservices": "Microservices architecture",
    "event-driven": "Event-driven architecture and messaging", "evaluation": "Evaluation of models and RAG systems",
    "hybrid-search": "Keyword plus vector search", "rank-fusion": "Merging ranked lists (RRF)",
    "query-expansion": "Rewriting or expanding queries",    "chunking": "Splitting documents into chunks",
    "devops": "DevOps culture, CI/CD and delivery practice", "aws": "Amazon Web Services",
    "data-engineering": "Data engineering: pipelines, modelling, platforms", "sql": "SQL and relational querying",
    "cloud": "Cloud computing as a delivery model", "linux": "Linux systems and distributions",
    "python": "Python language and tooling", "reasoning": "Reasoning and chain-of-thought in models",
    "container": "Containerisation: images, runtimes, isolation", "jenkins": "Jenkins automation server",
    "dvc": "Data Version Control for datasets and models", "kubeflow": "ML pipelines on Kubernetes",
    "prompt-engineering": "Designing prompts and context for models", "code-generation": "Models producing code",
    "software-testing": "Testing practice and tooling", "storage": "Storage systems and trade-offs",
    "web": "The web platform: pages, browsers, protocols", "docker": "Docker specifically, as opposed to the container concept",
    "gcp": "Google Cloud Platform", "git": "Version control with Git", "istio": "Istio service mesh",
    "nlp": "Natural language processing", "survey": "Survey or literature review papers",
    "transformer": "Transformer architecture", "automation": "Automating manual workflows",
    "co-anthropic": "Anthropic, as a company", "co-openai": "OpenAI, as a company",
    "config": "Configuration management and config files", "dense-retrieval": "Dense (embedding) retrieval",
    "framework": "Frameworks as software artefacts", "late-interaction": "Late-interaction retrieval (ColBERT)",
    "nosql": "Non-relational databases", "windows": "Microsoft Windows", "agentic-workflows": "Multi-step agent workflows",
    "api": "APIs and interface design", "big-data": "Large-scale data processing", "data-apps": "Data applications and dashboards",
    "domain-adaptation": "Adapting models to a domain", "dotfiles": "Dotfiles and shell environments",
    "foss": "Free and open-source software", "homelab": "The home lab and self-hosting",
    "hyperparameter-tuning": "Tuning hyperparameters", "indexing": "Index structures for retrieval and storage",
    "multi-hop-qa": "Question answering across several hops of evidence", "nginx": "NGINX web server and proxy",
    "programming-languages": "Programming languages in general", "self-improvement": "Models improving themselves",
    "tokenization": "Splitting text into tokens", "vscode": "Visual Studio Code", "workflow": "Workflow and process design",
    "ai-agents": "AI agents (alias of agents)", "ai-education": "Teaching and learning with AI",
    "azure": "Microsoft Azure", "bert": "BERT and encoder-only models", "blockchain": "Blockchain and distributed ledgers",
    "claude": "Claude models and Claude Code", "co-google": "Google, as a company", "co-ibm": "IBM, as a company",
    "co-microsoft": "Microsoft, as a company", "configuration-management": "Configuration management tools",
    "containers": "Containers in the plural, as a topic", "data-fever-mcp": "The data-fever MCP server",
    "data-structures": "Data structures", "databases": "Databases in general", "dbt": "dbt transformations",
    "feature-store": "Feature stores", "fever": "The FEVER fact-verification benchmark", "hci": "Human-computer interaction",
    "kafka": "Apache Kafka", "long-context": "Long-context models and their limits", "mcp": "Model Context Protocol",
    "memory": "Memory in agents and models", "omop": "OMOP common data model", "openshift": "Red Hat OpenShift",
    "org-deepmind": "Google DeepMind, as an organisation", "pytest": "pytest, the Python test runner",
    "recommender-systems": "Recommender systems", "scraping": "Web scraping", "self-supervised": "Self-supervised learning",
    "skill-formation": "How agents form and reuse skills", "structured-data": "Structured data and schemas",
    "terminal": "Terminal and shell use", "theory": "Theory and formal foundations",
    "trading": "Trading and markets", "web-automation": "Automating the browser", "zero-shot": "Zero-shot evaluation",
}


def private_pages():
    """Notes imported from Apple Notes and filed in PARA (private/notes/). Only this subfolder is catalogued;
    the raw export (private/ios-notes/) and the rest of private/ are not."""
    base = VAULT / "private" / "notes"
    if not base.exists():
        return []
    return [Page(p) for p in sorted(base.rglob("*.md"))
            if not any(part.startswith(".") for part in p.relative_to(VAULT).parts)]


def all_pages():
    skip = ("wiki/catalog.md", "wiki/log.md")
    pages = [p for p in iter_pages() if p.rel not in skip and not p.rel.startswith("wiki/logs/") and p.rel != "index.md"]
    return pages + private_pages()


_SECRET_LIKE = re.compile(r"(?i)(passw\w*|contrase\w+|token|secret|api[_ -]?key|pin)\s*[:=]\s*\S{4,}")


def first_line(p, n=140):
    """First non-heading line of the body, markup stripped (for list-only notes with no prose paragraph)."""
    for line in p.body.splitlines():
        t = re.sub(r"^\s*(?:[-*+]\s+(?:\[[ xX]\]\s+)?|\d+[.)]\s+|>\s*)", "", line).strip()
        t = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", lambda m: m.group(2) or m.group(1), t)
        t = re.sub(r"[*_`~]|!?\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", t).strip()
        if t and not t.startswith(("#", "---", "|", "```", "<", "Hub:")):
            return t if len(t) <= n else t[: n - 3].rstrip() + "..."
    return ""


def row_summary(p):
    if not p.rel.startswith("private/notes/"):
        return summary_of(p)
    text = summary_of(p)
    if text == "(no summary)":
        text = first_line(p) or text
    if _SECRET_LIKE.search(text):
        text = "(summary withheld: looks like a credential)"
    return text


def cell(text):
    return text.replace("|", "\\|")


def link(p):
    if p.title and p.title != p.name:
        return "[[%s\\|%s]]" % (p.name, cell(p.title))
    return "[[%s]]" % p.name


def ordinal(d):
    return "th" if 10 <= d % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(d % 10, "th")


def build_catalog(pages):
    old = read_text(VAULT / "wiki" / "catalog.md")
    head = old.split("\n## ", 1)[0]
    head = re.sub(r"(\n\s*---\s*)+$", "", head).rstrip() + "\n"   # separator is re-added below
    out = [head]
    total = 0
    for title, pred, plural, singular in SECTIONS:
        rows = sorted((p for p in pages if pred(p)), key=lambda p: p.name.lower())
        total += len(rows)
        out.append("---\n\n## %s\n" % title)
        out.append("| Page | Summary | Tags | Created |")
        out.append("|---|---|---|---|")
        for p in rows:
            out.append("| %s | %s | %s | %s |" % (
                link(p), cell(row_summary(p)), cell(", ".join(p.tags)), cell(p.created)))
        out.append("")
        out.append("*Total: %d %s*\n" % (len(rows), plural if len(rows) != 1 else singular))
    out.append("---\n")
    out.append(TAIL)
    return "\n".join(out), total


def build_tag_index(pages):
    rows = collections.defaultdict(collections.Counter)
    for p in pages:
        area = {"notes": "notes", "articles/papers": "papers", "articles/webs": "webs",
                "articles/videos": "videos"}.get(p.area)
        if not area:
            continue
        for t in p.tags:
            rows[t][area] += 1
            rows[t]["total"] += 1
    target = VAULT / "wiki" / "tag-index.md"
    created = get_scalar(read_text(target), "created") if target.exists() else ""
    if not created:                                   # keep the original date so --check stays stable
        now = datetime.datetime.now()
        created = "%s %d%s %s" % (now.strftime("%A"), now.day, ordinal(now.day), now.strftime("%B %Y %H:%M"))
    order = sorted(rows.items(), key=lambda kv: (-kv[1]["total"], kv[0]))
    out = ["---", "title: Tag Index", "created: " + created, "aliases:", "tags:", "  - meta", "  - wiki", "---", "",
           "# Tag Index", "",
           "Generated list of every tag used in `notes/`, `articles/papers/`, `articles/webs/` and `articles/videos/`, with how many "
           "notes use it. Tags are written in backticks on purpose so this page does not add tags itself. In "
           "Obsidian search use `tag:#name` (for example `tag:#k8s`).", "",
           "**%d tags**, sorted by number of notes. Rules: lowercase kebab-case, reuse an existing tag before "
           "creating one, prefix companies with `co-` and organizations with `org-`." % len(rows), "",
           "Regenerate with `python .claude/scripts/catalog.py` (it writes this page and the catalog).", "",
           "| Tag | Notes | notes/ | papers/ | webs/ | videos/ | Meaning |",
           "|---|---:|---:|---:|---:|---:|---|"]
    for t, c in order:
        out.append("| `%s` | %d | %d | %d | %d | %d | %s |" % (t, c["total"], c["notes"], c["papers"], c["webs"],
                                                              c["videos"], MEANING.get(t, "")))
    out += ["", "Prefixes: `co-*` = company (`co-openai`, `co-anthropic`, `co-microsoft`, `co-ibm`); "
            "`org-*` = organization or lab (`org-deepmind`).", ""]
    return "\n".join(out), len(rows)


def main():
    utf8_stdout()
    pages = all_pages()
    tag_text, ntags = build_tag_index(pages)
    tag_path = VAULT / "wiki" / "tag-index.md"
    cat_path = VAULT / "wiki" / "catalog.md"
    # tag-index first: the catalog lists it as a row (with its summary and date)
    if "--check" in sys.argv:
        tag_ok = tag_path.exists() and read_text(tag_path) == tag_text
        cat_text, total = build_catalog(pages)
        cat_ok = read_text(cat_path) == cat_text
        print("tag-index.md: %s | catalog.md: %s (%d pages, %d tags)" % (
            "up to date" if tag_ok else "OUT OF DATE", "up to date" if cat_ok else "OUT OF DATE", total, ntags))
        sys.exit(0 if (tag_ok and cat_ok) else 1)
    write_text(tag_path, tag_text)
    pages = all_pages()
    cat_text, total = build_catalog(pages)
    write_text(cat_path, cat_text)
    print("tag-index.md written: %d tags | catalog.md written: %d pages" % (ntags, total))


if __name__ == "__main__":
    main()
