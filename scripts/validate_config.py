import yaml
from pathlib import Path
import sys

# Locate configuration file
config_path = Path(__file__).parent.parent / "config" / "project-config.yml"

# Load configuration
try:
    with open(config_path, "r") as file:
        config = yaml.safe_load(file)
except FileNotFoundError:
    print("Config file not found")
    sys.exit(1)
except yaml.YAMLError as error:
    print(f"Invalid YAML configuration: {error}")
    sys.exit(1)

# Initialise error collection
errors = []
environment = None
approved_environments = ["development", "testing", "production"]

# Top-level validation
if isinstance(config, dict):
    print("Configuration structure is valid")
    if "project" in config:
        if isinstance(config["project"], dict):
            if "environment" in config["project"]:
                if isinstance(config["project"]["environment"], str):
                    environment = config["project"]["environment"]
                    
                    if environment in approved_environments:
                        print("environment is approved")
                    else:
                        errors.append("environment is not approved")
                else:
                    errors.append("environment is not a str")
            else:
                errors.append("environment doesnt exist")
        else:
            errors.append("project is not a dict")
    else:
        errors.append("project doesnt exist")

    if "pipeline" in config:
        if isinstance(config["pipeline"], dict):
            print("pipeline config valid")

            if "enabled" in config["pipeline"]:
                if isinstance(config["pipeline"]["enabled"], bool):
                    if config["pipeline"]["enabled"] is True:
                        print("enabled has correct config")
                    else:
                        errors.append("enabled has incorrect config")
                else:
                    errors.append("enabled is not a bool")
            else:
                errors.append("enabled doesnt exist")

            if "fail_on_critical" in config["pipeline"]:
                if isinstance(config["pipeline"]["fail_on_critical"], bool):
                    if config["pipeline"]["fail_on_critical"] is True:
                        print("fail_on_critical has correct config")
                    else:
                        errors.append("fail_on_critical has incorrect config")
                else:
                    errors.append("fail_on_critical is not a bool")
            else:
                errors.append("fail_on_critical doesnt exist")

            if "notifications" in config["pipeline"]:
                if isinstance(config["pipeline"]["notifications"], bool):
                    if environment == "production":
                        if config["pipeline"]["notifications"] is not True:
                            errors.append("Notifications should always be true in production")
                        else:
                            print("notifications has correct config")
                    elif environment in ["development", "testing"]:
                        print("notifications has correct config")
                else:
                    errors.append("notifications is not a bool")
            else:
                errors.append("notifications doesnt exist")
        else:
            errors.append("pipeline is not a dict")
    else:
        errors.append("pipeline doesnt exist")
    if "security_tools" in config:
        if isinstance(config["security_tools"], list):
            print("security_tools is a list")
            allowed_tools = ["Bandit", "Gitleaks", "pip-audit", "Trivy"]
            len_tools= len(config["security_tools"])
            set_tools= len(set(config["security_tools"]))
            if len_tools != set_tools:
                errors.append("Duplicate security tools detected")
            for tools in config["security_tools"]:
                if tools in allowed_tools:
                    print(f"{tools} is approved")
                else:
                 errors.append(f"{tools} is not an approved security tool")
            for tool in allowed_tools:
                if tool not in config["security_tools"]:
                    errors.append(f"Required {tool} doesnt exist ")
        else:
            errors.append("Invalid data type: security_tools")
    else:
        errors.append("Missing config: security_tools")

else:
    errors.append("Configuration must be a dictionary")

if errors:
    print("CONFIG VALIDATION FAILED")
    for i in errors:
        print(i)
    sys.exit(1)
else:
    print("CONFIG VALIDATION PASSED")
    sys.exit(0)
