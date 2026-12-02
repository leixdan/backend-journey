#!/usr/bin/env bash
# Lego 01 — Exploración segura en un directorio temporal.
# Todo ocurre en /tmp, así que no puedes romper nada importante.
set -euo pipefail

sandbox="$(mktemp -d)"
echo "📁 Sandbox creado en: $sandbox"
cd "$sandbox"

echo -e "\n--- Crear estructura ---"
mkdir -p proyecto/{src,tests,docs}
touch proyecto/src/app.py proyecto/tests/test_app.py
echo "# Mi proyecto" > proyecto/docs/README.md
ls -R proyecto

echo -e "\n--- Redirecciones ---"
echo "primera línea" > bitacora.txt     # crea/sobrescribe
echo "segunda línea" >> bitacora.txt    # agrega
cat bitacora.txt
ls /no/existe 2> errores.txt || true    # el error va al archivo, no a la pantalla
echo "Contenido de errores.txt: $(cat errores.txt)"

echo -e "\n--- Tuberías ---"
printf "manzana\npera\nmanzana\nuva\npera\nmanzana\n" > frutas.txt
echo "Frutas únicas con conteo:"
sort frutas.txt | uniq -c | sort -rn

echo -e "\n--- Permisos ---"
echo 'echo "¡Hola desde un script!"' > saluda.sh
ls -l saluda.sh
chmod +x saluda.sh
ls -l saluda.sh
./saluda.sh

echo -e "\n--- Buscar ---"
grep -rn "Mi proyecto" .
find . -name "*.py" -type f

echo -e "\n✅ Explora tú mismo: cd $sandbox"
