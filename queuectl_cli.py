import click
from . import job_database, job_worker

@click.group()
def cli():
    """QueueCTL - Background Job Queue CLI"""
    pass

@cli.command()
@click.argument("command")
def enqueue(command):
    """Add a new job"""
    job_database.add_job(command)
    click.echo(f"Job added: {command}")

@cli.command("list")
def list_jobs():
    """List all jobs"""
    jobs = job_database.get_all_jobs()
    if not jobs:
        click.echo("No jobs found.")
    else:
        click.echo("All jobs:")
        for j in jobs:
            click.echo(f"ID: {j[0]} | CMD: {j[1]} | STATUS: {j[2]} | RETRIES: {j[3]}")

@cli.command()
def initdb():
    """Initialize database"""
    job_database.init_db()
    click.echo("Database initialized successfully.")

@cli.command("worker-start")
@click.option("--once", is_flag=True, help="Run only one job then exit")
def start_worker(once):
    """Start a worker to process jobs"""
    job_worker.start_worker(run_once=once)

if __name__ == "__main__":
    cli()
