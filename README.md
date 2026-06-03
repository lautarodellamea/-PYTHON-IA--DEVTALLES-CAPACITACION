# Python IA Aplicada

Ejercicios con la API de OpenAI. Necesitás **Python 3.10+** y una **API key** de [OpenAI](https://platform.openai.com/api-keys).

## 1. Instalar

```bash
cd python_ia_aplicada
python -m venv .venv
```

**Windows (Git Bash / PowerShell):**
```bash
source .venv/Scripts/activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

## 2. Configurar `.env`

Copiá el ejemplo y completá tu clave:

```bash
cp .env.example .env
```

Editá `.env`:

```env
OPEN_API_KEY="tu-clave-aqui"
OPENAI_MODEL="gpt-4o-mini"
MAX_TOKENS=1000
```

No subas `.env` a Git (ya está en `.gitignore`).

## 3. Ejecutar scripts

Con el entorno virtual activado, desde la raíz del proyecto:

| Script | Qué hace |
|--------|----------|
| `py ./src/01_hello_ai.py` | Primera llamada a la API |
| `py ./src/02_hello_languages.py` | Varias consultas / idiomas |
| `py ./src/03_hello_error_managment.py` | Manejo de errores de la API |
| `py ./src/04_chatbot_cli.py` | Chatbot en consola (interactivo) |

En Linux/macOS podés usar `python` en lugar de `py`.

**Chatbot:** escribís en la terminal; para salir: `quit`, `exit`, `salir` o `Ctrl+C`.

## Problemas frecuentes

- **API key inválida:** revisá `OPEN_API_KEY` en `.env`.
- **No encuentra módulos:** activá `.venv` e instalá de nuevo con `pip install -r requirements.txt`.
