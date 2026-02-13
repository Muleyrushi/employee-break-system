import json
from datetime import datetime

def default_json_serializer(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")

try:
  with open("employees.json", "r") as file:
    employees_raw = json.load(file)
    employees = {}
    for name, data in employees_raw.items():
        employees[name] = {
            "out_time": datetime.fromisoformat(data["out_time"]) if data["out_time"] else None,
            "total_break": data["total_break"],
            "od_required":data.get["od_required",False]
        }
except (FileNotFoundError, json.JSONDecodeError):
  employees = {}
except KeyError:
    # Handle cases where an old 'employees.json' might not have 'out_time' as a string
    # or other structural inconsistencies. Re-initialize if structure is unexpected.
    print("Warning: employees.json has an unexpected format. Reinitializing employee data.")
    employees = {}

print("---Welcome to Employee Management System---")
#Option menu
while True:
  print("\n1.Go for Break (OUT)")
  print("2.Return from Break (IN)")
  print("3.View Total Break Time")
  print("4.Delete record")
  print("5.Exit")
  print("6.Report")
  print("7.Show Top Break Taker")
  print("8.Show Average Break Time")

  try:
    choice = int(input("Enter your choice: "))
  except ValueError:
    print("Invalid input. Please enter a number.")
    continue

#-----------OUT---------
  if choice == 1:
    name = input("Enter your name: ")
    start_time = datetime.now()
    if name not in employees:
      employees[name]={
          "out_time": None,
          "total_break":0,
          "od_required":False
      }
    employees[name]["out_time"] = start_time
    print(f"{name} went on break at {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
#-----------IN---------
  elif choice == 2:
    name = input("Enter your name: ")
    if name not in employees or employees[name]["out_time"] is None:
      print(f"{name} you did not go OUT first!")
      continue
    start_time = employees[name]["out_time"]
    end_time = datetime.now()
    break_time = end_time - start_time
    break_minutes = break_time.total_seconds() / 60
    employees[name]["total_break"] += round(break_minutes, 2)
    employees[name]["out_time"] = None
    print(f"{name} returned from break at {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Break Time: {round(break_minutes,2)} minutes")
    if break_minutes >= 30:
      employees[name]["od_required"] = True
      print(f"{name} you exceeded 30 min of break time.Please fill up On-Duty Leave form!")

#---------Total Break---------
  elif choice == 3:
    name = input("Enter your name: ")
    if name not in employees:
      print("No record found!")
    else:
      total_break = employees[name]["total_break"]
      print(f"Total Break Time for {name}: {round(total_break,2)} minutes")
#---------Delete------
  elif choice == 4:
    name = input("Enter your name: ")
    if name in employees:
      del employees[name]
      print(f"{name} record deleted successfully!")
    else:
      print("No record found!")
#---------Exit---------------
  elif choice == 5:
    # Convert datetime objects to strings before saving
    employees_to_save = {}
    for name, data in employees.items():
        employees_to_save[name] = {
            "out_time": data["out_time"].isoformat() if data["out_time"] else None,
            "total_break": data["total_break"]
        }
    with open ("employees.json", "w") as file:
      json.dump(employees_to_save, file, default=default_json_serializer)
    print("Exiting the program. Goodbye!")
    break
#---------Report---------------
  elif choice == 6:
    print("\n----- Employee Break Report -----\n")
    print("Name\t\tTotal Break (min)")
    print("---------------------------------")
    for name, data in employees.items():
      print(name,"\t\t",round(data["total_break"],2))
    print("\nEmployees Who Need On-Duty Leave Form")
    found = False
    for name, data in employees.items():
      if data ["od_required"]:
        print("-",name)
        found = True
    if not found:
      print("None")
#--------Show Top Break Taker---------
  elif choice == 7:
    max_break = 0
    top_person = None
    for name, data in employees.items():
      if data["total_break"] > max_break:
        max_break = data["total_break"]
        top_person = name
    if top_person is not None:
      print(f"Top Break Taker:{top_person}({round(max_break,2)}min)")
    else:
      print("No records found!")
#--------Average Break Time-------
  elif choice == 8:
    total = 0
    count = 0
    for name, date in employees.items():
      total += date["total_break"]
      count += 1
    if count > 0:
      average = total / count
      print(f"Average Break Time: {round(average,2)} minutes")
    else:
      print("No records found!")
  else:
    print("Invalid choice. Please try again.")
