import yaml
from pathlib import Path
import sys

config_path = Path(__file__).parent.parent / "config" / "project-config.yml"

with open(config_path, "r") as file:
   config=yaml.safe_load(file)


print(config)
print(type(config))
print(type(config["security_tools"]))

print(config_path.exists())
print(config_path)



if isinstance (config["pipeline"], dict):
    print("Pipeline structure is valid"  )
    if "enabled" in config["pipeline"]:
      print("enabled exist in the dict")
      if isinstance(config["pipeline"]["enabled"], bool):
         print("it is a boolean value")
         if config["pipeline"]["enabled"] is True:
            print("enabled has correct config")
         else:
            print("enabled doesnt have the correct config")
      else:
         print("it is not a boolean value")
    else:
      print("enabled doesnt exist in the dict")
else:
    print("Pipeline structure is invalid")

print("PIPELINE VALUE:", config["pipeline"])
print("PIPELINE TYPE:", type(config["pipeline"]))



errors=[]

if not isinstance(config["pipeline"]["enabled"], bool):
   errors.append("- enabled should be a boolean")
else:
   if config["pipeline"]["enabled"] is not True:
      errors.append("- enabled should be True")
if not isinstance(config["pipeline"]["fail_on_critical"], bool):
    errors.append("- fail_on_critical must be a Boolean")
else:
   if config["pipeline"]["fail_on_critical"] is not True:
         errors.append("- fail_on_critical should be True")
if not isinstance(config["pipeline"]["notifications"], bool):
    errors.append("- notifications must be a Boolean")





if errors:
    print("CONFIGURATION VALIDATION FAILED")
    for i in errors:
      print(i) 
    sys.exit(1)
else:
   print("CONFIGURATION VALIDATION PASSED")
   sys.exit(0)

print(errors)


environment = config["project"]["environment"]
notifications = config["pipeline"]["notifications"]



if isinstance(notifications, bool):
   if environment == "production":
      if notifications is True:
         print("notification is true")
      else:
         errors.append("notifications must always be True in production")
   elif environment == "development":
      print("development accepts any boolean value")
   else:
      errors.append("Invalid environment detected")
else:
   errors.append("notifications must always be a boolean")



if "enabled" in config["pipeline"]:
     print("enabled key exists")
else:
     errors.append("enabled key doesnt exist")
if "fail_on_critical" in config["pipeline"]:
        print("fail_on_critical key exists")
else:
        errors.append("fail_on_criticalkey doesnt exist")
if "notifications" in config["pipeline"]:
            print("notifications key exists")
else:
        errors.append("notifications key doesnt exist")


if "pipeline" in config:
    print("pipeline exixsts")
    if isinstance(config["pipeline"], dict):
        print("pipeline exists and is a dict")
    else:
        error.append("pipeline exists but is not a dict")
else:
    error.append("pipeline does not exist")

if isinstance(config, dict):
    print("Configuration structure is valid")
else:
    errors.append("Configuration must be a dictionary")

if isinstance(config, dict):
    print("Configuration structure is valid")

    if "pipeline" in config:
        print("pipeline exists")

        if isinstance(config["pipeline"], dict):
            print("pipeline is a dictionary")

        else:
            errors.append("pipeline exists but is not a dictionary")

    else:
        errors.append("pipeline does not exist")

else:
    errors.append("Configuration must be a dictionary")


import yaml
from pathlib import Path
import sys

config_path = Path(__file__).parent.parent / "config" / "project-config.yml"

with open(config_path, "r") as file:
   config=yaml.safe_load(file)

errors=[]

if not isinstance(config["pipeline"]["enabled"], bool):
   errors.append("- enabled should be a boolean")
else:
   if config["pipeline"]["enabled"] is not True:
      errors.append("- enabled should be True")
if not isinstance(config["pipeline"]["fail_on_critical"], bool):
    errors.append("- fail_on_critical must be a Boolean")
else:
   if config["pipeline"]["fail_on_critical"] is not True:
         errors.append("- fail_on_critical should be True")
