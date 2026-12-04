def decide(event):
    if event["route_occupied"]:
        return {"action": "HOLD", "reason": "OCCUPIED"}

    return {"action": "MOVE", "reason": "CLEAR"}


def decide_delivery(event):
    # Stop if there is no current observation.
    if not event["observation_available"]:
        return {"action": "HOLD", "reason": "MISSING"}

    # Pedestrian safety takes priority over operator overrides.
    if event["route_occupied"]:
        return {"action": "HOLD", "reason": "OCCUPIED"}

    # Resume only when the route is verified clear.
    if event["override_requested"]:
        return {"action": "MOVE", "reason": "RESUMED"}

    # Otherwise, use the original controller.
    return decide(event)
