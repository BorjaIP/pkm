---
title: Integrate memory and knowledge base system into Meridian
project: meridian
task: integrate-memory-and-knowledge-base-system-into
---
# Integrate memory and knowledge base system into Meridian

> Detail preserved from the legacy task note and plan note (created 2026-04-04 22:08) when the legacy layout was removed. The live task is in `project.md`.

## References

- [Karpathy - LLM memory patterns](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [obsidian-mind](https://github.com/breferrari/obsidian-mind)
- [agentmemory](https://github.com/rohitg00/agentmemory)

## Goals (from the legacy task note)

- Persistent memory layer for agent context across task iterations
- Knowledge management system integrated with Meridian
- Better context retention for complex multi-step tasks
- Support for learning from past task executions
- Folder structure (memory/, kb/, or alternative) and approach to be decided during planning, using the Opus model

## Acceptance criteria (from the legacy task note)

- [ ] Plan document created with design for memory/KB system architecture
- [ ] Integration points identified within existing Meridian codebase
- [ ] Folder structure and file organization defined
- [ ] Implementation strategy documented
- [ ] Model designation: Opus for planning due to task complexity

## Planned execution order (from the legacy plan note)

1. Research memory systems from provided references
2. Design memory/KB schema and integration points
3. Define folder structure and file organization
4. Plan implementation strategy

## Update 2026-10-10

Part of this scope is now covered by gentle-ai + Engram (agent memory, `odd/<feature>/tasks`). Re-evaluate before starting.
