---
title:  Security
created: Tuesday 5th March 2024 12:32
aliases: 
tags:
  - security
  - tools
verified: 2026-11-28
relations:
  - "part-of: [[DevOps]]"

---

| Tool                                            | Description                                              |
| ----------------------------------------------- | -------------------------------------------------------- |
| [Falco](https://github.com/falcosecurity/falco) | Cloud native runtime security tool for Linux OS          |
| [ffuf](https://github.com/ffuf/ffuf)            | Fast web fuzzer written in Go                            |
| [Ghidra](https://github.com/NationalSecurityAgency/ghidra) | Software reverse engineering framework by the NSA: disassembler, decompiler and scripting |
| [Prempti](https://github.com/falcosecurity/prempti) | Falco-based policy layer that allows, blocks or confirms AI coding agent tool calls and logs them |
| [MailAccess](https://github.com/KatrielMoses/MailAccess) | Self-hostable OSINT platform that checks an email address against breaches, social networks and DNS |
| [Zero Breach](https://github.com/interplains/zero-breach) | Local read-only Python scanner for traces of AdFection/Candiru spyware; no install needed |
| [YubiKey](https://github.com/Opsek/Yubikeys-cheatsheet) | Hardware security key: FIDO2, OTP, GPG, SSH. See [[YubiKey]] |
| [1Password for Agents](https://1password.com/personal-ai-agent-integrations) | AI agents sign in without seeing credentials; the user approves each fill on their own device |
| [Bitwarden Agent Access SDK](https://bitwarden.com/products/secrets-manager/) | Just-in-time credential injection for agents with human approval and end-to-end encryption |
| [Airgorah](https://github.com/martin-olivier/airgorah) | Linux GUI for auditing WiFi security: captures handshakes and PMKIDs, tests deauthentication; only for networks you own |
| [ARTEX](https://github.com/BaaRai/ARTEX) | Self-hosted multi-agent offensive security: a planner explores, workers run real tools, and each finding stays bound to the assets and HTTP traffic that prove it |
| [rea](https://github.com/morluto/rea) | Agent harness for reverse engineering: app behaviour, managed and Electron/JS internals down to native binaries |
| [VeraCrypt](https://veracrypt.io/en/Downloads.html) | Open-source disk and container encryption with plausible deniability volumes; fork lineage of TrueCrypt |
| [OSINT4ALL](https://start.me/p/L1rEYQ/osint4all) | Curated start.me page of OSINT/SOCMINT resources |
| [[Flipper Zero]] | Portable multi-protocol tool for RFID, NFC, sub-GHz and IR, used for physical-security testing |
| [garak](https://github.com/NVIDIA/garak) | NVIDIA's LLM vulnerability scanner: probes models and LLM apps for prompt injection, jailbreaks, data leakage and more |
| [Shannon](https://github.com/KeygraphHQ/shannon) | Autonomous AI pentester for web apps and APIs: reads the source, exploits the running app, reports only proven findings (AGPL-3.0) |
# Secure Protocols
## TLS

**TLS** is a cryptographic protocol that provides end-to-end security of data sent between applications over the Internet. It is mostly familiar to users through its use in secure web browsing, and in particular the padlock icon that appears in web browsers when a secure session is established. However, it can and indeed should also be used for other applications such as e-mail, file transfers, video/audioconferencing, instant messaging and voice-over-IP, as well as Internet services such as DNS and NTP.
## SSL certificate

SSL can only be implemented by websites that have an [SSL certificate](https://www.cloudflare.com/learning/ssl/what-is-an-ssl-certificate/) (technically a "TLS certificate"). An SSL certificate is like an ID card or a badge that proves someone is who they say they are. SSL certificates are stored and displayed on the Web by a website's or application's server. [[OpenSSL]] provides an implementation for those protocols and is often used as the reference implementation for any new feature.

One of the most important pieces of information in an SSL certificate is the website's public key. The **public key** makes encryption and authentication possible. A user's device views the public key and uses it to establish secure encryption keys with the web server. Meanwhile the web server also has a private key that is kept secret; the private key decrypts data encrypted with the public key.

**Certificate authorities** (CA) are responsible for issuing SSL certificates.

## Articles

- [[Shirudo - AI agents shield Linux with eBPF]] — agent-written, signed eBPF shields that block an exploit's code path while the service keeps running.
