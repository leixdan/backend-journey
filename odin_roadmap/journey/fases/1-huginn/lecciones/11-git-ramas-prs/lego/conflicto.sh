#!/usr/bin/env bash
# Lego 11 — Provoca un conflicto de merge real en un repo temporal.
set -euo pipefail

repo="$(mktemp -d)"
cd "$repo"
git init -q -b main
git config user.name "Aprendiz Odin"
git config user.email "aprendiz@odin.local"

printf 'TASA_IVA = 0.16\nMONEDA = "MXN"\n' > config.py
git add config.py
git commit -q -m "feat: agrega configuración inicial"

# Rama A: cambia la tasa
git switch -q -c feat/frontera
sed -i 's/0.16/0.08/' config.py
git commit -q -am "feat: usa tasa de frontera"

# main también cambia LA MISMA línea
git switch -q main
sed -i 's/0.16/0.15/' config.py
git commit -q -am "fix: ajusta tasa"

echo "📁 Repo en: $repo"
echo "→ Intentando merge de feat/frontera en main…"
git merge feat/frontera || true

echo
git status --short
echo
echo "─── config.py ───"
cat config.py
echo "─────────────────"
cat <<EOF

🧩 Tu turno:
  cd $repo
  1. Edita config.py: deja el valor correcto y borra <<<<<<<, ======= y >>>>>>>
  2. git add config.py
  3. git commit --no-edit
  4. git log --oneline --graph --all
EOF
