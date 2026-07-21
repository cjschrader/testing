import subprocess
import sys
from pathlib import Path

def convert_to_marimo(input_ipynb: str, output_py: str = None):
    """Converts a Jupyter Notebook to a marimo Python file."""
    input_path = Path(input_ipynb)
    
    if not input_path.exists():
        print(f"Error: {input_ipynb} does not exist.")
        sys.exit(1)
        
    # If no output path is provided, replace .ipynb extension with .py
    if output_py is None:
        output_path = input_path.with_suffix(".py")
    else:
        output_path = Path(output_py)

    print(f"Converting '{input_path}' to '{output_path}'...")

    # Execute the marimo CLI convert command
    # Using 'uvx marimo' ensures it runs without needing manual installation
    command = ["uvx", "marimo", "convert", str(input_path), "-o", str(output_path)]
    
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        print("Conversion successful!")
        print(result.stdout)
        return str(output_path)
    except subprocess.CalledProcessError as e:
        print("Conversion failed.")
        print("Error details:", e.stderr)

def launch_as_app(output_py: str):
    """Automatically serves the cleaned marimo script as a web application."""
    print(f"\nLaunching web server for {output_py}...")
    try:
        # Spins up 'marimo run' automatically
        subprocess.run(["uvx", "marimo", "run", output_py], check=True)
    except KeyboardInterrupt:
        print("\nWeb app server stopped successfully.")
        
if __name__ == "__main__":
    # Check if the user forgot to provide a filename
    if len(sys.argv) < 2:
        print("Usage: python jupyter-to-marimo.py <notebook_name.ipynb>")
        sys.exit(1)
    # Get the filename from the command line argument
    notebook_to_convert = sys.argv[1]
    # Automatically add .ipynb if you forget to type it
    if not notebook_to_convert.endswith(".ipynb"):
        notebook_to_convert += ".ipynb"
    target_output = convert_to_marimo(notebook_to_convert)
    launch_as_app(target_output)