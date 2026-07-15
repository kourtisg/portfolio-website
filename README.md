# Portfolio Website — George Kourtis

Προσωπικό portfolio site γραμμένο **στο χέρι** με Python/Flask, Jinja2, καθαρή CSS και vanilla JavaScript. Χωρίς frameworks CSS, χωρίς site builders, χωρίς κόστος.

## Τι περιλαμβάνει

- **Αρχική** — hero με typewriter effect, about, skills, featured projects, timeline, CTA
- **Projects** — όλα τα projects (πραγματικά + bootcamp), με ξεχωριστή σελίδα λεπτομερειών για το καθένα (`/projects/<slug>`)
- **Contact** — φόρμα επικοινωνίας που αποθηκεύει τα μηνύματα τοπικά σε `data/messages.json` (χωρίς εξωτερικές υπηρεσίες), με honeypot anti-spam
- **Dark / light theme** με αποθήκευση προτίμησης, πλήρως responsive, προσβασιμότητα (skip link, focus states, `prefers-reduced-motion`)
- **Custom 404** σελίδα
- Τα εξώφυλλα των projects είναι **generative SVG** — κανένα αρχείο εικόνας

## Εκτέλεση

```powershell
cd portfolio-website
python -m venv .venv          # μία φορά
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python app.py
```

Μετά άνοιξε το http://127.0.0.1:5000

Στο VS Code: απλά πάτα **F5** (υπάρχει έτοιμο `.vscode/launch.json`).

## Πώς αλλάζω το περιεχόμενο

Όλο το περιεχόμενο ζει στο **`data.py`** — δεν χρειάζεται να αγγίξεις templates:

- `SITE` — όνομα, ρόλος, email, tagline, ρόλοι του typewriter, links (GitHub/LinkedIn)
- `SKILL_GROUPS` — οι δεξιότητες ανά κατηγορία
- `TIMELINE` — η διαδρομή σου
- `PROJECTS` — τα projects: πρόσθεσε ένα dict με `slug`, `title`, `tagline`, `summary`, `tech`, `highlights`, `learned` κ.λπ. και εμφανίζεται παντού αυτόματα (κάρτες, λίστα, σελίδα λεπτομερειών)

Χρώματα/φόντα: CSS variables στην αρχή του `static/css/style.css` (ξεχωριστά για dark & light).

## Δομή

```
portfolio-website/
├── app.py              # Flask routes
├── data.py             # ΟΛΟ το περιεχόμενο (επεξεργάσου αυτό)
├── requirements.txt
├── templates/          # Jinja2 (base + inheritance + macros)
├── static/
│   ├── css/style.css   # design system, dark/light themes
│   ├── js/main.js      # theme, nav, typewriter, reveal animations
│   └── img/favicon.svg
└── data/messages.json  # δημιουργείται όταν έρθει το πρώτο μήνυμα
```

## Deploy (προαιρετικά, δωρεάν)

Δεν έχει γίνει deploy για να μην υπάρξει κανένα κόστος. Αν θελήσεις να το μοιραστείς, δωρεάν επιλογές:

- **PythonAnywhere** (free tier) — το πιο απλό για Flask
- **Render** (free web service) — θέλει `gunicorn` στο requirements

Πριν από deploy: άλλαξε το `SECRET_KEY` στο `app.py` και βάλε `debug=False`.
