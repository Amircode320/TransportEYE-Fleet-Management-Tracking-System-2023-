import tkinter as tk
from tkinterweb import HtmlFrame

root = tk.Tk()
root.title("Google Maps in Tkinter")
root.geometry("800x600")

# HTML content with Google Maps
html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Google Maps Test</title>
    <script src="https://maps.googleapis.com/maps/api/js?key=YOUR_GOOGLE_MAPS_API_KEY&libraries=places"></script>
    <style>
        body, html { height: 100%; margin: 0; }
        #map { height: 100%; width: 100%; }
    </style>
</head>
<body>
    <div id="map"></div>
    <script>
        function initMap() {
            var map = new google.maps.Map(document.getElementById('map'), {
                center: { lat: 19.9250199, lng: 79.3185648 },
                zoom: 10,
                mapTypeId: 'roadmap'
            });
        }

        google.maps.event.addDomListener(window, 'load', initMap);
    </script>
</body>
</html>
"""

frame = HtmlFrame(root)
frame.pack(fill="both", expand=True)
frame.load_html(html_content)

root.mainloop()
