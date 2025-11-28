import os
import ast
import subprocess
import sys
import pkg_resources
import pkgutil

def get_imports(file_path):
    """Extract imported modules from a Python file."""
    with open(file_path, 'r') as file:
        node = ast.parse(file.read(), filename=file_path)
    
    # For 'from module import x'
    imports = {n.module for n in ast.walk(node) if isinstance(n, ast.ImportFrom)}
    
    # For 'import module'
    imports.update({name.name for n in ast.walk(node) if isinstance(n, ast.Import) for name in n.names})
    
    return imports

def install_module(module):
    """Install a module using pip."""
    print(f"Attempting to install module: {module}")
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', module])

def check_and_install_modules(folder_path):
    """Scan a folder for .py files and install missing modules."""
    all_imports = set()
    
    # Scan for .py files
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.py'):
                file_path = os.path.join(root, file)
                imports = get_imports(file_path)
                all_imports.update(imports)

    # Get a list of standard library modules
    std_libs = {name for _, name, _ in pkgutil.iter_modules()}

    # Check for installed packages
    installed_packages = {pkg.key for pkg in pkg_resources.working_set}

    # Install missing packages
    for module in all_imports:
        if module and module not in installed_packages and module not in std_libs:
            try:
                # Handle special case for submodules (e.g., sklearn.pipeline)
                top_level_module = module.split('.')[0]
                install_module(top_level_module)
            except Exception as e:
                print(f"Failed to install {module}: {e}")

if __name__ == "__main__":
    folder_to_scan = input("Enter the folder path to scan for .py files: ").strip()
    
    # Ensure the script runs properly
    if folder_to_scan:
        if os.path.isdir(folder_to_scan):
            check_and_install_modules(folder_to_scan)
        else:
            print("The provided path is not a valid directory.")
    else:
        print("No input provided. Please enter a valid directory.")
