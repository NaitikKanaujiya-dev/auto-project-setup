import os
import sys
import subprocess
import argparse

def create_project(project_name, project_type="python", init_git=False):
    os.makedirs(project_name, exist_ok=True)
    for folder in ["src", "tests", "docs"]:
        os.makedirs(os.path.join(project_name, folder), exist_ok=True)

    # Language-specific starter files
    if project_type == "python":
        main_file = os.path.join(project_name, "src", "main.py")
        content = f'def main():\n    print("Hello from {project_name} (Python)!")\n\nif __name__ == "__main__":\n    main()\n'
        gitignore = "__pycache__/\n*.pyc\n.env\n.venv/\n.DS_Store\n"
    elif project_type == "c":
        main_file = os.path.join(project_name, "src", "main.c")
        content = f'#include <stdio.h>\n\nint main() {{\n    printf("Hello from {project_name} (C)!\\n");\n    return 0;\n}}\n'
        gitignore = "*.o\n*.out\na.out\n.DS_Store\n"
    elif project_type == "web":
        main_file = os.path.join(project_name, "src", "index.html")
        content = f'<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n  <title>{project_name}</title>\n</head>\n<body>\n  <h1>Hello from {project_name}!</h1>\n</body>\n</html>\n'
        gitignore = "node_modules/\n.env\n.DS_Store\n"

    with open(main_file, "w") as f:
        f.write(content)

    with open(os.path.join(project_name, ".gitignore"), "w") as f:
        f.write(gitignore)

    with open(os.path.join(project_name, "README.md"), "w") as f:
        f.write(f"# {project_name}\n\nA {project_type.upper()} project created with Auto Project Setup CLI.\n")

    if init_git:
        try:
            subprocess.run(["git", "init", project_name], check=True, stdout=subprocess.DEVNULL)
            print("Git repository initialized inside project.")
        except Exception as e:
            print(f"Could not initialize Git: {e}")

    print(f"Success! {project_type.upper()} project '{project_name}' is ready.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Auto Project Setup CLI Tool")
    parser.add_argument("name", nargs="?", help="Name of the new project")
    parser.add_argument("--type", choices=["python", "c", "web"], default="python", help="Project template type")
    parser.add_argument("--git", action="store_true", help="Initialize a Git repository automatically")
    args = parser.parse_args()

    project_name = args.name
    if not project_name:
        project_name = input("Enter new project name: ").strip()

    if project_name:
        create_project(project_name, args.type, args.git)
    else:
        print("Error: Project name cannot be empty.")