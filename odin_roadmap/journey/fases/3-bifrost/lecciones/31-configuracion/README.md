# 31 · Configuración y secretos

> Bifröst · Semana 8 · ⏱️ 45 min

## 🎯 Objetivos

- Aplicar el principio *12-factor*: la configuración vive en el entorno
- Leer y validar la configuración con `pydantic-settings`
- Manejar `.env` y `.env.example` sin filtrar secretos a Git
- Saber qué hacer si un secreto se filtra

## 📖 Teoría

### ¿Qué es configuración?

Todo lo que **cambia entre entornos** (tu laptop, los tests, tu servidor): URL de la base,
`SECRET_KEY`, nivel de log, orígenes CORS. El código es el mismo en todos lados; la
configuración no. Por eso va en **variables de entorno**, no en el código.

### pydantic-settings

```python
from pydantic import Field, PostgresDsn, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="BIFROST_")

    database_url: str
    secret_key: SecretStr                         # no se imprime por accidente
    minutos_token: int = Field(default=30, ge=5, le=1440)
    log_level: str = "INFO"

settings = Settings()                             # falla AL ARRANCAR si falta algo
```

- Valida tipos y rangos: si `BIFROST_MINUTOS_TOKEN=abc`, la app **no arranca**. Mejor
  fallar al inicio que a las 3 a. m.
- `SecretStr` se muestra como `**********`; usa `.get_secret_value()` donde de verdad lo necesites.
- Prioridad: variables de entorno reales > archivo `.env` > valores por defecto.

### .env y .env.example

```text
.env           ← tus valores reales. En .gitignore. NUNCA a Git.
.env.example   ← mismas claves con valores de ejemplo y comentarios. SÍ va a Git.
```

### Si filtraste un secreto en Git

1. **Rótalo de inmediato** (genera uno nuevo). Asume que ya lo vieron: los bots escanean GitHub en minutos.
2. Bórralo del historial no basta (puede haber clones y cachés), pero hazlo también si el repo es tuyo.
3. Prevención: hook `detect-private-key` de pre-commit (ya lo tienes desde la lección 12) y
   escaneo con herramientas como `gitleaks`.

## 🧱 Legos

```bash
cd lego
cp .env.example .env
uv run --with pydantic-settings python settings.py
BIFROST_MINUTOS_TOKEN=abc uv run --with pydantic-settings python settings.py   # falla al arrancar
```

## 🏋️ Ejercicio incremental — Hito 3

- 🟢 **Base**
  1. `bifrost/config.py` con `Settings` y prefijo `BIFROST_`; reemplaza **todas** las
     constantes de configuración del proyecto.
  2. `.env.example` documentado; `.env` en `.gitignore`.
  3. Los tests usan su propia configuración (`TEST_DATABASE_URL`).
  4. Busca secretos en tu historial: `git log -p | grep -i "secret\|password"`.
- 🟡 **Reto** — Si la `SECRET_KEY` tiene menos de 32 caracteres, la app no arranca (validador).
- 🔴 **Extra** — Instala `gitleaks` y agrégalo a tu pre-commit.

## ✅ Checklist "lo domino"

- [ ] Explico por qué la configuración va en el entorno (12-factor)
- [ ] Uso `pydantic-settings` con validación y `SecretStr`
- [ ] Mantengo `.env.example` y nunca subo `.env`
- [ ] Sé qué hacer si filtro un secreto

## 🔗 Para profundizar

- [The Twelve-Factor App: Config](https://12factor.net/es/config)
- [FastAPI: Settings](https://fastapi.tiangolo.com/es/advanced/settings/)
