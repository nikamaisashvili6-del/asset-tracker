import argparse
from rich.console import Console
from rich.table import Table
from rich import box
from database import initialize_database, add_asset, list_assets, search_assets, delete_asset

console = Console()

VALID_STATUSES = ["Active", "Inactive", "Maintenance"]


def print_table(rows):
    """Print a list of assets as a formatted rich table."""
    if not rows:
        console.print("\n[yellow]No assets found.[/yellow]\n")
        return

    table = Table(box=box.ROUNDED, show_header=True, header_style="bold cyan")

    table.add_column("ID",         style="dim",    width=5)
    table.add_column("Hostname",                   width=20)
    table.add_column("IP Address", style="cyan",   width=16)
    table.add_column("Type",                       width=12)
    table.add_column("Status",                     width=14)
    table.add_column("Added",      style="dim",    width=12)

    for row in rows:
        status = row["status"]

        if status == "Active":
            status_display = f"[green]{status}[/green]"
        elif status == "Maintenance":
            status_display = f"[yellow]{status}[/yellow]"
        elif status == "Inactive":
            status_display = f"[red]{status}[/red]"
        else:
            status_display = status

        table.add_row(
            str(row["id"]),
            row["hostname"],
            row["ip_address"],
            row["asset_type"],
            status_display,
            row["added_date"]
        )

    console.print()
    console.print(table)
    console.print()


def main():
    parser = argparse.ArgumentParser(
        prog="inventory",
        description="IT Asset Inventory Manager"
    )

    subparsers = parser.add_subparsers(dest="command")
    subparsers.required = True

    # --- add ---
    add_parser = subparsers.add_parser("add", help="Add a new asset")
    add_parser.add_argument("--hostname", required=True, help="Device hostname e.g. CLINIC-PC-01")
    add_parser.add_argument("--ip",       required=True, help="IP address e.g. 192.168.1.10")
    add_parser.add_argument("--type",     required=True, help="Asset type e.g. Desktop, Switch, Server")
    add_parser.add_argument("--status",   default="Active", help="Status: Active, Inactive, Maintenance (default: Active)")

    # --- list ---
    subparsers.add_parser("list", help="List all assets")

    # --- search ---
    search_parser = subparsers.add_parser("search", help="Search assets by keyword")
    search_parser.add_argument("keyword", help="Search term e.g. clinic, 192.168, Desktop")

    # --- delete ---
    delete_parser = subparsers.add_parser("delete", help="Delete an asset by ID")
    delete_parser.add_argument("id", type=int, help="Asset ID to delete")

    # --- parse and route ---
    args = parser.parse_args()

    if args.command == "add":
        if args.status not in VALID_STATUSES:
            console.print(f"[red]✗ Invalid status '{args.status}'. Choose from: {', '.join(VALID_STATUSES)}[/red]")
            return
        add_asset(args.hostname, args.ip, args.type, args.status)

    elif args.command == "list":
        rows = list_assets()
        print_table(rows)

    elif args.command == "search":
        rows = search_assets(args.keyword)
        print_table(rows)

    elif args.command == "delete":
        delete_asset(args.id)


if __name__ == "__main__":
    initialize_database()
    main()
