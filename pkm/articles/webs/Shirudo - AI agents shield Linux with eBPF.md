---
title: Shirudo - AI agents shield Linux with eBPF
created: Saturday 28th November 2026 17:05
aliases:
  - Shirudo
tags:
  - security
  - linux
  - co-openai
  - agents
  - containers
---
- https://thehackernews.com/2026/11/openai-and-cisco-unveil-ai-assisted.html
- Type: article
- Source: The Hacker News · November 2026

---

# TL;DR

Shirudo is an open-source Linux runtime from OpenAI and Cisco where an agent writes signed eBPF shields that block the vulnerable code path of an exploit while the service keeps running, buying time to test and roll out the real patch.

# Summary

AI has inverted the defender's timeline: **mean time to exploitation is now negative**, so a fix that takes days or weeks to reach most systems is a fix that arrives after the attack. Shirudo attacks that gap at the kernel instead of at the package. A **guardian agent** writes **eBPF** programs — sandboxed code the kernel runs without restarting or modifying the system — that drop only the traffic pattern proving the exploit, letting legitimate requests through. Shields can be run in monitor mode first, are **cryptographically signed** before loading, and deploy without stopping the service. It is built on **Tetragon**, the eBPF security platform Isovalent open-sourced in 2022, but is designed around agents rather than human-authored policy.

# Key takeaways

1. Treat **patching latency** as the vulnerability: a shield that blocks one code path minutes after disclosure beats a patch that lands in weeks.
2. Reach for **eBPF** when mitigation must not interrupt the workload — kernel-level enforcement without restart, rebuild or sidecar.
3. Run every shield first in **observation mode** to prove it blocks the exploit and not the legitimate request that shares the same syscall.
4. **Sign and verify** shields before they load: an agent-authored kernel hook is a supply-chain surface of its own.
5. Staying on Tetragon as the base means the primitive is already proven; the novelty is the agent writing the policy, not a new kernel runtime.

# Tools and concepts

| Item | Role in the page |
|---|---|
| Shirudo | The runtime that loads agent-written shields into the Linux kernel |
| [[Linux]] | The kernel whose eBPF VM hosts the mitigations |
| [[Security]] | Defensive posture the tool serves |
| Tetragon | eBPF security platform by Isovalent that Shirudo builds on |
| eBPF | Sandboxed in-kernel programs used to filter syscall-level behaviour |
| [[Containers]] | Workload type that benefits from mitigation without restarts |

# When to use

1. When a critical CVE hits and the patch will not reach your fleet for days.
2. When evaluating whether agent-authored security policy is safe enough to run in a kernel.
3. When designing runtime defence for workloads that cannot tolerate a restart.

# Caveats

- Vendor announcement piece: no benchmark of false positives, overhead or how often a shield blocks legitimate traffic.
- OpenAI and Cisco are both launching partners; the quotes come from their own executives.
- Requires a Linux kernel with eBPF support and a policy for who approves and signs a shield.

---
Related: [[Security]] [[Linux]] [[Containers]] [[Docker]] [[Observability]]
