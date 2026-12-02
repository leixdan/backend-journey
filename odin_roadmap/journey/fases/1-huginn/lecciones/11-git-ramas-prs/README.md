# 11 · Git: ramas, merges y Pull Requests

> Huginn · Semana 3 · ⏱️ 60 min · 🌳 Nivel 2 de Git

## 🎯 Objetivos

- Crear, cambiar y borrar ramas
- Entender merge *fast-forward* vs merge commit
- **Resolver conflictos** sin pánico
- Trabajar con GitHub Flow: rama → PR → revisión → merge
- Usar `git stash` y `gh` (la CLI de GitHub)

## 📖 Teoría

### Una rama es solo un puntero

```text
            feat/login
                │
        C ─── D ┘
       /
A ─── B ─── E
            │
           main
```

Una rama es una etiqueta móvil que apunta a un commit. Crearlas es gratis: úsalas para todo.

```bash
git switch -c feat/draupnir-resumen     # crea y cambia
git switch main                         # cambia
git branch                              # lista
git branch -d feat/draupnir-resumen     # borra (ya fusionada)
```

Nombres: `feat/...`, `fix/...`, `docs/...`, `leccion/NN-tema`.

### Merge

- **Fast-forward:** si `main` no avanzó, Git solo mueve el puntero. Historial lineal.
- **Merge commit:** si ambas ramas avanzaron, Git crea un commit con dos padres.

```bash
git switch main
git merge feat/draupnir-resumen
```

### Conflictos (no son errores: son preguntas)

Ocurren cuando dos ramas cambian **las mismas líneas**. Git te pregunta cuál dejar:

```text
<<<<<<< HEAD
TASA_IVA = 0.16
=======
TASA_IVA = 0.08
>>>>>>> feat/frontera
```

Proceso:
1. `git status` → te dice qué archivos están en conflicto.
2. Abre el archivo, decide el contenido final y **borra los marcadores**.
3. `git add archivo` → `git commit` (o `git merge --continue`).
4. ¿Te arrepentiste? `git merge --abort` y vuelves a como estabas.

### GitHub Flow

```text
1. main SIEMPRE funciona y es desplegable
2. git switch -c feat/algo
3. commits pequeños + git push -u origin feat/algo
4. Abres un Pull Request (PR): descripción + checklist
5. Revisión (aunque sea tuya: lee el diff COMPLETO en GitHub)
6. Merge a main y borras la rama
7. git switch main && git pull
```

Con la CLI de GitHub:

```bash
gh auth login
gh pr create --fill          # crea el PR con tus commits
gh pr view --web
gh pr merge --squash --delete-branch
```

### stash: guarda cambios "a medias"

```bash
git stash push -m "wip resumen"    # guarda y limpia el working dir
git switch main                    # haces otra cosa
git switch -                       # vuelves
git stash pop                      # recuperas los cambios
```

## 🧱 Legos

```bash
bash lego/conflicto.sh
```

Crea un repo temporal, provoca un conflicto real y te deja dentro para resolverlo.

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Corre `lego/conflicto.sh` y resuelve el conflicto a mano. Haz commit del merge.
  2. Instala `gh` (`sudo apt install gh`) y autentícate.
  3. En `draupnir`, implementa `resumen` en la rama `feat/draupnir-resumen` y abre un
     PR con la plantilla. Auto-revísate en GitHub y haz *squash merge*.
- 🟡 **Reto** — Provoca un conflicto en tu propio repo: dos ramas que cambien la misma
  línea del README de draupnir. Resuélvelo.
- 🔴 **Extra** — En GitHub, protege la rama `main` (Settings → Branches) para que
  solo acepte cambios vía PR.

## ✅ Checklist "lo domino"

- [ ] Creo, cambio y borro ramas con `switch` y `branch`
- [ ] Explico la diferencia entre fast-forward y merge commit
- [ ] Resuelvo conflictos y sé abortar un merge
- [ ] Sigo GitHub Flow y abro PRs con `gh`
- [ ] Uso `stash` para cambiar de contexto

## 🔗 Para profundizar

- [Pro Git, cap. 3: Ramificaciones](https://git-scm.com/book/es/v2/Ramificaciones-en-Git-%C2%BFQu%C3%A9-es-una-rama%3F)
- [GitHub Flow](https://docs.github.com/es/get-started/using-github/github-flow)
