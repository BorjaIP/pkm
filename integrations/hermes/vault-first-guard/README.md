# vault-first-guard (Hermes hook)

A read-only Hermes plugin that runs the vault retrieval protocol before every turn, so the
standing order *"consult the Second Brain first"* stops being a sentence in a prompt that a
model may skip.

It does no retrieval of its own. It calls `.claude/scripts/answerable.py --context` and
injects its stdout verbatim, which is why every harness sees the same words:

```
[second-brain] Borja's standing order: ...
Coverage (answerable.py): 0.87 — covered
Jev rerank: jev+local, 3 of 5 kept, answerable 0.94, gate open. Read only the kept notes, in this order.
- notes/Kafka.md (4.1 [jev 0.93, keep]; matched: kafka, streams)
Read the note that owns the concept before answering; cite its path.
```

The contract itself lives in [`docs/retrieval-protocol.md`](../../../docs/retrieval-protocol.md);
this directory is one adapter for it.

## What it does per turn

1. Skips slash commands, empty messages and turns shorter than four words.
2. Runs `answerable.py --context [--rerank] "<message>"` out of process with a 9 s budget.
3. Returns `{"context": "<block>"}` so Hermes injects it before the model speaks.
4. Fails open: a missing script, a timeout or any exception leaves the turn untouched and
   logs a warning. Coverage is an optimisation, never a blocker.
5. Falls back, if `answerable.py` is unavailable, to the concept registry in
   `pkm/wiki/ontology.md` plus a rarity-weighted grep over the whole vault.

## Install

```bash
git clone <this repo> ~/pkm
mkdir -p ~/.hermes/plugins
ln -s ~/pkm/integrations/hermes/vault-first-guard ~/.hermes/plugins/vault-first-guard
hermes plugins enable vault-first-guard   # or add it to plugins.enabled in config.yaml
```

The plugin resolves the repository from its own location (`<repo>/integrations/hermes/...`),
so a symlink is enough and edits in the repo take effect on the next restart. Dropped in as
a plain copy it falls back to `/home/bis/pkm`, and `PKM_VAULT_DIR` overrides the vault path
for a different checkout.

Jev is optional. Without `PKM_JEV_RERANK=1` the hook still injects the coverage block, just
with the five lexical candidates unfiltered:

```ini
# ~/.config/systemd/user/hermes-gateway.service.d/10-vault-rerank.conf
[Service]
Environment=PKM_JEV_RERANK=1
Environment=PKM_JEV_ORDER=bm25
Environment=PKM_JEV_PRIVACY=private-lead
```

## Other harnesses

There is nothing Hermes-specific about the protocol: any agent that can run a command gets
the same block from `python3 .claude/scripts/answerable.py --context "<question>"`. The hook
exists because a voluntary rule is skipped under load, and because the injection has to
happen before the model reasons, not after.

| Harness | Wiring |
|---|---|
| Hermes | This plugin, `pre_llm_call` |
| Claude Code | `CLAUDE.md` imports `AGENTS.md`, which carries the command; skills under `.claude/skills/` |
| Codex / Cursor / Aider | `AGENTS.md` is read natively |
| Cron or CI | Run the command, branch on the exit code (`0` covered, `2` partial, `3` none) |

## Limits

- The fallback grep is a different implementation from `answerable.py`, and it will drift.
  It exists only for the seconds in which the script is missing or slow.
- It never reads file contents into the prompt, only paths and scores. A private note leaves
  the machine only through the reranker, and only as a 300-character lead.
