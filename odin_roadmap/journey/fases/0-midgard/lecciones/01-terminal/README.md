# 01 · Terminal Linux

> Midgard · Semana 1 · ⏱️ 60 min

## 🎯 Objetivos

- Navegar el sistema de archivos sin usar el explorador gráfico
- Crear, mover, copiar y borrar archivos y carpetas con seguridad
- Entender los permisos y la idea de "todo es un archivo"
- Combinar comandos con tuberías (`|`) y redirecciones (`>`, `>>`, `2>`)

## 📖 Teoría

### El shell

La **terminal** es la ventana; el **shell** (Bash) es el programa que lee lo que escribes
y lo ejecuta. Todo comando tiene la forma:

```text
comando  -opciones  argumentos
ls       -la        /etc
```

Busca ayuda siempre así: `man ls`, `ls --help` o `tldr ls` (si instalas `tldr`).

### Navegación

| Comando | Qué hace |
|---|---|
| `pwd` | ¿Dónde estoy? |
| `ls -la` | Lista todo, incluidos los ocultos (empiezan con `.`) |
| `cd ruta` / `cd ..` / `cd ~` / `cd -` | Entrar / subir / ir a home / volver al anterior |
| `tree -L 2` | Muestra el árbol de carpetas a 2 niveles |

**Rutas absolutas** empiezan con `/` (`/home/daniel/odin`); las **relativas** parten de
donde estás (`fases/0-midgard`). `.` es "aquí" y `..` es "la carpeta de arriba".

### Archivos

| Comando | Qué hace |
|---|---|
| `mkdir -p a/b/c` | Crea carpetas (incluidas las intermedias) |
| `touch archivo` | Crea un archivo vacío |
| `cp -r origen destino` | Copia (`-r` para carpetas) |
| `mv origen destino` | Mueve o renombra |
| `rm archivo` / `rm -r carpeta` | Borra. **No hay papelera.** Usa `rm -i` si dudas |
| `cat`, `less`, `head -n 5`, `tail -f` | Ver contenido |

### Permisos

```text
-rwxr-x---  1 daniel daniel  ...  script.sh
│└┬┘└┬┘└┬┘
│ │  │  └── otros:   ---  (nada)
│ │  └───── grupo:   r-x  (leer, ejecutar)
│ └──────── dueño:   rwx  (leer, escribir, ejecutar)
└────────── tipo:    - archivo, d carpeta, l enlace
```

En número: r=4, w=2, x=1 → `rwxr-x---` = `750`. Ejemplos: `chmod +x script.sh`,
`chmod 644 notas.txt`. `sudo` ejecuta como administrador: úsalo solo cuando haga falta.

### Tuberías y redirecciones (el superpoder)

Cada programa tiene 3 canales: **stdin** (0, entrada), **stdout** (1, salida),
**stderr** (2, errores).

```bash
ls > lista.txt          # stdout a un archivo (SOBREESCRIBE)
ls >> lista.txt         # stdout al final del archivo (AGREGA)
ls /no-existe 2> err.txt  # stderr a un archivo
comando > todo.log 2>&1 # stdout y stderr al mismo archivo
cat /etc/passwd | grep daniel | cut -d: -f1   # la salida de uno es la entrada del otro
```

Filosofía Unix: **programas pequeños que hacen una cosa bien y se combinan.**

### Buscar

```bash
grep -rn "TODO" .              # texto dentro de archivos (r=recursivo, n=número de línea)
find . -name "*.md" -type f    # archivos por nombre
history | grep apt             # comandos que ya escribiste
```

### Atajos que te ahorran horas

`Tab` autocompleta · `Ctrl+R` busca en el historial · `Ctrl+C` cancela ·
`Ctrl+L` limpia · `!!` repite el último comando (`sudo !!`).

## 🧱 Legos

```bash
bash lego/exploracion.sh     # crea un "sandbox" en /tmp y practica ahí sin riesgo
```

Lee el script antes de correrlo. Luego cambia cosas y vuelve a correrlo.

## 🏋️ Ejercicio incremental

Trabaja dentro de `practica/`.

- 🟢 **Base**
  1. Crea esta estructura con **un solo** comando `mkdir -p`:
     `practica/reino/{asgard,midgard,jotunheim}/logs`
  2. Crea 3 archivos `.log` en `midgard/logs` con `echo "linea" > archivo`.
  3. Con una tubería, cuenta cuántos archivos `.log` hay en todo `reino/`
     (pista: `find` + `wc -l`).
  4. Guarda en `practica/resumen.txt` la salida de `tree practica/reino`.
- 🟡 **Reto** — Con una sola línea, muestra los 5 comandos que más usas:
  `history | awk '{print $2}' | sort | uniq -c | sort -rn | head -5`.
  Explica cada parte en tu DEVLOG.
- 🔴 **Extra** — Con `du -sh ~/* | sort -h`, averigua qué carpeta pesa más en tu home.

## ✅ Checklist "lo domino"

- [x] Navego con `cd`, `ls`, `pwd` sin pensar y distingo rutas absolutas y relativas
- [x] Creo, copio, muevo y borro archivos y carpetas desde la terminal
- [ ] Leo y cambio permisos con `chmod` (letras y números)
- [x] Uso `|`, `>`, `>>` y `2>` y sé qué es stdout y stderr
- [x] Busco con `grep` y `find`

## 🔗 Para profundizar

- [The Linux Command Line (libro gratuito)](https://linuxcommand.org/tlcl.php) — caps. 1–10
- [explainshell.com](https://explainshell.com) — pega un comando y te lo explica
