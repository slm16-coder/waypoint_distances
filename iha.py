def get_waypoint_distances():
    while True:
        all_inputs = input("Enter waypoint distances in meters (separated by commas): ")
        parts = [item.strip() for item in all_inputs.split(",") if item.strip()]

        if not parts:
            print("Please enter at least one distance.")
            continue

        try:
            distances = [int(value) for value in parts]
        except ValueError:
            print("Invalid input. Please enter whole numbers separated by commas.")
            continue

        if any(d <= 0 for d in distances):
            print("Distances must be greater than 0.")
            continue

        return distances


waypoint_distances = get_waypoint_distances()

for index in range(len(waypoint_distances)):
    target_distance = waypoint_distances[index]
    current_distance = target_distance

    print(f"\n--- Waypoint {index + 1} (Total distance: {target_distance}m) ---")

    # 3. while loop: Move forward step by step until reaching the target (until distance becomes 0)
    while current_distance > 0:
        step = 50  # Move forward 50 meters on each loop iteration

        if current_distance >= step:
            current_distance = current_distance - step
        else:
            current_distance = 0

        print(f"Moving... Remaining distance: {current_distance}m")

    print(f"Reached Waypoint {index + 1}!")