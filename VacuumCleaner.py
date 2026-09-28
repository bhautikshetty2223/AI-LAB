# Model-Based Reflex Agent for Vacuum Cleaner

# Initial state
state = {
    "location": "A",
    "A": "Dirty",
    "B": "Dirty"
}

# Rules for the vacuum cleaner
def vacuum_agent(percept):

    # Update internal state using percept
    state["location"] = percept["location"]
    state[state["location"]] = percept["status"]

    # Rule matching
    if state[state["location"]] == "Dirty":
        action = "Suck"

    elif state["location"] == "A":
        action = "Right"

    elif state["location"] == "B":
        action = "Left"

    return action


# Environment
def environment(action):

    if action == "Suck":
        state[state["location"]] = "Clean"

    elif action == "Right":
        state["location"] = "B"

    elif action == "Left":
        state["location"] = "A"


# Run the agent
for i in range(6):

    # Percept
    percept = {
        "location": state["location"],
        "status": state[state["location"]]
    }

    print("Percept:", percept)

    # Agent decides action
    action = vacuum_agent(percept)

    print("Action:", action)

    # Environment performs action
    environment(action)

    print("State:", state)
    print()
