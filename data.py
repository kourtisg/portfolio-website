"""All the content of the portfolio lives here.

Edit this file to change what the site says — no need to touch the templates.
"""

SITE = {
    "name": "George Kourtis",
    "monogram": "GK",
    "role": "Python & App Developer",
    "location": "Athens, Greece",
    "email": "gkourtis49@gmail.com",
    "tagline": (
        "I build practical software that leaves the laptop and goes to work — "
        "from Flask web apps to a fleet of recycling-operations apps running "
        "on municipal trucks."
    ),
    "roles_rotator": [
        "Python developer",
        "Flask web apps",
        "React Native apps",
        "Firebase realtime systems",
    ],
    "github": "https://github.com/kourtisg",
    "linkedin": "",  # add when ready
}

SKILL_GROUPS = [
    {
        "title": "Languages",
        "icon": "code",
        "skills": ["Python", "JavaScript", "TypeScript", "HTML", "CSS", "SQL"],
    },
    {
        "title": "Web & Backend",
        "icon": "server",
        "skills": ["Flask", "Jinja2", "REST APIs", "SQLite", "Requests", "BeautifulSoup"],
    },
    {
        "title": "Apps & Frontend",
        "icon": "layout",
        "skills": ["React", "React Native", "Expo", "Electron", "Leaflet", "MapLibre GL"],
    },
    {
        "title": "Cloud & Tools",
        "icon": "cloud",
        "skills": ["Firebase Firestore", "Realtime Database", "Firebase Auth", "Git & GitHub", "VS Code", "Claude Code"],
    },
]

TIMELINE = [
    {
        "period": "2025",
        "title": "Started the 100 Days of Code bootcamp",
        "text": "Committed to writing Python every single day — from turtle graphics to APIs, GUIs and automation.",
    },
    {
        "period": "Early 2026",
        "title": "Fell into web development",
        "text": "HTML, CSS, Flask and Jinja clicked together. I stopped building scripts and started building products.",
    },
    {
        "period": "June 2026",
        "title": "Shipped RecycleOps Truck",
        "text": "My driver app for municipal recycling trucks went live on Android tablets — real users, real routes, zero hosting costs.",
    },
    {
        "period": "July 2026",
        "title": "Designed & built this portfolio",
        "text": "Hand-written Flask + Jinja + CSS. No site builders, no copied templates.",
    },
]

