# cool_calculator_final.py

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import track
import time

console = Console()
history = []

# لوگوی ASCII
logo = r"""
 _   _                     _  ___  ___      _         _ _ 
| \ | |                   (_) |  \/  |     | |       | (_)
|  \| | __ _ ______ _ _ __ _  | .  . | __ _| |__   __| |_ 
| . ` |/ _` |_  / _` | '__| | | |\/| |/ _` | '_ \ / _` | |
| |\  | (_| |/ / (_| | |  | | | |  | | (_| | | | | (_| | |
\_| \_/\__,_/___\__,_|_|  |_| \_|  |_/\__,_|_| |_|\__,_|_|
"""
console.print(Panel(logo, title="[bold magenta]Cool Calculator[/bold magenta]", expand=False))

while True:
    try:
        console.rule("[bold blue]Step 1[/bold blue]")
        console.print(Panel("🔹 [cyan]Enter first number[/cyan]", expand=False))
        num1 = float(console.input("[bold green]> [/bold green]"))

        console.rule("[bold blue]Step 2[/bold blue]")
        console.print(Panel("➕ [yellow]Enter operator (+, -, *, /)[/yellow]", expand=False))
        operator = console.input("[bold green]> [/bold green]")

        console.rule("[bold blue]Step 3[/bold blue]")
        console.print(Panel("🔹 [cyan]Enter second number[/cyan]", expand=False))
        num2 = float(console.input("[bold green]> [/bold green]"))

        # Spinner هنگام محاسبه
        for step in track(range(20), description="Calculating..."):
            time.sleep(0.05)

        # انجام عملیات
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                console.print("[red]❌ Error: Division by zero![/red]")
                continue
        else:
            console.print("[red]❌ Invalid operator[/red]")
            continue

        # ذخیره تاریخچه
        history.append(f"{num1} {operator} {num2} = {result}")

        # نمایش نتیجه
        console.print(Panel(f"[green]✅ Result: {result}[/green]", expand=False))

        # نمایش تاریخچه
        table = Table(title="Calculation History")
        table.add_column("No", justify="right")
        table.add_column("Operation", justify="left")
        table.add_column("Result", justify="right")
        for i, entry in enumerate(history, 1):
            op, res = entry.split("=")
            table.add_row(str(i), op.strip(), res.strip())
        console.print(table)

        # ادامه یا خروج
        cont = console.input("[bold blue]Do you want to calculate again? (y/n): [/bold blue]")
        if cont.lower() != "y":
            console.print("[bold magenta]Thanks for using Cool Calculator![/bold magenta]")
            break

    except ValueError:
        console.print("[red]❌ Invalid input! Please enter a number.[/red]")

        
