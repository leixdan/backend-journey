#!/usr/bin/env bash
# Lego 03 — Flujo básico de Git en un repo temporal (no toca tu repo real).
set -euo pipefail

repo="$(mktemp -d)"
cd "$repo"
echo "📁 Repo de práctica en: $repo"

git init -q
git config user.name "Aprendiz Odin"
git config user.email "aprendiz@odin.local"

paso() { printf '\n\033[1;36m$ %s\033[0m\n' "$*"; "$@"; }

echo "# Proyecto demo" > README.md
paso git status --short
paso git add README.md
paso git commit -q -m "docs: agrega README inicial"

printf 'def saludar():\n    return "hola"\n' > app.py
paso git add app.py
paso git commit -q -m "feat: agrega función saludar"

echo "Versión 1.0" >> README.md
paso git diff
paso git add README.md
paso git diff --staged
paso git commit -q -m "docs: indica versión en README"

paso git log --oneline --graph
paso git show --stat HEAD

echo -e "\n✅ Explora tú: cd $repo && git log"
