from pyscript import display, document  # pyright: ignore[reportMissingImports]

clubs = {
    "Volleyball Varsity": {
        "Description": "Get ready to exercise! because volleyball varsity can train you with strenghtening your muscles; and learning dynamic movements like jumping, spiking, hitting, and recieving the ball.",
        "Meeting Time": "Every Monday 3:00–5:00 PM",
        "Location": "Quadrangle",
        "Club Moderator": "Mr. Bob",
        "Number of Members": 20
    },
    "Science Club": {
        "Description": "Get more informations about science, and to do fun activities!",
        "Meeting Time": "Every Thursday 2:30–4:00 PM",
        "Location": "Science Room",
        "Club Moderator": "Mr. Hen",
        "Number of Members": 15
    },
    "Dance Club": {
        "Description": "Meet people who love the same things you do, build confidence through improved body control, and master fun choreography step by step.",
        "Meeting Time": "Every Friday 3:00–5:00 PM",
        "Location": "Dance Room",
        "Club Moderator": "Ms. Jam",
        "Number of Members": 15
    }
}

def show_info(event=None):
    document.querySelector("#output").innerText = ""
    selected = document.querySelector("#club-select").value
    info = clubs.get(selected, {})
    lines = [f"Club Name: {selected}"]
    for key, value in info.items():
        lines.append(f"{key}: {value}")
    

    display(lines, target="output")


