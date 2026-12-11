import firebase_admin
from firebase_admin import db, credentials

# Initialize Firebase once (if not already initialized)
try:
    firebase_admin.get_app()
except:
    cred = credentials.Certificate('transporteye-dd645-firebase-adminsdk-fbsvc-b04dec4dd0.json')  # Replace with your Firebase service account JSON
    firebase_admin.initialize_app(cred, {
        'databaseURL': 'https://transporteye-dd645-default-rtdb.firebaseio.com/'
    })

def replace_device_id_with_vehicle():
    vehicle_ref = db.reference('Vehicle')
    route_ref = db.reference('Driver/Route')
    devices_ref = db.reference('devices')

    # Fetch all vehicles
    vehicle_data = vehicle_ref.get() or {}
    all_vehicle_ids = set(vehicle_data.keys())
    print("All Vehicle IDs:", all_vehicle_ids)

    # Fetch all routes and extract vehicle_ids used
    route_data = route_ref.get() or {}
    vehicles_in_routes = set()
    for route in route_data.values():
        vehicle_id = route.get('vehicle_id')
        if vehicle_id:
            vehicles_in_routes.add(vehicle_id)
    print("Vehicles already in Route:", vehicles_in_routes)

    # Get available vehicle IDs
    available_vehicles = all_vehicle_ids - vehicles_in_routes
    print("Available Vehicles to assign:", available_vehicles)

    # Fetch devices (auto-generated IDs)
    devices_data = devices_ref.get() or {}
    for auto_device_id, device_content in devices_data.items():
        if available_vehicles:
            selected_vehicle_id = available_vehicles.pop()

            # Copy data to the new vehicle ID
            new_device_ref = devices_ref.child(selected_vehicle_id)
            new_device_ref.set(device_content)

            # Delete the old auto-generated ID
            devices_ref.child(auto_device_id).delete()

            print(f"✅ Replaced Device ID '{auto_device_id}' with Vehicle ID '{selected_vehicle_id}'")
        else:
            print("⚠ No available vehicles to assign")
            break

replace_device_id_with_vehicle()
