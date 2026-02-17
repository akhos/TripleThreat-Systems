import json
import os
from projects.config_manager import validator


class UIManager:
    def __init__(self, input_json='data.json', output_txt='config.txt'):
        self.input_json = input_json
        self.output_txt = output_txt

    def load_user_file(self):
        file_name = self.input_json
        if not file_name.endswith('.json'):
            print("Invalid file type. Please provide a .json file.")
            return None

        if not os.path.exists(file_name):
            print("File does not exist.")
            return None

        with open(file_name, 'r') as file:
            try:
                data = json.load(file)
                print("Data loaded successfully.")
                return data
            except json.JSONDecodeError:
                print("Error decoding JSON. Please check the file format.")
                return None

    def export_conf_for_cpp(self, conf):
        # Validation: Check if conf exists AND has the data we need
        if conf and isinstance(conf, dict):
            try:
                with open(self.output_txt, 'w') as file:
                    # Using .get() with a default value of 'N/A' to avoid empty lines
                    file.write(f"{conf.get('port', 'N/A')}\n")
                    file.write(f"{conf.get('name', 'Unknown')}\n")
                print(f"Configuration written to {self.output_txt}.")
            except Exception as e:
                print(f"An error occurred while writing: {e}")
        else:
            print("Failed to write configuration: Input data is empty or invalid.")
