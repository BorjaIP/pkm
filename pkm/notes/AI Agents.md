---
title: Agents
created: Saturday 1st February 2025 19:34
aliases: 
tags:
  - ai
  - agents
part_of:
  - "[[Artificial Intelligence]]"
verified: 2026-11-28
relations:
  - "uses: [[MCP]]"
  - "uses: [[LLM]]"

---
Agentic [[Artificial Intelligence|AI]] refers to artificial intelligence capable of making decisions, planning, and adapting to new information in real time. AI agents learn and enhance their performance through feedback, utilizing advanced algorithms and sensory inputs to execute tasks and engage with their environments.

AI agent features three key characteristics:

- **Planning:** an AI agent is capable of creating a step-by-step plan with discrete milestone goals from a prompt while learning from mistakes via a reward system to improve future outputs.
- **Memory:** an AI agent combines the ability to use short-term memory to process chat-based prompts and follow-up prompts with longer-term data retention and recall (often [[RAG]]).
- **Tool use:** an agent can query APIs to request additional information or execute an action based on an end user’s request.

## Protocols

- [[Agent Retrieval Protocol]] — a coverage contract any agent can run: verdict first, the notes that justify it second, and the reranker as a filter (measured) rather than a ranking key.

## Tools & Frameworks

| Tool                                                                                     | Description                                                                                                                                                               |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Browser-use](https://github.com/browser-use/browser-use)                                | Make websites accessible for AI agents                                                                                                                                    |
| [Agentarium](https://github.com/Thytu/Agentarium)                                        | Open-source framework for creating and managing simulations populated with AI-powered agents                                                                              |
| [Jobs_Applier_AI_Agent_AIHawk](https://github.com/feder-cr/Jobs_Applier_AI_Agent_AIHawk) | Jobs_Applier_AI_Agent_AIHawk aims to easy job hunt process by automating the job application process                                                                      |
| [Swarms](https://github.com/kyegomez/swarms)                                             | The Enterprise-Grade Production-Ready Multi-Agent Orchestration Framework                                                                                                 |
| [Memary](https://github.com/kingjulio8238/Memary)                                        | The Open Source Memory Layer For Autonomous Agents                                                                                                                        |
| [Micro-agent](https://github.com/BuilderIO/micro-agent)                                  | An AI agent that writes (actually useful) code for you                                                                                                                    |
| [ACU](https://github.com/francedot/acu)                                                  | A curated list of resources about AI agents for Computer Use, including research papers, projects, frameworks, and tools                                                  |
| [Lightpanda](https://github.com/lightpanda-io/browser)                                   | Lightpanda: the headless browser designed for AI and automation                                                                                                           |
| [Obscura](https://github.com/h4ckf0r0day/obscura) | Rust headless browser engine running JavaScript via V8 for AI agents and scrapers, without Chromium |
| [cognee](https://github.com/topoteretes/cognee)                                          | Memory for AI Agents in 6 lines of code                                                                                                                                   |
| [agent-lightning](https://github.com/microsoft/agent-lightning)                          | The absolute trainer to light up AI agents                                                                                                                                |
| [Paperclip](https://github.com/paperclipai/paperclip)                                    | Open-source platform to orchestrate teams of AI agents with org charts, goal cascading, task ticketing, budget controls, and human approval gates                         |
| [agency-agents](https://github.com/msitarzewski/agency-agents)                           | A complete AI agency at your fingertips — pre-built agent personalities (engineering, design, sales, marketing, product, QA) for Claude Code, Cursor, Aider, and Windsurf |
| [gstack](https://github.com/garrytan/gstack)                                             | Open-source software factory built on Claude Code with 23 specialised AI agents covering a full dev sprint cycle                                                          |
| [Conductor](https://www.conductor.build/)                                                | Mac app to run multiple coding agents (Claude Code, Codex) in parallel, each isolated in its own git worktree                                                             |
| [Superset](https://github.com/superset-sh/superset)                                      | Desktop IDE for running 10+ CLI coding agents simultaneously in isolated git worktrees, with diff viewer and review UI                                                    |
| [vibe-kanban](https://github.com/BloopAI/vibe-kanban)                                    | Kanban board and agent execution platform for managing tasks and reviewing AI coding agent output with branch isolation                                                   |
| [Icarus](https://github.com/esaradev/icarus-daedalus)                                    | Shared memory system for AI agents that store structured markdown files, enabling agents to write, read, and search collaborative work history                            |
| [Kanban](https://github.com/cline/kanban)                                                | Web app for managing multiple CLI agents in parallel with kanban board interface, providing isolated worktrees and terminals for each agent                               |
| [AgentMemory](https://github.com/rohitg00/agentmemory)                                   | Persistent, searchable memory database for AI coding agents that captures tool usage and injects relevant context automatically across sessions                           |
| [Goose](https://github.com/block/goose)                                                  | Open-source AI agent that automates complex engineering tasks autonomously, supporting multiple LLMs and MCP server integration                                           |
| [Agentic AI Prompt Research](https://github.com/Leonxlnx/agentic-ai-prompt-research)     | Documents reconstructed prompt patterns and architectural designs that power agentic AI coding assistants for building autonomous systems                                 |
| [OpenWork](https://github.com/different-ai/openwork)                                     | Open-source local-first platform for running agentic AI workflows with desktop app, CLI, and web server interfaces                                                        |
| [DeerFlow](https://github.com/bytedance/deer-flow) | ByteDance open-source agent harness orchestrating sub-agents, memory and sandboxes for research, coding and creation |
| [Petdex](https://petdex.dev/) | Gallery and installer of animated desktop pets for coding agents. See [[Petdex]] |
| [OpenChamber](https://github.com/openchamber/openchamber)                                | UI for running and reviewing AI coding agents on OpenCode, across desktop, web and mobile                                                                                 |
| [Letta Code](https://github.com/letta-ai/letta-code) | Open-source CLI and desktop harness for agents with persistent memory that improve over time |
| [Link](https://github.com/gowtham0992/link) | Local Markdown memory and source-backed notes shared by Claude, Codex and Cursor via CLI or MCP |
| [pi-config](https://github.com/amosblomqvist/pi-config) | Personal config for the pi coding agent: extensions and skills like headless browser, web search and PDF reader |
| [Honcho](https://github.com/plastic-labs/honcho) | Open-source memory service that stores agent conversations and builds queryable peer representations |
| [mem0](https://github.com/mem0ai/mem0) | Open-source memory layer giving AI agents and apps persistent, searchable memory across sessions |
| [Hindsight](https://github.com/vectorize-io/hindsight) | Agent memory system that helps AI agents learn from experience over time, beyond recalling past conversations |
| [OpenViking](https://github.com/volcengine/OpenViking) | Open-source context database organizing agent memory, knowledge and skills as a virtual filesystem |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Local library, proxy and MCP server that compresses tool outputs, logs and files before LLM calls |
| [OpenHuman](https://github.com/tinyhumansai/openhuman) | Open-source agent harness with a desktop app and a Rust library |
| [OpenKB](https://github.com/VectifyAI/OpenKB) | CLI that compiles raw documents into an interlinked, LLM-maintained Markdown wiki |
| [Herdr](https://herdr.dev/) | Open-source agent-centric environment for Claude Code and Codex: agents keep running when the window closes, with customizable layouts and mods. See [[Herdr]] |
| [Sim](https://github.com/simstudioai/sim)                                                | Collaborative low-code workspace to build, deploy and monitor AI agents and workflows                                                                                     |
| [Orca](https://github.com/stablyai/orca) | IDE for working with a fleet of coding agents (Claude Code, Grok Bot) in one workspace |
| [agentic-code-reviewer](https://github.com/richhaase/agentic-code-reviewer) | CLI that runs parallel AI code reviews across agent CLIs and aggregates the findings |
| [gemini-api-cli](https://github.com/google-gemini/gemini-api-cli) | Single `gemini-api` binary that gives Codex, Claude Code, Hermes or any shell-capable agent access to Gemini models and managed agents |
| [OpenBot](https://github.com/CopilotKit/openbot) | Open, self-hostable alternative to closed AI bots; plugs into any agent, model and tool |
| [a2acode](https://github.com/kanywst/a2acode) | Serves any ACP coding agent (Claude Code, Codex, opencode) over the A2A protocol, preserving tool progress, file diffs and permission prompts |
| [acpx](https://github.com/openclaw/acpx) | Headless CLI client for stateful ACP sessions (pre-1.0, Node ≥ 22.13); worth it mainly when driving 3+ vendors through one interface — see `private/claude-code/sessions/2026-10-09-baton-acp-and-agent-interop-review.md` |
| [tuios](https://github.com/Gaurav-Gosain/tuios) | Terminal window manager for agents: tiling panes, workspaces, restart-proof sessions, one Inbox |
| [substrate](https://github.com/agent-substrate/substrate) | Agent runtime for agent actors; the [[Agent platform of 2027 - blueprints from John Suh]] blueprint, made concrete |
| [BMAD-METHOD](https://github.com/bmad-code-org/bmad-method) | Documented agile method with agent roles: analyst, PM, architect, dev, QA |
| [openwiki](https://github.com/langchain-ai/openwiki) | LangChain CLI that writes and maintains agent documentation for a codebase |
| [mcp-eval](https://github.com/lastmile-ai/mcp-eval) | Eval framework for MCP servers: asserts tool choice, call order, arguments and budgets |
| [drawio-skill](https://github.com/Agents365-ai/drawio-skill) | Agent skill turning code, Terraform, SQL and OpenAPI into editable draw.io diagrams |

For the concepts behind the memory tools above (Honcho, mem0, Hindsight, AgentMemory...), see the survey [[Memory in the Age of AI Agents]]. Practical guides: [[What Is Agent Memory - A Complete Guide]] and [[GBrain Review - An Honest Assessment of Garry Tan's Brain]].

Broader map of how agents reason, self-evolve and collaborate: [[A Survey of Agentic Reasoning for Large Language Models - Towards Recursively Self-Improving and Collective Agents]].

Harness choice for coding agents (cost versus success across Claude Code, Codex and Pi): [[HarnessTax - How Much Does the Harness Matter for Coding Agents]].

## Agent Skills

Skills are now collected in [[Agent Skills]].

## Articles

- [[Open Factory Spec - Software Factories as Code]] — Warp publica bajo MIT un formato de directorio para definir una fábrica de agentes: workers con un `foreman`, blueprint de stages con gates humanos, scorers con rúbrica y benchmarks anclados a un sha; el spec no trae runtime
- [[Agent platform of 2027 - blueprints from John Suh]] — la capa de aplicación como sistema operativo agéntico: agentes como actores aislados, N agentes sobre M máquinas, sistema de ficheros POSIX con RBAC por directorio, conversación separada de sesión, bandeja de aprobaciones y workflows durables definidos en código
- [[Claude Can Do All of This - Most People Have No Idea]] — recorrido por las features de producto de Claude (Projects, Memory, Chrome, Cowork, tareas programadas, Skills, CLAUDE.md, Claude Code) con un prompt usable por cada una; el tema real es persistencia: no repetir el contexto cada sesión
- [[OpenWorks - AI support network for small businesses]] — OpenAI pays practitioners to embed in local businesses: $8,000/month stipend, US-only pilot.
- [[Let It Flow Agentic Crafting on Rock and Roll Building the ROME Model]] — A comprehensive Agentic Learning Ecosystem (ALE) providing end-to-end infrastructure for training open-source agent...
- [[Multi-Agent Memory from a Computer Architecture Perspective - Visions and Challenges Ahead]] — A position paper that treats multi-agent memory as a computer architecture problem instead of a prompt or database...
- [[RestGPT - Connecting Large Language Models with Real-World RESTful APIs]] — RestGPT connects LLMs to real-world RESTful APIs through a coarse-to-fine planning loop — planner, API selector...
- [[If your team is too busy doing their normal job to experiment with AI you are preparing them to be replaced]] — Huntley puts the burden on the manager: no protected experimentation time means preparing the team for redundancy, plus a three-bucket hiring rubric that scores demonstrable curiosity instead of tool names
- [[Grok Bot - The Ultimate Guide (From Your First Bot to a Team That Works While You Sleep)]] — xAI da a cada bot su propio ordenador y su propia memoria, y la diferencia con un chatbot está en el primer mensaje: trabajo, fuentes, línea de aprobación y «recuerda esto». El resto es skills, rutinas, un bot por trabajo y cinco reglas de preguntar antes para todo lo que no se puede deshacer
- [[Grok Bot Agents - How to Automate Your Life in 10 Steps (Full Tutorial)]] — El mismo producto desde la otra punta: un bot es un rol que persiste, así que el trabajo es escribir su carta (qué posee, qué es buen trabajo y **dónde para**). La línea de aprobación se dibuja por reversibilidad, no por tamaño: lo que se deshace en un minuto lo termina solo, lo que ve un tercero se aparca
- [[How to Build a Multi-Agent Orchestrator from Scratch]] — La capa que casi nadie explica: **harness** (ejecuta un modelo) frente a **orquestador** (envuelve harnesses que no se ven). Cuatro problemas en orden —injectar capacidades, entregar mensajes, sobrevivir a caídas, cambiar de modelo sin perder la caché— cada uno con dos diseños y su coste: MCP vs CLI+skill, árbol RPC vs buzón persistente, outbox transaccional vs fencing por Dispatch ID
- [[Gemini 4 Neon - Build an AI Agent team with the best Google model in 8 Steps (Full-course)]] — La mitad práctica del mismo lanzamiento: Orchestrator (Neon planifica, Hydrogen teclea), el equipo escrito en `.agents/` con un verificador **read-only y en otro modelo**, y el primer `/swarm` que solo audita. Incluye la curva de coste del pensamiento (low→xhigh ≈ 1×→8,6×) y los prompts reales
- [[Google Antigravity + Gemini 4 Neon - How To Master Agent Teams in Claude Code KILLER (Full Course)]] — La escalera de siete peldaños (chat, sub-agentes, orquestador, workflows, swarm con verificador, boost, teamwork) y el dato que importa: el mismo modelo puntúa **39 % con su harness de proveedor y 12,8 % en mini-SWE**, así que un benchmark mide el harness tanto como el modelo. Los prompts del artículo no existen: solo los títulos
- [[Second Brain Engineering - Build a Grok Bot That Turns Your Notes Into Finished Work]] — El cerebro fuera del portátil: una carpeta con `raw/`, `voice.md`, `rules.md` y `out/`, y la regla que lo sostiene todo —cada afirmación con fuente y fecha de comprobación— más el orden correcto: hacer la tarea a mano, guardarla como skill y **solo después** ponerle horario
- [[How to Build an Agent Team in Grok Bot with Opus 5.5 and GitHub (Lauren Tan's Method)]] — Cuatro roles (Chief enruta, Lead planifica, Builder ejecuta, Reviewer verifica el SHA exacto) sobre una **skill de verificación guardada en el repo**: lanzar, comprobar que es la instancia correcta, conducir la app, conservar la evidencia y limpiar. Solo un humano fusiona, y un commit nuevo invalida el veredicto anterior
- [[How Google engineers build production AI agent loops]] — El paso de prompt a **loop engineering**: cuatro capas alrededor del `while` (contexto y skills, guardarraíles deterministas, revisión semántica y multimodal, evaluación del propio harness), cada una contra un fallo concreto del bucle
- [[Prompt, Context, Harness, Loop, Graph - The Full Agent Stack in One Course]] — El modelo es la parte más pequeña del sistema: cinco capas que se anidan (prompt dentro de contexto, dentro de harness, dentro de loop, dentro de graph) y una escalera de 7 niveles. Se depura la capa, no la salida, y el «done» no puede pertenecer al modelo
