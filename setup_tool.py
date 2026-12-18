import os
import sys

def create_project(project_name):
    # Project folder ke andar banne wale folders
    folders = ["src", "tests", "docs"]

    # Main folder banayein
    os.makedirs(project_name, exist_ok=True)

    # Andar ke folders banayein
    for folder in folders:
        os.makedirs(os.path.join(project_name, folder), exist_ok=True)

    # README.md file banayein
    readme_path = os.path.join(project_name, "README.md")
    with open(readme_path, "w") as f:
        f.write(f"# {project_name}\n\nProject created automatically with Auto Project Setup Tool.\n")

    # .gitignore file banayein
    gitignore_path = os.path.join(project_name, ".gitignore")
    with open(gitignore_path, "w") as f:
        f.write("__pycache__/\n*.pyc\n.env\n.DS_Store\n")

    # main.py file banayein
    main_path = os.path.join(project_name, "src", "main.py")
    with open(main_path, "w") as f:
        f.write(f'def main():\n    print("Hello from {project_name}!")\n\nif __name__ == "__main__":\n    main()\n')

    print(f"Success! Project '{project_name}' is ready.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        name = input("Enter new project name: ").strip()
    else:
        name = sys.argv[1].strip()

    if name:
        create_project(name)
    else:
        print("Error: Project name cannot be empty.")