# Python IA Aplicada

Ejercicios con la API de OpenAI. Necesitás **Python 3.10+** y una **API key** de [OpenAI](https://platform.openai.com/api-keys).

## 1. Instalar

```bash
cd PYTHON-IA--DEVTALLES-CAPACITACION   # carpeta del repo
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

## 3. Ejecutar `main` (punto de entrada)

`src/main.py` agrupa los ejercicios de prompting que usan el paquete `src` (por ejemplo, zero-shot vs few-shot).

### Requisitos

1. Entorno virtual activado (paso 1).
2. `.env` configurado (paso 2).
3. Terminal ubicada en la **raíz del proyecto** (donde están `README.md`, `.env` y la carpeta `src/`).

### Comando

**Linux / macOS:**

```bash
cd /ruta/a/PYTHON-IA--DEVTALLES-CAPACITACION
source .venv/bin/activate
python -m src.main
```

**Windows (Git Bash / PowerShell):**

```bash
cd C:\ruta\a\PYTHON-IA--DEVTALLES-CAPACITACION
source .venv/Scripts/activate
python -m src.main
```

En Windows también podés usar `py -m src.main` si tenés el launcher `py`.

### Qué deberías ver

1. Un panel con el título **Técnicas de prompting**.
2. Una comparación en tabla: respuesta **zero-shot** vs **few-shot** para clasificar un email.
3. El mensaje **Ejecución completada**.

### Importante: cómo NO ejecutarlo

| Comando | Resultado |
|---------|-----------|
| `python -m src.main` (desde la raíz) | Correcto |
| `python src/main.py` | Error: `No module named 'src'` |
| Ejecutar desde `src/` sin `-m` | Error de imports |

El flag `-m` le dice a Python que trate `src` como paquete y pone la raíz del proyecto en el path. Por eso los imports `from src.helpers...` funcionan.

## 4. Otros scripts (sin `main`)

Con el entorno virtual activado, desde la raíz del proyecto:

| Script | Qué hace |
|--------|----------|
| `python ./src/01_hello_ai.py` | Primera llamada a la API |
| `python ./src/02_hello_languages.py` | Varias consultas / idiomas |
| `python ./src/03_hello_error_managment.py` | Manejo de errores de la API |
| `python ./src/04_chatbot_cli.py` | Chatbot en consola (interactivo) |
| `python ./src/prompts/01_prompts_roles.py` | Roles en prompts (system, user, assistant) |
| `python ./src/prompts/02_system_prompt_professional.py` | System prompt amateur vs profesional |

En Linux/macOS usá `python`; en Windows podés usar `py` en lugar de `python`.

**Chatbot:** escribís en la terminal; para salir: `quit`, `exit`, `salir` o `Ctrl+C`.

## Problemas frecuentes

- **API key inválida:** revisá `OPEN_API_KEY` en `.env`.
- **`No module named 'src'`:** ejecutá `python -m src.main` desde la raíz, no `python src/main.py`.
- **No encuentra módulos (`openai`, `rich`, etc.):** activá `.venv` e instalá de nuevo con `pip install -r requirements.txt`.
