# 40 · Git avanzado

> Asgard · Semana 10 · ⏱️ 60 min · 🌳 Nivel 3 de Git

## 🎯 Objetivos

- Usar `rebase` (y saber cuándo NO usarlo)
- Limpiar commits con `commit --amend` y `rebase -i` (squash, reword, fixup)
- Rescatar trabajo "perdido" con `reflog`
- Encontrar el commit que introdujo un bug con `bisect`
- Publicar versiones con tags anotados y GitHub Releases

## 📖 Teoría

### Merge vs rebase

```text
Antes:        A───B───C  main
                   \
                    D───E  feat

merge:        A───B───C───M  main       ← historial real, con commit de merge
                   \     /
                    D───E

rebase:       A───B───C───D'───E'  feat ← reescribe D y E encima de C: historial lineal
```

```bash
git switch feat
git rebase main            # reaplica tus commits encima de main
# si hay conflictos: arreglas → git add → git rebase --continue (o --abort)
git push --force-with-lease   # obligatorio tras reescribir una rama ya publicada
```

**Regla de oro:** nunca hagas rebase de commits que **otros** ya tienen (por ejemplo, `main`).
Rebase sí en *tus* ramas de trabajo, antes de abrir o actualizar un PR.
Usa `--force-with-lease`, nunca `--force` a secas: falla si alguien más empujó a la rama.

### Limpiar antes del PR

```bash
git commit --amend                  # corrige el ÚLTIMO commit (mensaje o archivos)
git rebase -i HEAD~4                # edita los últimos 4:
#   pick   → deja igual          reword → cambia el mensaje
#   squash → une con el anterior fixup  → une y descarta el mensaje
git commit --fixup <hash>           # marca un arreglo para un commit anterior…
git rebase -i --autosquash main     # …y lo funde automáticamente
```

### reflog: la red de seguridad

Git registra **cada** movimiento de HEAD durante ~90 días. ¿Borraste una rama? ¿Hiciste un
`reset --hard` de más?

```bash
git reflog                          # busca el hash de antes del desastre
git switch -c rescate a1b2c3d       # recupéralo en una rama nueva
```

Casi nada en Git se pierde de verdad si alguna vez hiciste commit.

### bisect: búsqueda binaria de bugs

```bash
git bisect start
git bisect bad                      # el commit actual tiene el bug
git bisect good v1.0.0              # esta versión estaba bien
# Git te mueve a commits intermedios; respondes good/bad… o lo automatizas:
git bisect run uv run pytest tests/test_prestamos.py
git bisect reset
```

Con 100 commits, lo encuentras en ~7 pasos.

### Tags y releases

```bash
git tag -a bifrost-v1.1.0 -m "Despliegue en Asgard con CI y rollback"
git push origin bifrost-v1.1.0
gh release create bifrost-v1.1.0 --generate-notes
```

Tags **anotados** (`-a`): tienen autor, fecha y mensaje. Los ligeros son solo un puntero.

## 🧱 Legos

```bash
bash lego/rescate-reflog.sh     # "pierde" commits y los recupera
bash lego/bisect-demo.sh        # encuentra automáticamente el commit que rompió un test
```

## 🏋️ Ejercicio incremental

- 🟢 **Base**
  1. Corre ambos legos y explica en tu DEVLOG cómo funciona cada uno.
  2. En una rama de trabajo con 4+ commits desordenados, usa `rebase -i` para dejar 2 limpios
     y actualiza el PR con `--force-with-lease`.
  3. Crea el tag anotado `bifrost-v1.1.0` y su Release en GitHub con notas generadas.
- 🟡 **Reto** — Activa `git config --global rebase.autoSquash true` y usa el flujo `--fixup`.
- 🔴 **Extra** — Configura la firma de commits con tu llave SSH (`gpg.format ssh`) y logra
  que GitHub los muestre como *Verified*.

## ✅ Checklist "lo domino"

- [ ] Explico merge vs rebase y la regla de oro del rebase
- [ ] Limpio commits con `--amend` y `rebase -i`
- [ ] Recupero trabajo con `reflog`
- [ ] Uso `bisect` (manual y con `run`)
- [ ] Publico versiones con tags anotados y Releases

## 🔗 Para profundizar

- [Pro Git, cap. 7: Herramientas de Git](https://git-scm.com/book/es/v2/Herramientas-de-Git-Revisi%C3%B3n-por-selecci%C3%B3n)
- [Oh Shit, Git!?! (en español)](https://ohshitgit.com/es)
