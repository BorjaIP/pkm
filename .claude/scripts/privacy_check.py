#!/usr/bin/env python3
"""Comprueba que nada privado pueda acabar en el sitio público.

No sustituye a revisar lo que se escribe: detecta las fugas mecánicas.
Uso (desde la raíz del repo):

    python3 .claude/scripts/privacy_check.py

Sale con código 1 si encuentra algo. Pensado para lanzarlo antes de publicar
o desde una tarea programada, nunca desde CI (AGENTS.md prohíbe que CI valide
las notas).
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VAULT = ROOT / "pkm"
PRIVATE_DIRS = {"private", "wiki", "medha", "meridian", "templates", ".obsidian"}
# Carpetas que el build no publica; se leen igual para saber qué no debe filtrarse.

PII = {
    "email": re.compile(r"\b[\w.+-]+@[\w-]+\.(?:com|es|org|net|io|dev|edu|gov|co|uk|de|fr|info)\b"),
    "telefono ES": re.compile(r"\b(?:\+34[\s.-]?)?[6-9]\d{8}\b"),
    "NIF/NIE": re.compile(r"\b\d{8}[A-Z]\b|\b[XYZ]\d{7}[A-Z]\b"),
    "IBAN": re.compile(r"\bES\d{22}\b"),
    "tarjeta": re.compile(r"\b(?:\d[ -]?){13,16}\b"),
    "direccion": re.compile(r"\b(Calle|Avenida|Plaza|C/)\s+[A-ZÁÉÍÓÚÑ][\wáéíóúñ]+", re.I),
    "cookie de sesion": re.compile(r"customer_access|customer_code|session_id=|_abck", re.I),
    "ruta privada": re.compile(r"pkm/(?:private|wiki)/|\bprivate/compra\b"),
}

ALLOW = [
    re.compile(r"@(?:example\.(?:com|org)|example)\b", re.I),   # dominios de ejemplo en documentación
]


def is_public(rel: Path) -> bool:
    return not any(part in PRIVATE_DIRS for part in rel.parts)


def main() -> int:
    findings: list[str] = []

    # 1. Nada trackeado en Git dentro de las carpetas privadas.
    try:
        tracked = subprocess.run(
            ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
        ).stdout.splitlines()
        for f in tracked:
            if f.startswith(("pkm/private/", "pkm/wiki/")):
                findings.append(f"tracked-private: {f}")
    except (subprocess.CalledProcessError, FileNotFoundError):
        findings.append("aviso: no se pudo ejecutar git ls-files")

    public, private = [], []
    for f in VAULT.rglob("*.md"):
        rel = f.relative_to(VAULT)
        (public if is_public(rel) else private).append((rel, f))

    # 2. Datos personales o credenciales en notas públicas.
    for rel, f in public:
        try:
            text = f.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for line in text.splitlines():
            if any(a.search(line) for a in ALLOW):
                continue
            for label, rx in PII.items():
                m = rx.search(line)
                if m:
                    findings.append(f"{rel}: {label} -> {m.group(0)[:40]}")

    # 3. Enlaces desde notas públicas que apunten a un fichero privado real.
    private_names = set()
    for rel, _ in private:
        private_names.add(rel.stem.lower())
        private_names.add(str(rel.with_suffix("")).lower())
    public_paths = {str(r.with_suffix("")).lower() for r, _ in public}
    link_rx = re.compile(r"\[\[([^\]|#]+)")
    for rel, f in public:
        text = f.read_text(encoding="utf-8", errors="ignore")
        for target in link_rx.findall(text):
            t = target.strip().lower().removesuffix(".md")
            # A link that names the public path resolves there even when a private file
            # shares the stem: templates/Web.md and notes/Web.md are different notes.
            if t in public_paths:
                continue
            hits_private = t in private_names or t.split("/")[-1] in private_names
            if hits_private:
                findings.append(f"{rel}: enlace a ruta privada -> [[{target}]]")

    print(f"notas publicas: {len(public)} | notas excluidas: {len(private)}")
    print(f"ficheros privados en git: {sum(1 for f in findings if f.startswith('tracked-private'))}")
    if findings:
        print(f"\n{len(findings)} hallazgo(s):")
        for x in findings[:80]:
            print(f"  - {x}")
        return 1
    print("\nsin hallazgos: no hay datos privados en la parte publica")
    return 0


if __name__ == "__main__":
    sys.exit(main())
