import pathlib

import sqlalchemy.orm as sa_orm
from sqlalchemy.exc import IntegrityError
from sqlmodel import SQLModel, create_engine
from {{cookiecutter.project_slug}} import console


def add_record(
    db,
    record,
    debug: bool=False,
):
    """Database add record."""
    if debug:
        console.debug_msg(f"add_record: {record}")

    try:
        db.add(record)
        db.commit()
        db.refresh(record)
        console.ok_msg("record added")
    except IntegrityError as exc:
        db.rollback()
        console.warn_msg(f"rolled back - {exc}")
    return record


def build_engine(dsn, **kwargs):
    """Database build engine."""
    engine = create_engine(
        dsn,
        connect_args={"check_same_thread": False},
        **kwargs,
    )
    return engine


def build_session(engine):
    """Database build session."""
    Session = sa_orm.sessionmaker(
        bind=engine,
        autocommit=False,
        autoflush=False,
        expire_on_commit=False,
    )
    return Session


def commit(db):
    """Database commit."""
    try:
        db.commit()
        console.ok_msg("record deleted")
    except Exception as exc:
        db.rollback()
        console.warn_msg(f"rolled back - db exception: {exc}")


def create_db(debug, dsn):
    """Database create."""
    db = next(get_db(debug, dsn))
    SQLModel.metadata.create_all(bind=db.bind)


def delete_record(
    db,
    record,
    debug: bool=False,
):
    """Database delete record."""
    if debug:
        console.debug_msg(f"delete_record: {record}")

    try:
        db.delete(record)
        db.commit()
        console.ok_msg("record deleted")
    except Exception as exc:
        db.rollback()
        console.warn_msg(f"rolled back - db exception: {exc}")


def get_db(debug, dsn):
    """Database get session."""
    engine = build_engine(dsn, echo=debug, future=True)
    session = build_session(engine)
    db = session()
    try:
        yield db
    finally:
        db.close()


def get_dsn(debug, db_name):
    """Database get DSN."""
    db_dir = f"{Path.cwd()}/db"
    database = f"{db_dir}/{db_name}.db"
    dsn = f"sqlite:///{database}"
    if not pathlib.Path(database).exists():
        create_db(debug, dsn)
    return dsn


def update_record(
    db,
    record,
    debug: bool=False,
):
    """Database update record."""
    if debug:
        console.debug_msg(f"update_record: {record}")

    try:
        db.add(record)
        db.commit()
        db.refresh(record)
        console.ok_msg("record updated")
    except Exception as exc:
        db.rollback()
        console.warn_msg(f"rolled back - db exception: {exc}")
    return record
