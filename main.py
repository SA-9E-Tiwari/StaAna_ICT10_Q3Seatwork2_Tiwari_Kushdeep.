from pyscript import document

def intrams_checker(event=None):

    level = document.querySelector("#level").value
    section = document.querySelector("#section").value

    output = document.querySelector("#output")
    image = document.querySelector("#image")

    team = ""
    pic = ""

    # Green Hornets
    if (level == "10" or level == "7") and section == "emerald":
        team = "Green Hornets"
        pic = "green hornets.jpg"

    # Yellow Tigers
    elif (level == "10" or level == "7") and section == "ruby":
        team = "Yellow Tigers"
        pic = "yellow tigers.jpg"

    # Red Bulldogs
    elif (level == "9" or level == "8") and section == "emerald":
        team = "Red Bulldogs"
        pic = "red bulldogs.jpg"

    # Blue Bears
    elif (level == "9" or level == "8") and section == "ruby":
        team = "Blue Bears"
        pic = "blue bears.jpg"

    else:
        team = "No team assigned"

    output.innerHTML = f"<h3>You are in the <b>{team}</b> team!</h3>"
    image.innerHTML = f"<img src='{pic}' width='250'>"