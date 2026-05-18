# Smart City Traffic Monitoring Dashboard

Enterprise Django platform for real-time smart city traffic monitoring, emergency response, and analytics.

## Stack

- Django 5.2 + Django Channels
- MySQL / MariaDB (XAMPP compatible)
- Bootstrap 5 UI
- WebSocket realtime (Channels)

## Quick Start

```powershell
cd smart_city_dashboard
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py createsuperuser
.\start.bat
```

Open: http://127.0.0.1:5000/

## Roles (Module 2)

| Role | Access |
|------|--------|
| Super Admin | Full system + Django admin |
| City Admin | City operations + user management |
| Traffic Officer | Traffic + simulation |
| Emergency Officer | Emergency dispatches |
| Incident Officer | Incidents |
| Analytics Officer | Analytics + reports |

## Project Structure

```
smart_city_dashboard/
├── apps/           # Domain modules
├── config/         # Settings, ASGI, URLs
├── templates/      # Global templates
├── static/         # CSS, JS
├── media/          # Uploads
└── requirements/   # base, dev, prod
```

## Development Modules

1. Project Setup ✅
2. Authentication & Roles ✅
3. Dashboard Layout (in progress)
4. Cities & Zones
5. Traffic Signals
6. Vehicles
7. Live Map (Leaflet)
8. WebSockets
9. Simulation Engine
10. Emergency System
11. Incidents
12. Analytics (Chart.js)
13. Notifications
14. UI Polish

## License

Proprietary — Smart City Infrastructure Project
