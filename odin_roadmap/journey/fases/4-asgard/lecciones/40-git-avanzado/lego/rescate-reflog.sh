#!/usr/bin/env bash
# Lego 40.1 — "Pierde" commits con reset --hard y recupéralos con reflog.
set -euo pipefail

repo="$(mktemp -d)"
cd "$repo"
git init -q -b main
git config user.name "Aprendiz Odin"
git config user.email "aprendiz@odin.local"

for n in 1 2 3; do
  echo "trabajo $n" > "archivo$n.txt"
  git add . && git commit -q -m "feat: trabajo $n"
done
echo "▶ Historial inicial:"; git log --oneline

echo -e "\n💥 git reset --hard HEAD~2  (¡borro los últimos 2 commits!)"
git reset -q --hard HEAD~2
git log --oneline

echo -e "\n🔎 git reflog (Git recuerda todo):"
git reflog -5

perdido="$(git reflog --format='%h %gs' | grep -m1 'trabajo 3' | cut -d' ' -f1)"
echo -e "\n🛟 git switch -c rescate $perdido"
git switch -q -c rescate "$perdido"
git log --oneline
echo -e "\n✅ Recuperado. Repo en: $repo"
