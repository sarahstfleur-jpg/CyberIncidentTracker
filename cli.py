import argparse
import requests
import os
import sys

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000/api"
)


def list_incidents(args):
    response = requests.get(
        f"{API_URL}/incidents", timeout=10
    )
    response.raise_for_status()

    incidents = response.json()

    if not incidents:
        print("No incidents found.")
        return

    print("\nCYBER INCIDENT TRACKER")
    print("=" * 75)

    print(
        f"{'ID':<5}"
        f"{'Title':<35}"
        f"{'Severity':<12}"
        f"{'Status':<15}"
    )

    print("-" * 75)

    for incident in incidents:
        print(
            f"{incident['id']:<5}"
            f"{incident['title'][:32]:<35}"
            f"{incident['severity']:<12}"
            f"{incident['status']:<15}"
        )


def add_incident(args):
    data = {
        "title": args.title,
        "description": args.description,
        "category": args.category,
        "severity": args.severity
    }

    response = requests.post(
        f"{API_URL}/incidents",
        json=data,
        timeout=10
    )
    response.raise_for_status()

    result = response.json()

    print("Incident created successfully.")
    print(f"Incident ID: {result['id']}")


def view_incident(args):
    response = requests.get(
        f"{API_URL}/incidents/{args.id}",
        timeout=10
    )
    response.raise_for_status()

    incident = response.json()

    print("\nINCIDENT DETAILS")
    print("=" * 40)

    for key, value in incident.items():
        print(f"{key.capitalize()}: {value}")


def update_incident(args):
    response = requests.patch(
        f"{API_URL}/incidents/{args.id}",
        json={"status": args.status},
        timeout=10
    )
    response.raise_for_status()

    print(f"Incident {args.id} updated to {args.status}.")


def health_check(args):
    response = requests.get(
        f"{API_URL}/health", timeout=10
    )
    response.raise_for_status()

    print(f"API status: {response.json()['status']}")


def main():
    parser = argparse.ArgumentParser(
        description="CyberIncident Tracker CLI"
    )

    commands = parser.add_subparsers(
        dest="command",
        required=True
    )

    list_parser = commands.add_parser(
        "list", help="List all incidents"
    )
    list_parser.set_defaults(func=list_incidents)

    add_parser = commands.add_parser(
        "add", help="Create a new incident"
    )

    add_parser.add_argument("--title", required=True)
    add_parser.add_argument("--description", required=True)

    add_parser.add_argument(
        "--category",
        required=True,
        choices=[
            "Phishing",
            "Malware",
            "Unauthorized Access",
            "Data Breach",
            "Other"
        ]
    )

    add_parser.add_argument(
        "--severity",
        required=True,
        choices=["Low", "Medium", "High", "Critical"]
    )

    add_parser.set_defaults(func=add_incident)

    view_parser = commands.add_parser(
        "view", help="View incident details"
    )
    view_parser.add_argument("id", type=int)
    view_parser.set_defaults(func=view_incident)

    update_parser = commands.add_parser(
        "update", help="Update incident status"
    )
    update_parser.add_argument("id", type=int)

    update_parser.add_argument(
        "--status",
        required=True,
        choices=["Open", "Investigating", "Resolved"]
    )

    update_parser.set_defaults(func=update_incident)

    health_parser = commands.add_parser(
        "health", help="Check API availability"
    )
    health_parser.set_defaults(func=health_check)

    args = parser.parse_args()

    try:
        args.func(args)

    except requests.exceptions.ConnectionError:
        print("Error: Cannot connect to the API.")
        sys.exit(1)

    except requests.exceptions.HTTPError as error:
        print(f"API error: {error.response.status_code}")
        print(error.response.text)
        sys.exit(1)

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
