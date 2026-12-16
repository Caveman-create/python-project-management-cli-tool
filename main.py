import argparse
from tabulate import tabulate
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data

def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("add-user", help="Add a user"); p.add_argument("--name", required=True); p.add_argument("--email", default="")
    p = sub.add_parser("list-users", help="List users")
    p = sub.add_parser("add-project", help="Add a project"); p.add_argument("--user", required=True); p.add_argument("--title", required=True); p.add_argument("--description", default=""); p.add_argument("--due-date", default="")
    p = sub.add_parser("list-projects", help="List projects"); p.add_argument("--user", default="")
    p = sub.add_parser("add-task", help="Add a task"); p.add_argument("--project", required=True); p.add_argument("--title", required=True); p.add_argument("--assigned-to", default="")
    p = sub.add_parser("list-tasks", help="List tasks"); p.add_argument("--project", default="")
    p = sub.add_parser("complete-task", help="Complete a task"); p.add_argument("--title", required=True)

    args = parser.parse_args()
    if not args.command:
        parser.print_help(); return

    data = load_data()

    if args.command == "add-user":
        u = User(args.name, args.email); data["users"].append(u.to_dict()); save_data(data); print(f"User added: {u}")
    elif args.command == "list-users":
        print(tabulate([[u["id"], u["name"], u["email"]] for u in data["users"]], headers=["ID","Name","Email"]) or "No users")
    elif args.command == "add-project":
        pr = Project(args.title, args.description, args.due_date, args.user); data["projects"].append(pr.to_dict()); save_data(data); print(f"Project added: {pr}")
    elif args.command == "list-projects":
        rows = [p for p in data["projects"] if not args.user or p["owner"]==args.user]
        print(tabulate([[p["id"], p["title"], p["owner"], p["due_date"]] for p in rows], headers=["ID","Title","Owner","Due"]))
    elif args.command == "add-task":
        t = Task(args.title, args.project, args.assigned_to); data["tasks"].append(t.to_dict()); save_data(data); print(f"Task added: {t}")
    elif args.command == "list-tasks":
        rows = [t for t in data["tasks"] if not args.project or t["project"]==args.project]
        print(tabulate([[t["id"], t["title"], t["project"], t["assigned_to"], t["status"]] for t in rows], headers=["ID","Title","Project","Assigned","Status"]))
    elif args.command == "complete-task":
        for t in data["tasks"]:
            if t["title"]==args.title: t["status"]="complete"
        save_data(data); print(f"Task completed: {args.title}")

if __name__ == "__main__":
    main()