PROJECTS = [
    {
        "slug": "recycleops-truck",
        "title": "RecycleOps Truck",
        "kind": "real",
        "featured": True,
        "year": "2026",
        "status": "In the field",
        "role": "Solo developer",
        "accent": "#34d399",
        "emblem": "RT",
        "tagline": "Driver companion app for municipal recycling trucks.",
        "summary": (
            "An Android tablet app for recycling-truck drivers. It receives the routes "
            "operators plan on the desktop, guides the driver stop by stop with "
            "truck-aware navigation, and streams the vehicle's live position back to "
            "the control room — all on Firebase's free tier."
        ),
        "tech": ["React Native", "Expo", "Firebase Firestore", "Realtime Database", "MapLibre GL", "OpenRouteService"],
        "highlights": [
            "Realtime dispatch bridge: routes published from the desktop app appear on the truck within seconds, and progress flows back the same way.",
            "Truck-profile routing (13t vehicle) that avoids streets a garbage truck physically cannot take, with automatic fallback between routing providers.",
            "Live GPS tracking every ~2 seconds via Realtime Database — including background tracking while the driver uses navigation.",
            "Runs entirely on free tiers: no Google Maps key, no paid backend, no server to maintain.",
        ],
        "learned": (
            "Designing a sync protocol between two apps taught me more about data "
            "modelling than any tutorial: what to store, who is allowed to write what, "
            "and how to keep it working when the network drops."
        ),
    },
    {
        "slug": "recycleops-desktop",
        "title": "RecycleOps Desktop",
        "kind": "real",
        "featured": True,
        "year": "2026",
        "status": "Active",
        "role": "Developer",
        "accent": "#38bdf8",
        "emblem": "RD",
        "tagline": "Control room for recycling operations — routes, trucks, live map.",
        "summary": (
            "The operators' hub of the RecycleOps ecosystem: an Electron + React "
            "desktop app where the municipality plans collection routes on a map, "
            "dispatches them to trucks, and watches the real vehicles move in "
            "realtime as stations get emptied."
        ),
        "tech": ["Electron", "React", "TypeScript", "Leaflet", "Firebase Firestore", "Realtime Database"],
        "highlights": [
            "Interactive route planning over a live map of the municipality's recycling stations.",
            "One-click dispatch: the route, its road geometry and its stops are published to the assigned truck.",
            "Live fleet view driven by the trucks' GPS stream, with progress along the planned path computed client-side.",
            "Survives restarts: active routes are rehydrated from Firestore on startup.",
        ],
        "learned": (
            "Working in a codebase with realtime state, maps and background sync "
            "taught me to think in events and subscriptions instead of one-shot scripts."
        ),
    },
    {
        "slug": "resourcesmart-citizen",
        "title": "ResourceSmart Citizen",
        "kind": "real",
        "featured": True,
        "year": "2026",
        "status": "Active",
        "role": "Contributor",
        "accent": "#a78bfa",
        "emblem": "RC",
        "tagline": "The citizens' side of the recycling ecosystem.",
        "summary": (
            "A mobile app for the residents: find the nearest recycling station, see "
            "what each bin accepts — aluminium, glass, paper, plastic, oil, bio — and "
            "take part in keeping the neighbourhood clean. Shares one Firebase "
            "project with the desktop and truck apps."
        ),
        "tech": ["React Native", "Expo", "Firebase", "Anonymous Auth"],
        "highlights": [
            "Same station data as the operations apps, so citizens and operators always see the same truth.",
            "Anonymous authentication: useful from the first tap, no sign-up wall.",
            "Part of a 3-app ecosystem secured by shared Firestore rules.",
        ],
        "learned": (
            "Three apps on one database showed me why security rules and a shared "
            "data contract matter — every collection has exactly one writer for each field."
        ),
    },
    {
        "slug": "flask-blog",
        "title": "Flask Blog",
        "kind": "course",
        "featured": False,
        "year": "2026",
        "status": "Course project",
        "role": "100 Days of Code",
        "accent": "#f59e0b",
        "emblem": "FB",
        "tagline": "A full-featured blog with users, comments and an admin.",
        "summary": (
            "The capstone web project of the bootcamp: a blog platform with user "
            "registration, login, post creation with a rich-text editor, comments, "
            "and admin-only routes — backed by SQLAlchemy."
        ),
        "tech": ["Flask", "Jinja2", "SQLAlchemy", "WTForms", "Bootstrap"],
        "highlights": [
            "Authentication with hashed & salted passwords.",
            "Relational models: users, posts and comments linked with foreign keys.",
            "Route protection with custom decorators (admin-only editing).",
        ],
        "learned": "How the pieces of a real web app — forms, sessions, database, templates — fit together.",
    },
    {
        "slug": "snake-game",
        "title": "Snake Game",
        "kind": "course",
        "featured": False,
        "year": "2025",
        "status": "Course project",
        "role": "100 Days of Code",
        "accent": "#4ade80",
        "emblem": "SG",
        "tagline": "The classic, rebuilt from scratch with Python's turtle module.",
        "summary": (
            "The classic snake game built with object-oriented Python: the snake, "
            "the food and the scoreboard are classes, collisions are detected each "
            "frame, and the high score persists between runs."
        ),
        "tech": ["Python", "Turtle graphics", "OOP"],
        "highlights": [
            "Clean OOP design — each game entity is its own class.",
            "Persistent high score written to disk.",
            "Keyboard controls with direction-reversal protection.",
        ],
        "learned": "Object-oriented thinking: state, behaviour and collaboration between objects.",
    },
    {
        "slug": "password-manager",
        "title": "Password Manager",
        "kind": "course",
        "featured": False,
        "year": "2025",
        "status": "Course project",
        "role": "100 Days of Code",
        "accent": "#f472b6",
        "emblem": "PM",
        "tagline": "A desktop vault that generates and stores strong passwords.",
        "summary": (
            "A Tkinter desktop app that generates strong random passwords, saves "
            "credentials per website in JSON, and finds them again with a search "
            "button — clipboard integration included."
        ),
        "tech": ["Python", "Tkinter", "JSON"],
        "highlights": [
            "Cryptographically random password generation.",
            "Search & autofill of saved entries.",
            "Copy-to-clipboard so the password never has to be typed.",
        ],
        "learned": "Building GUIs, working with files and designing for actual daily use.",
    },
]
