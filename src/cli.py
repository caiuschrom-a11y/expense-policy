"""expense-policy CLI."""

from __future__ import annotations

from pathlib import Path

import click
import yaml

from .generate import POLICY_TYPES, generate_policy


@click.group()
def cli() -> None:
    """Corporate-policy generator."""


@cli.command()
def types() -> None:
    """List supported policy types."""
    for k, v in POLICY_TYPES.items():
        click.echo(f"  {k:25s}  {v}")


@cli.command()
@click.option("--type", "policy_type", required=True, type=click.Choice(list(POLICY_TYPES)))
@click.option("--intake", type=click.Path(exists=True, path_type=Path), required=True)
@click.option("--out", type=click.Path(path_type=Path), required=True)
def generate(policy_type: str, intake: Path, out: Path) -> None:
    """Generate a policy from a YAML intake."""
    intake_data = yaml.safe_load(intake.read_text(encoding="utf-8"))
    text = generate_policy(policy_type=policy_type, intake=intake_data)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    click.echo(f"wrote {out}")


if __name__ == "__main__":
    cli()
