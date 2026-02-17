class Monitor:
    def __init__(self, log_file: str):
        self.log_file = log_file

    def get_new_metrics(self):
        """Only responsible for fetching raw strings from the C++ log."""
        with open (self.log_file, 'r') as file:
            lines = file.readlines()
        return lines[-1] if lines else ""  # Return the last line or an empty string if the file is empty

class Parser:
    def __init__(self):
        self.spike_count = 0

    def analyze(self, raw_data: str) -> dict:
        """Only responsible for turning strings into math/logic."""
        import re

class Parser:
    def parse_line(self, line: str):
        # Look for the pattern [EVENT:TYPE]
        match = re.search(r"\[EVENT:(.*?)\]", line)
        if match:
            event_type = match.group(1)
            return {"type": event_type, "is_spike": event_type == "COPY"}
        return None

class Presenter:
    def refresh(self, stats: dict):
        if not stats: return
        
        # Simple but clear UI
        print("\n" + "="*30)
        print(f"SYSTEM MONITORING")
        print("="*30)
        
        if stats["is_spike"]:
            print("⚠️  ALERT: UNNECESSARY COPY DETECTED!")
        else:
            print(f"Status: Normal | Event: {stats['type']}")