# TransportEYE Fleet Management and Tracking System

TransportEYE is a Python desktop and web application for managing vehicles, drivers, routes, fuel costs, payroll, reports, and emergency alerts.

## Features

- Driver and vehicle registration
- Customer and route management
- Live vehicle feed and live map
- Google Maps route optimization
- Fuel estimation and profitability reports
- Driver payroll and performance reports
- Firebase-backed fleet data
- Flask and Socket.IO live-stream service

## Requirements

- Windows
- Python 3.10 or later
- A Firebase Realtime Database project
- A Google Maps Platform API key
- A Gmail account with an app password, if email notifications are enabled

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Configuration

Create a Firebase service-account key and keep it outside source control:

1. Download a Firebase Admin service-account JSON file.
2. Save it in the project root with this name:
   `transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json`
3. Set the database URL in the application configuration when it differs from the existing project URL.

Set secrets in the environment before starting the application:

```powershell
$env:GOOGLE_MAPS_API_KEY = "your-google-maps-api-key"
$env:FIREBASE_DATABASE_URL = "https://your-project-default-rtdb.firebaseio.com"
$env:EMAIL_SENDER = "transporteyesystem@gmail.com"
$env:EMAIL_APP_PASSWORD = "your-gmail-app-password"
```

The service-account JSON and environment file are ignored by Git.

## Run

Start the desktop application:

```powershell
python main_widow.py
```

The desktop application starts the Flask stream server on port `5000`.

Start it separately for web access:

```powershell
python flask_app.py
```

Open `http://localhost:5000`.

## Project Structure

- `main_widow.py` - Desktop application entry point
- `flask_app.py` - Flask/Socket.IO live stream server
- `*_Registration.py` - Registration modules
- `vehicle_management.py` - Vehicle operations
- `route.py` and `route_optimization.py` - Route and map features
- `reports.py`, `profit_and_loss.py`, and `driver_payroll.py` - Reporting modules
- `templates/` - Flask HTML templates

## Security

- Never commit Firebase service-account keys or passwords.
- Restrict the Google Maps API key to approved applications and APIs.
- Rotate any credential that has already been shared or committed.
