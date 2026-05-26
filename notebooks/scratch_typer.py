import typer

app = typer.Typer(
    no_args_is_help=True,
)


@app.command()
def greet(name: str = typer.Argument(..., help="Enter the name")):
    typer.echo(f"Hello {name}")


if __name__ == "__main__":
    app()
