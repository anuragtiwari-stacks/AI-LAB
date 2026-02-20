# Write a Python program to implement the Vacuum Cleaner Problem in Artificial Intelligence.
# The environment has 2 rooms (A and B). Each room can be Clean (0) or Dirty (1).
# The vacuum cleaner starts in any room and must clean all dirty rooms using actions:
# SUCK → cleans the current room
# LEFT → move B → A
# RIGHT → move A → B
# It is a simple reflex agent (checks only current room and acts).

# WHAT YOU HAVE TO DO:
# 1. Represent the environment (A and B rooms) with 0 or 1
# 2. Print the initial environment
# 3. If current room is dirty → SUCK and clean it
# 4. If current room is clean → move to the other room
# 5. Repeat until both rooms are clean
# 6. Print all actions and final result


environment = {
    'A': 1,
    'B': 1
}

vacuum_location = 'A'

print("Initial Environment Status:")
print(environment)
print("Vacuum Cleaner is at location:", vacuum_location)

def vacuum_cleaner(env, location):
    if env[location] == 1:
        print(f"Room {location} is Dirty. Performing SUCK operation.")
        env[location] = 0
        print(f"Room {location} is now Clean.")
    else:
        print(f"Room {location} is Clean. No need to SUCK.")

    if location == 'A':
        print("Moving RIGHT to Room B.")
        location = 'B'
    else:
        print("Moving LEFT to Room A.")
        location = 'A'

    print("Current Environment Status:", env)
    return location

while environment['A'] == 1 or environment['B'] == 1:
    vacuum_location = vacuum_cleaner(environment, vacuum_location)

print("All rooms are clean. Goal achieved!")
