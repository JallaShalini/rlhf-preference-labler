import sys
import json

def validate_jsonl(filepath):
    try:
        with open(filepath, 'r') as f:
            for line_no, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    print(f"Error on line {line_no}: Invalid JSON")
                    sys.exit(1)
                
                if not isinstance(obj, dict):
                    print(f"Error on line {line_no}: Not a JSON object")
                    sys.exit(1)
                    
                for key in ["prompt", "chosen", "rejected"]:
                    if key not in obj:
                        print(f"Error on line {line_no}: Missing required key '{key}'")
                        sys.exit(1)
                    if not isinstance(obj[key], str):
                        print(f"Error on line {line_no}: Key '{key}' must be a string")
                        sys.exit(1)
                        
        print("Validation successful!")
        sys.exit(0)
    except FileNotFoundError:
        print(f"File not found: {filepath}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_data.py <path_to_jsonl>")
        sys.exit(1)
    
    validate_jsonl(sys.argv[1])
