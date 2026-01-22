import json
import sys

from rich.console import Console


console = Console()


def debug_msg(msg):
    """Console debug message."""
    console.print(f":mag_right: [bold light_slate_grey]Debug:[/] {msg}")


def exit_msg(msg):
    """Console exit message."""
    console.print(f":disappointed: {msg}")
    sys.exit(1)


def fail_msg(msg):
    """Console fail message."""
    console.print(f":red_circle: [bold red]Failed:[/] {msg}")


def info_msg(msg):
    """Console info message."""
    console.print(f":blue_circle: [bold blue]Info:[/] {msg}")


def json_msg(msg):
    """Console JSON message."""
    console.print(json.dumps(str(msg)))


def ok_msg(msg):
    """Console OK message."""
    console.print(f":green_circle: [bold green]Success:[/] {msg}")


def raw_msg(msg):
    """Console raw message."""
    console.print(msg)


def test_msg(*args):
    """Console test message."""
    if len(args) > 1:
        console.print(f":yellow_circle: [yellow]{args[0]}[/]", end=None)
        console.print(args[1:])
    else:
        console.print(f":yellow_circle: [yellow]{args[0]}[/]")


def trace_error():
    """Console trace error."""
    console.print_exception(extra_lines=8, show_locals=True)


def warn_msg(msg):
    """Console warning message."""
    console.print(f":orange_circle: [bold rgb(255,165,0)]Warning:[/] {msg}")
