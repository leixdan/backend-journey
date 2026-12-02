#!/usr/bin/env bash
# Lego 40.2 — git bisect run encuentra automáticamente el commit que introdujo un bug.
# shellcheck disable=SC2016  # escribimos código Bash literal en archivos
set -euo pipefail

repo="$(mktemp -d)"
cd "$repo"
git init -q -b main
git config user.name "Aprendiz Odin"
git config user.email "aprendiz@odin.local"

# La "prueba": calcula el IVA de 100 y espera 16
cat > prueba.sh <<'EOF'
#!/usr/bin/env bash
source ./iva.sh
[[ "$(iva 100)" == "16" ]]
EOF
chmod +x prueba.sh

echo 'iva() { echo $(( $1 * 16 / 100 )); }' > iva.sh
git add . && git commit -q -m "feat: calcula iva"
git tag v1.0.0

for n in $(seq 1 12); do
  echo "# cambio $n" >> notas.txt
  if (( n == 8 )); then
    echo 'iva() { echo $(( $1 * 15 / 100 )); }' > iva.sh    # 🐛 el bug entra aquí
  fi
  git add . && git commit -q -m "chore: cambio $n"
done

echo "▶ $(git rev-list --count v1.0.0..HEAD) commits desde v1.0.0. ¿Cuál rompió el IVA?"
git bisect start HEAD v1.0.0 >/dev/null
git bisect run ./prueba.sh 2>&1 | grep -A5 "is the first bad commit" || true
echo
git bisect reset >/dev/null 2>&1
echo "✅ Repo en: $repo"
