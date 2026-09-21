def vacuum_agent(status, location):
    if status == "dirty":
        return "Clean"
    elif location == "A":
        return "Turn Right"
    else:
        return "Turn Left"


# Room statuses
environment = {
    "A": "dirty",
    "B": "dirty"
}

location = "A"

for step in range(1, 6):

    status = environment[location]
    action = vacuum_agent(status, location)

    print(f"Step {step} | Location: {location}, Status: {status} -> Action: {action}")

    if action == "Clean":
        environment[location] = "clean"

    elif action == "Turn Right":
        location = "B"

    elif action == "Turn Left":
        location = "A"

