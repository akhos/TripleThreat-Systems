import json
import os
import sys

# 1. Find the path to the 'project' folder
# This goes up two levels from testIOValidator.py
current_dir = os.path.dirname(os.path.abspath(__file__)) # project/tests
project_root = os.path.dirname(current_dir)             # project/

# 2. Add the root to the search path
sys.path.append(project_root)

# 3. Import using the folder path
from projects.config_manager.validator import Validator
from projects.config_manager.uimanager import UIManager


def validate_and_convert(input_json, output_txt):
    ui = UIManager(input_json, output_txt)
    try:
        # 1. Read the JSON
        data = ui.load_user_file()

        # 2. Validate (Check if required keys exist)
        validator_instance = Validator(data)
        valid = validator_instance.validate()
        if not valid:
            print("❌ Validation failed. Please check the input data.")
            return

        # 3. Output as TXT
        ui.export_conf_for_cpp(validator_instance.return_conf())

    except FileNotFoundError:
        print("❌ Error: The JSON file was not found.")
    except json.JSONDecodeError:
        print("❌ Error: Invalid JSON format.")
    except ValueError as e:
        print(f"❌ Validation Error: {e}")

if __name__ == "__main__":
    validate_and_convert('data.json', 'config.txt')