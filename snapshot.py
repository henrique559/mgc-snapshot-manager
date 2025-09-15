from utils.create_cli import device_parameter, file_parameter, clean_snapshots
import click

@click.group()
def cli():
    pass

@cli.group()
def snapshot():
    pass

@snapshot.command()
@click.option("--name", "-n", type=click.STRING, help="instance name")
@click.option("--device", "-d", type=click.STRING, default="/dev/vdb", help="storage device name")
@click.option("--file", "-f", type=click.STRING, default="", help="toml file for automation")
@click.pass_context
def create(ctx,name, device, file):
    if not file and not name:
        click.echo(ctx.get_help())
        ctx.exit(2)

    if file:
        try:
            file_parameter(file)
        except FileNotFoundError:
            click.echo(f"{file} does not exist.")
            ctx.exit(-1)
    else:
        device_parameter(name, device)


@snapshot.command()
@click.argument("days", type=click.INT)
def clean(days):
    
    if days < 1:
        print("Retention policy should be more than 1 day")
        exit(1)

    clean_snapshots(days)
    pass

if __name__ == "__main__":
    cli()
