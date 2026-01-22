from {{cookiecutter.project_slug}} import database, models
from {{cookiecutter.project_slug}}.configs import console


def add_config(db, debug, config_data):
    """Add configuration."""
    db_config = models.Config(
        name=config_data["name"],
        value=config_data["value"],
    )
    database.add_record(db, db_config, debug)


def get_config(db, config_id: int):
    """Get configuration by id."""
    return db.query(models.Config).filter(models.Config.id == config_id).first()


def get_config_by_match(db, name: str):
    """Get configuration by match."""
    return db.query(models.Config).filter(models.Config.name.contains(name)).first()


def get_config_by_name(db, name: str):
    """Get configuration by name."""
    return db.query(models.Config).filter(models.Config.name == name).first()


def get_configs(db, skip: int = 0, limit: int = 100):
    """Get all configurations."""
    return db.query(models.Config).offset(skip).limit(limit).all()


def get_configs_by_match(db, name: str):
    """Get all configurations by match."""
    return db.query(models.Config).filter(models.Config.name.contains(name)).all()


def update_config(db, debug, config_id, config_data):
    """Update configuration."""
    config = get_config(db, config_id)
    if debug:
        console.debug_msg(f"update_config: {config}")
    if config:
        config.name = config_data["name"]
        config.value = config_data["value"]
        database.update_record(db, config, debug)
    else:
        console.exit_msg("Config not found")


def delete_config(db, debug, config_id):
    """Delete configuration."""
    config = get_config(db, config_id)
    if debug:
        console.debug_msg(f"delete config: {config}")
    if config:
        database.delete_record(db, config, debug)
    else:
        console.exit_msg("Config not found")