if not isinstance(config["pipeline"]["notifications"], bool):
    errors.append("- notifications must be a Boolean")

environment = config["project"]["environment"]
notifications = config["pipeline"]["notifications"]

if isinstance(notifications, bool):
   if environment == "production":
      if notifications is True:
         print("notification is true")
      else:
         errors.append("notifications must always be True in production")
   elif environment == "development":
      print("development accepts any boolean value")
   else:
      errors.append("Invalid environment detected")
else:
   errors.append("notifications must always be a boolean")

if errors:
    print("CONFIGURATION VALIDATION FAILED")
    for i in errors:
      print(i) 
    sys.exit(1)
else:
   print("CONFIGURATION VALIDATION PASSED")
   sys.exit(0)

print(errors)


if isinstance(config, dict):

    if "pipeline" in config:

        if isinstance(config["pipeline"], dict):

            if "enabled" in config["pipeline"]:
                if isinstance(config["pipeline"]["enabled"], bool):
                    print("- enabled is a boolean")
                else:
                    errors.append("- enabled should be a boolean")
            else:
                  errors.append("- enabled doesnt exist")

            
            if "fail_on_critical" in config["pipeline"]:
                if isinstance(config["pipeline"]["fail_on_critical"], bool):
                    print("- fail_on_critical is a boolean")
                else:
                    errors.append("- fail_on_critical should be a boolean")
            else:
                errors.append("- fail_on_critical doesnt exist")

            if "environment" is "development":
                if "notifications" in config["pipeline"]:
                    if isinstance(config["pipeline"]["notifications"], bool):
                        if "notification" != True:
                            errors.append("notifications should always be on in development")
            elif not "environment" is "development":
                if "notifications" in config["pipeline"]:
                    if isinstance(config["pipeline"]["notifications"], bool):
                        print("notifications is a boolean")
                    else:
                        errors.append("notifications should be a boolean")
                else:
                    errors.append("notification is not a boolean")
        else:
            errors.append("pipeline is not a dict")
    else:
        errors.append("pipeline does not exist in config")
else:
   errors.append("config is not a dict")


           
if "project" in config:
    if isinstance(config["project"], dict):
        if "environment" in config["project"]:
            if isinstance(config["project"]["environment"], str):
                print("environment is a string")
            else:
                errors.append("environment is not a string")
        else:
            errors.append("environment does not exist")
    else:
        errors.append("project is not a dict")
else:
    errors.append("project is not in config")

if "project" in config:
    if "development" in config["environment"]:
        print("")


if "project" in config:
    if isinstance(config["project"][" "], dict):
        if "development" in config["project"]:
            if isinstance(config["project"]["environment"], str):
                print("environment is a string")
            else:
                errors.append("environment is not a string")
        else:
            errors.append("environment does not exist")
    else:
        errors.append("project is not a dict")
else:
    errors.append("project is not in config")

if "project" in config:
    if "development" in config["project"]["environment"]:
        print("environment is dev")
    else:
        errors.append("environment is not dev")
    if "testing" in config["project"]["environment"]:
        print("environment is test")
    else:
        errors.append("environment is not test")
    if "production" in config["project"]["environment"]:
        print("environment is prod")
    else:
        errors.append("environment is not prod")
else:
    errors.append("unknown environment")

if "project" in config:
    approved_environments = ["development", "testing", "production"]
    environment=config["project"]["environment"]
    if environment in approved_environments:
        print("environment is approved")
    else:
        errors.append("unknown environment")
else:
    errors.append("project doesnt exist")

if "project" in config:
    if isinstance(config["project"], dict):
        if "environment" in config["project"]:
            if isinstance(config["project"]["environment"], str):
                approved_environments = ["development", "testing", "production"]
                environment=config["project"]["environment"]
                if environment in approved_environments:
                    print("environment is approved")
                else:
                    errors.append("environment is not approved")
            else:
                errors.appent("environment is not a str")
        else:
            errors.append("environment doesnt exist")
    else:
        errors.append("project is not a dictt")
else:
    errors.append("project doesnt exist")