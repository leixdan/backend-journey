"""Lego 31 — Configuración validada desde el entorno con pydantic-settings."""

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr, ValidationError, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="BIFROST_", extra="ignore")

    database_url: str = "postgresql+psycopg:///bifrost"
    secret_key: SecretStr
    minutos_token: int = Field(default=30, ge=5, le=1440)
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    entorno: Literal["desarrollo", "pruebas", "produccion"] = "desarrollo"

    @field_validator("secret_key")
    @classmethod
    def clave_larga(cls, v: SecretStr) -> SecretStr:
        if len(v.get_secret_value()) < 32:
            raise ValueError("SECRET_KEY debe tener al menos 32 caracteres")
        return v


@lru_cache
def get_settings() -> Settings:
    """Una sola instancia; en tests puedes limpiar la caché con get_settings.cache_clear()."""
    return Settings()  # type: ignore[call-arg]  (los valores vienen del entorno)


if __name__ == "__main__":
    try:
        s = get_settings()
    except ValidationError as e:
        print("❌ Configuración inválida, la app NO arranca:")
        for err in e.errors():
            print(f"   - {err['loc'][0]}: {err['msg']}")
        raise SystemExit(1) from None

    print("✅ Configuración cargada:")
    print(s)  # observa que secret_key aparece como **********
    print("Longitud de la clave:", len(s.secret_key.get_secret_value()))
