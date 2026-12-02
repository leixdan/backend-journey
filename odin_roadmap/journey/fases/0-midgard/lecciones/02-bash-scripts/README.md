# 02 · Bash I: scripts robustos

> Midgard · Semana 1 · ⏱️ 60 min · 🐚 Ya hiciste scripts para actualizar tus equipos: hoy los vuelves profesionales.

## 🎯 Objetivos

- Escribir scripts con variables, condicionales, bucles y funciones
- Recibir argumentos y devolver códigos de salida correctos
- Usar el "modo estricto" `set -euo pipefail` y entender por qué
- Revisar tus scripts con `shellcheck` antes de usarlos

## 📖 Teoría

### Anatomía de un script profesional

```bash
#!/usr/bin/env bash          # shebang: con qué intérprete se ejecuta
# nombre.sh — qué hace, en una línea
# Uso: nombre.sh <arg>
set -euo pipefail            # modo estricto (ver abajo)

main() {
  ...
}

main "$@"                    # pasa todos los argumentos a main
```

### Modo estricto

| Opción | Efecto | Sin ella… |
|---|---|---|
| `-e` | Sale al primer comando que falle | El script sigue como si nada tras un error |
| `-u` | Error si usas una variable no definida | `rm -rf "$DIR/"` con `DIR` vacío → `rm -rf /` 😱 |
| `-o pipefail` | Una tubería falla si falla cualquier parte | `comando_roto \| sort` "funciona" |

### Variables y comillas

```bash
nombre="Odin"                # SIN espacios alrededor del =
echo "Hola, $nombre"         # comillas dobles: expanden variables
echo 'Hola, $nombre'         # comillas simples: literal
fecha="$(date +%F)"          # sustitución de comandos
readonly VERSION="1.0"       # constante
```

**Regla:** pon siempre las variables entre comillas dobles: `"$archivo"`. Sin comillas,
un nombre con espacios se parte en dos argumentos.

### Argumentos

`$0` nombre del script · `$1`, `$2`… argumentos · `$#` cuántos hay ·
`"$@"` todos (respetando espacios) · `${1:-defecto}` valor por defecto.

### Condicionales

```bash
if [[ -f "$archivo" ]]; then        # -f archivo existe, -d carpeta, -z texto vacío
  echo "existe"
elif [[ "$modo" == "rapido" ]]; then
  echo "modo rápido"
else
  echo "nada"
fi

if (( edad >= 18 )); then echo "mayor"; fi     # aritmética con (( ))

if command -v docker &>/dev/null; then echo "docker instalado"; fi  # ¿existe el comando?
```

### Bucles

```bash
for servidor in web db cache; do echo "$servidor"; done
for archivo in *.log; do wc -l "$archivo"; done
for i in {1..5}; do echo "$i"; done
while read -r linea; do echo ">> $linea"; done < archivo.txt
```

### Funciones y códigos de salida

```bash
es_root() {
  [[ "$EUID" -eq 0 ]]       # el código de salida de la función = el del último comando
}

if ! es_root; then
  echo "Ejecuta con sudo" >&2   # los errores van a stderr
  exit 1                        # 0 = éxito, cualquier otro = error
fi
```

Usa `local` para variables dentro de funciones. `$?` es el código del último comando.

### `case` para opciones

```bash
case "${1:-}" in
  -h|--help) mostrar_ayuda ;;
  -n|--dry-run) DRY_RUN=1 ;;
  "") ;;                          # sin argumentos
  *) echo "Opción desconocida: $1" >&2; exit 2 ;;
esac
```

### shellcheck: tu revisor automático

```bash
shellcheck mi-script.sh
```

Detecta comillas faltantes, variables sin usar y errores comunes. **Ningún script entra
al repo sin pasar shellcheck.**

## 🧱 Legos

```bash
bash lego/01-variables.sh Daniel
bash lego/02-condicionales.sh /etc/hostname
bash lego/03-bucles.sh
bash lego/04-plantilla-robusta.sh --help
shellcheck lego/*.sh
```

`04-plantilla-robusta.sh` es **tu plantilla base**: cópiala cada vez que empieces un script.

## 🏋️ Ejercicio incremental

Profesionaliza tu script de actualización. Crea `practica/actualizar.sh` partiendo de la plantilla.

- 🟢 **Base**
  1. Modo estricto, función `main` y mensajes con funciones `info`/`error`.
  2. Verifica que se ejecute con privilegios (`EUID`) o usa `sudo` dentro.
  3. Ejecuta `apt-get update` y `apt-get upgrade -y`.
  4. Guarda un log con fecha en `~/logs/actualizar-AAAA-MM-DD.log` (crea la carpeta si no existe).
  5. Pasa `shellcheck` sin advertencias.
- 🟡 **Reto**
  - Opción `--dry-run` que solo muestre qué haría (`apt-get -s upgrade`).
  - Al final, si existe `/var/run/reboot-required`, avisa que hay que reiniciar.
- 🔴 **Extra**
  - Acepta una lista de hosts y actualiza cada uno por SSH:
    `./actualizar.sh lab-server laptop`. (Lo retomarás en Asgard.)

## ✅ Checklist "lo domino"

- [ ] Escribo scripts con shebang, `set -euo pipefail` y función `main`
- [ ] Uso variables con comillas, argumentos y valores por defecto
- [ ] Escribo `if`, `for`, `while` y `case` sin buscar la sintaxis
- [ ] Mis funciones devuelven códigos de salida y los errores van a stderr
- [ ] Paso mis scripts por `shellcheck`

## 🔗 Para profundizar

- [Bash Guide (Greg's Wiki)](https://mywiki.wooledge.org/BashGuide)
- [Errores comunes de Bash (BashPitfalls)](https://mywiki.wooledge.org/BashPitfalls)
- [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html)
