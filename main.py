from pyscript import document

clubsda = {
    "Art Club": {
        "Description": "A club for creativity through various mediums.",
        "Meeting Time": "Tuesdays, 3:30-4:30 PM",
        "Location": "Art Studio B",
        "Advisor": "Mr. Roque",
        "Number of Members": 15,
        "Category": "Extracurricular"
    },
    "Chess Club": {
        "Description": "A club for chess playing/competing.",
        "Meeting Time": "Wednesdays, 3:30-5:00 PM",
        "Location": "Room 405",
        "Advisor": "Mr. Layug",
        "Number of Members": 8,
        "Category": "Academic"
    },
    "Music Club": {
        "Description": "A club for singing and creating music.",
        "Meeting Time": "Mondays, 3:30 PM",
        "Location": "Music Hall",
        "Advisor": "Mrs. Aguirre",
        "Number of Members": 20,
        "Category": "Extracurricular"
    },
    "Science Club": {
        "Description": "A club for hands-on scientific experiments.",
        "Meeting Time": "Fridays, 4:00 PM",
        "Location": "Lab 101",
        "Advisor": "Ms. Galang",
        "Number of Members": 12,
        "Category": "Academic"
    }
}

def display_club_info(event):
    selection = document.getElementById("club-select").value
    
    if selection in clubsda:
        club = clubsda[selection]
        
        info_string = f"{selection}\n"
        info_string += f"Description: {club['Description']}\n"
        info_string += f"Meeting Time: {club['Meeting Time']}\n"
        info_string += f"Location: {club['Location']}\n"
        info_string += f"Advisor: {club['Advisor']}\n"
        info_string += f"Number of Members: {club['Number of Members']}\n"
        info_string += f"Category: {club['Category']}"
        
        document.getElementById("output").innerText = info_string