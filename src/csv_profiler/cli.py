import typer
from pathlib import Path
from csv_profiler.io import read_csv_rows
from csv_profiler.render import write_markdown
from csv_profiler.render import write_json
from csv_profiler.profile import basic_profile


app = typer.Typer()


@app.command("this function take input_path , out_dir and report_name ")
def profile(
    input_path: Path = typer.Argument(..., help="Input CSV file"),
    out_dir: Path = typer.Option(Path("outputs"), "--out-dir", help="Output folder"),
    report_name: str = typer.Option("report", "--report-name", help="Base name for outputs"),):
    
    #typer.echo("the input file is "+input_path)
    #typer.echo("the output folder is "+out_dir)
    #typer.echo("the report name is "+report_name)

    rows = read_csv_rows(input_path)
    report = basic_profile(rows)
    write_markdown(report, f"{out_dir}/report.md")
    write_json(report, f"{out_dir}/report.json")
    print("The CLI commadn has been done.")
    


if __name__ == "__main__":
    app()