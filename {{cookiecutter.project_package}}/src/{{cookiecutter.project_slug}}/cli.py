"""{{cookiecutter.project_slug.title()}} CLI."""


from dataclasses import dataclass

import click
from trogon import tui

from {{cookiecutter.project_slug}} import console, database
from {{cookiecutter.project_slug}}.configs import crud as configs_crud
from {{cookiecutter.project_slug}}.configs.commands import configs
from {{cookiecutter.project_slug}}.database import get_dsn


@dataclass()
class RunCmd:
    """Click RunCmd class."""
    config: object = None
    debug: bool = False
    db: object = None


@tui()
@click.group("run")
@click.option(
        "-c",
        "--config",
        default=None,
        envvar="{{cookiecutter.project_slug.upper()}}_CONFIG",
        help="Config name or config id.",
)
@click.option(
        "-d",
        "--debug",
        is_flag=True,
        default=False,
        envvar="{{cookiecutter.project_slug.upper()}}_DEBUG",
        help="Show debug outputs.",
)
@click.pass_context
def run(ctx, config, debug):
    r"""
    {{cookiecutter.project_slug.title()}} - python cli template.

    \b
    To manage configs, use `{{cookiecutter.project_slug}} configs`
    \b
    Env vars:
    {{cookiecutter.project_slug.upper()}}_CONFIG - config name or database id
    {{cookiecutter.project_slug.upper()}}_DEBUG  - enable debugging
    """
    if debug:
        console.debug_msg(
            f"""
            {{cookiecutter.project_slug.upper()}}_CONFIG = {config}
            """
        )
    data_dsn = get_dsn(debug, "configs")
    db = next(database.get_db(debug, data_dsn))

    if isinstance(config, int):
        config_ = configs_crud.get_config(db, config)
    elif isinstance(config, str):
        config_ = configs_crud.get_config_by_name(db, config)
    else:
        config_ = None

    ctx.obj = RunCmd(config_, debug, db)


# Uncomment to debug context object
#    if debug:
#        import pprint
#        pprint.pp(ctx.__dict__)


run.add_command(configs)


if __name__ == "__main__":
    run(auto_envvar_prefix="{{cookiecutter.project_slug.upper()}}")
