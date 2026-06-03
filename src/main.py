"""
Punto de entrada: ejecuta los ejercicios de prompting desde la raíz del proyecto.
"""
from rich.console import Console
from rich.panel import Panel

from src.prompts.zero_few_shot import run_zero_few_shot

console = Console()


def main():
    console.print(
        Panel.fit(
            "[bold cyan]Técnicas de prompting[/bold cyan]"
        )
    )

    run_zero_few_shot()

    console.print("\n[bold green]Ejecución completada[/bold green]")


if __name__ == "__main__":
    main()
