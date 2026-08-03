# campus_map.py

campus_graph = {
    "Computer Lab": {
        "Cafeteria": 3,
        "Administration": 4
    },

    "Cafeteria": {
        "Computer Lab": 3,
        "Library": 2,
        "Auditorium": 2
    },

    "Library": {
        "Cafeteria": 2
    },

    "Administration": {
        "Computer Lab": 4,
        "Auditorium": 3,
        "Parking": 5
    },

    "Auditorium": {
        "Administration": 3,
        "Cafeteria": 2
    },

    "Parking": {
        "Administration": 5
    }
}

heuristic = {
    "Computer Lab": 5,
    "Cafeteria": 2,
    "Library": 0,
    "Administration": 6,
    "Auditorium": 4,
    "Parking": 9
}