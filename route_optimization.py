import customtkinter as ctk
import tkinter as tk
import threading
import tempfile
import webview
import requests
import json
import os
from tkinter import messagebox

# ================= Route Optimization UI ====================
# This class creates a dashboard content area with a heading,
# a header row for source/destination inputs (with autocomplete),
# and a scrollable area showing route cards.
class RouteOptimizationUI(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="#0E1E2C")
        self.last_route_data = None  # Stores fetched JSON from Directions API
        self.source_listbox = None   # For autocomplete suggestions in "source"
        self.dest_listbox = None     # For autocomplete suggestions in "destination"
        self.build_ui()

    def build_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # Application Heading
        heading_label = ctk.CTkLabel(
            self,
            text="Optimized Route Finder",
            font=("Segoe UI", 32, "bold"),
            text_color="#FFFFFF"
        )
        heading_label.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))

        # Header Row for Source/Destination + Buttons
        header_frame = ctk.CTkFrame(self, fg_color="#162D3D", corner_radius=10)
        header_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        header_frame.grid_columnconfigure(0, weight=1)
        header_frame.grid_columnconfigure(2, weight=1)

        self.source_entry = ctk.CTkEntry(
            header_frame,
            placeholder_text="Enter Source",
            width=240,
            font=("Segoe UI", 18)
        )
        self.source_entry.grid(row=0, column=0, padx=(10, 5), pady=10)
        self.source_entry.bind("<KeyRelease>", self.update_source_suggestions)

        road_label = ctk.CTkLabel(
            header_frame,
            text="🛣️",
            font=("Segoe UI", 26),
            text_color="#FFFFFF"
        )
        road_label.grid(row=0, column=1, padx=5, pady=10)

        self.dest_entry = ctk.CTkEntry(
            header_frame,
            placeholder_text="Enter Destination",
            width=240,
            font=("Segoe UI", 18)
        )
        self.dest_entry.grid(row=0, column=2, padx=(5, 10), pady=10)
        self.dest_entry.bind("<KeyRelease>", self.update_dest_suggestions)

        self.get_route_button = ctk.CTkButton(
            header_frame,
            text="Get Optimal Route",
            font=("Segoe UI", 18, "bold"),
            fg_color="#1A85FF",
            hover_color="#1A85FF",
            command=self.get_optimal_route
        )
        self.get_route_button.grid(row=0, column=3, padx=10, pady=10)

        self.map_button = ctk.CTkButton(
            header_frame,
            text="Show Map",
            font=("Segoe UI", 18, "bold"),
            fg_color="#1A85FF",
            hover_color="#1A85FF",
            command=self.open_map_window
        )
        self.map_button.grid(row=0, column=4, padx=10, pady=10)

        # Results (Scrollable Cards)
        self.results_frame = ctk.CTkScrollableFrame(self, corner_radius=10, fg_color="#0E1E2C")
        self.results_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=10)

    # ---------- Autocomplete for "Source" ----------
    def update_source_suggestions(self, event):
        text = self.source_entry.get().strip()
        if not text:
            if self.source_listbox:
                self.source_listbox.place_forget()
            return
        api_key = os.getenv("GOOGLE_MAPS_API_KEY")
        url = "https://maps.googleapis.com/maps/api/place/autocomplete/json"
        params = {"input": text, "key": api_key, "types": "(regions)"}
        try:
            response = requests.get(url, params=params)
            data = response.json()
            suggestions = [p["description"] for p in data.get("predictions", [])]
        except Exception:
            suggestions = []
        if not self.source_listbox:
            self.source_listbox = tk.Listbox(self,
                                             bg="#162D3D",
                                             fg="#FFFFFF",
                                             font=("Segoe UI", 16),
                                             bd=0,
                                             highlightthickness=0,
                                             selectbackground="#1A85FF",
                                             selectforeground="#FFFFFF")
            self.source_listbox.bind("<<ListboxSelect>>", self.select_source_suggestion)
        else:
            self.source_listbox.delete(0, tk.END)
        for suggestion in suggestions:
            self.source_listbox.insert(tk.END, suggestion)
        if suggestions:
            x = self.source_entry.winfo_rootx() - self.winfo_rootx()
            y = self.source_entry.winfo_rooty() - self.winfo_rooty() + self.source_entry.winfo_height()
            width = self.source_entry.winfo_width()
            height = min(100, 20 * len(suggestions))
            self.source_listbox.place(x=x, y=y, width=width, height=height)
        else:
            self.source_listbox.place_forget()

    def select_source_suggestion(self, event):
        if self.source_listbox.curselection():
            index = self.source_listbox.curselection()[0]
            value = self.source_listbox.get(index)
            self.source_entry.delete(0, tk.END)
            self.source_entry.insert(0, value)
            self.source_listbox.place_forget()

    # ---------- Autocomplete for "Destination" ----------
    def update_dest_suggestions(self, event):
        text = self.dest_entry.get().strip()
        if not text:
            if self.dest_listbox:
                self.dest_listbox.place_forget()
            return
        api_key = os.getenv("GOOGLE_MAPS_API_KEY")
        url = "https://maps.googleapis.com/maps/api/place/autocomplete/json"
        params = {"input": text, "key": api_key, "types": "(regions)"}
        try:
            response = requests.get(url, params=params)
            data = response.json()
            suggestions = [p["description"] for p in data.get("predictions", [])]
        except Exception:
            suggestions = []
        if not self.dest_listbox:
            self.dest_listbox = tk.Listbox(self,
                                           bg="#162D3D",
                                           fg="#FFFFFF",
                                           font=("Segoe UI", 16),
                                           bd=0,
                                           highlightthickness=0,
                                           selectbackground="#1A85FF",
                                           selectforeground="#FFFFFF")
            self.dest_listbox.bind("<<ListboxSelect>>", self.select_dest_suggestion)
        else:
            self.dest_listbox.delete(0, tk.END)
        for suggestion in suggestions:
            self.dest_listbox.insert(tk.END, suggestion)
        if suggestions:
            x = self.dest_entry.winfo_rootx() - self.winfo_rootx()
            y = self.dest_entry.winfo_rooty() - self.winfo_rooty() + self.dest_entry.winfo_height()
            width = self.dest_entry.winfo_width()
            height = min(100, 20 * len(suggestions))
            self.dest_listbox.place(x=x, y=y, width=width, height=height)
        else:
            self.dest_listbox.place_forget()

    def select_dest_suggestion(self, event):
        if self.dest_listbox.curselection():
            index = self.dest_listbox.curselection()[0]
            value = self.dest_listbox.get(index)
            self.dest_entry.delete(0, tk.END)
            self.dest_entry.insert(0, value)
            self.dest_listbox.place_forget()

    # ------------------ Retrieve and Display Routes ----------------------
    def get_optimal_route(self):
        for widget in self.results_frame.winfo_children():
            widget.destroy()

        source = self.source_entry.get().strip()
        destination = self.dest_entry.get().strip()
        if not source or not destination:
            messagebox.showerror("Input Error", "Please enter both source and destination.")
            return

        api_key = os.getenv("GOOGLE_MAPS_API_KEY")
        url = "https://maps.googleapis.com/maps/api/directions/json"
        params = {
            "origin": source,
            "destination": destination,
            "departure_time": "now",
            "alternatives": "true",
            "key": api_key
        }
        try:
            response = requests.get(url, params=params)
            data = response.json()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch route details:\n{str(e)}")
            return

        if data.get("status") != "OK":
            messagebox.showerror("API Error", f"Error fetching route details:\n{data.get('status')}")
            return

        self.last_route_data = data  # Store fetched JSON.
        routes = data.get("routes", [])
        if not routes:
            no_routes = ctk.CTkLabel(self.results_frame, text="No routes found.", font=("Segoe UI", 18), text_color="#FFFFFF")
            no_routes.grid(padx=10, pady=10)
            return

        route_details = []
        for idx, route in enumerate(routes):
            leg = route["legs"][0]
            summary = route.get("summary", "N/A")
            distance_text = leg["distance"]["text"]
            duration_text = leg["duration"]["text"]
            traffic_duration_text = leg["duration_in_traffic"]["text"] if "duration_in_traffic" in leg else duration_text
            warnings = route.get("warnings", [])
            warnings_str = ", ".join(warnings) if warnings else "None"
            route_details.append({
                "index": idx,
                "summary": summary,
                "distance_text": distance_text,
                "duration_text": duration_text,
                "traffic_duration_text": traffic_duration_text,
                "warnings_str": warnings_str
            })

        # Create route cards.
        for details in route_details:
            card = ctk.CTkFrame(
                self.results_frame,
                corner_radius=10,
                fg_color="#162D3D",
                border_width=2,
                border_color="#1A85FF",
                width=900  # Fixed width.
            )
            card.grid(sticky="ew", padx=10, pady=8)
            card.grid_propagate(False)
            card.grid_columnconfigure(0, weight=1)

            route_title = f"Route {details['index']+1}: {details['summary']}"
            title_label = ctk.CTkLabel(
                card,
                text=route_title,
                font=("Segoe UI", 20, "bold"),
                text_color="#FFFFFF"
            )
            title_label.grid(row=0, column=0, sticky="w", padx=20, pady=(20, 5))

            detail_text = (
                f"Distance: {details['distance_text']}    "
                f"Time: {details['duration_text']}    "
                f"Traffic Time: {details['traffic_duration_text']}\n"
                f"Warnings: {details['warnings_str']}"
            )
            detail_label = ctk.CTkLabel(
                card,
                text=detail_text,
                font=("Segoe UI", 18),
                text_color="#C0C0C0"
            )
            detail_label.grid(row=1, column=0, sticky="w", padx=20, pady=(5, 20))

            if details["index"] == 0:
                explanation = (
                    "Optimal Route Explanation:\n"
                    "Google Maps API prioritizes the fastest route based on current traffic and conditions."
                )
                explanation_label = ctk.CTkLabel(
                    card,
                    text=explanation,
                    font=("Segoe UI", 18, "italic"),
                    text_color="#00BFFF",
                    fg_color="#0E1E2C",
                    corner_radius=5
                )
                explanation_label.grid(row=2, column=0, sticky="w", padx=20, pady=(5, 20))

    # ------------------ Map Rendering using Stored JSON ----------------------
    def open_map_window(self):
        if not self.last_route_data:
            messagebox.showerror("Error", "No route data available. Please fetch the optimal route first.")
            return

        api_key = os.getenv("GOOGLE_MAPS_API_KEY")
        if not api_key:
            messagebox.showerror("Configuration Error", "GOOGLE_MAPS_API_KEY is not set.")
            return

        json_data = json.dumps(self.last_route_data)
        html_content = f"""<!DOCTYPE html>
<html>
<head>
  <title>Optimal Route with Alternatives</title>
  <script src="https://maps.googleapis.com/maps/api/js?key={api_key}&libraries=places,geometry"></script>
  <style>
    html, body {{
      height: 100%;
      margin: 0;
      padding: 0;
      background-color: #0E1E2C;
    }}
    #map {{
      height: 100%;
      width: 100%;
    }}
  </style>
</head>
<body>
  <div id="map"></div>
  <script>
    var storedData = JSON.parse('{json_data.replace("\\", "\\\\").replace("'", "\\'")}');
    var map;
    function initMap() {{
      map = new google.maps.Map(document.getElementById("map"), {{
        center: {{ lat: 19.925, lng: 79.319 }},
        zoom: 8
      }});
      drawRoutes();
    }}
    function drawRoutes() {{
      var bounds = new google.maps.LatLngBounds();
      storedData.routes.forEach(function(route, index) {{
        var encodedPolyline = route.overview_polyline.points;
        var path = google.maps.geometry.encoding.decodePath(encodedPolyline);
        path.forEach(function(latlng) {{
          bounds.extend(latlng);
        }});
        // Set different colors: optimal route (index 0) in blue, others in gray.
        var polyOptions = {{
          path: path,
          strokeOpacity: 0.8,
          strokeWeight: 6,
          map: map,
          strokeColor: (index === 0 ? "#1565C0" : "gray")
        }};
        var polyline = new google.maps.Polyline(polyOptions);
        if (index === 0) {{
          var mid = path[Math.floor(path.length / 2)];
          new google.maps.Marker({{
            position: mid,
            map: map,
            label: {{
              text: "Optimal Route",
              color: "white",
              fontSize: "14px",
              fontWeight: "bold"
            }}
          }});
        }}
      }});
      map.fitBounds(bounds);
    }}
    window.onload = initMap;
  </script>
</body>
</html>
"""
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".html", mode="w", encoding="utf-8")
        temp_file.write(html_content)
        temp_file.close()
        threading.Thread(
            target=lambda: webview.create_window("Optimal Route Map", temp_file.name, width=1000, height=700, resizable=True),
            daemon=True
        ).start()

# ================= Main Application with Sidebar ====================
class TransportEYEApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("TransportEYE - Admin Dashboard")
        self.geometry("1200x800")
        self.configure(bg="#0E1E2C")
        
        # Configure grid: column 0 for sidebar (fixed width), column 1 for main content.
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Sidebar frame.
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=10, fg_color="#162D3D")
        self.sidebar.grid(row=0, column=0, sticky="nswe", padx=10, pady=10)
        self.sidebar.grid_propagate(False)
        
        # Sidebar content.
        self.logo_label = ctk.CTkLabel(
            self.sidebar,
            text="🚚 TransportEYE",
            font=("Segoe UI", 24, "bold"),
            text_color="#FFFFFF"
        )
        self.logo_label.pack(pady=(20, 10))
        
        # Add navigation buttons.
        self.vehicles_button = ctk.CTkButton(self.sidebar, text="Vehicles", font=("Segoe UI", 16), command=lambda: self.update_content("vehicles"))
        self.vehicles_button.pack(pady=5, padx=10, fill="x")
        
        self.live_map_button = ctk.CTkButton(self.sidebar, text="Live Map", font=("Segoe UI", 16), command=lambda: self.update_content("live_map"))
        self.live_map_button.pack(pady=5, padx=10, fill="x")
        
        self.optimal_routes_button = ctk.CTkButton(self.sidebar, text="Optimal Routes", font=("Segoe UI", 16), command=self.show_optimal_routes)
        self.optimal_routes_button.pack(pady=5, padx=10, fill="x")
        
        # You can add additional buttons for Data Analysis, Fuel Estimation, etc.
        
        self.logout_button = ctk.CTkButton(self.sidebar, text="Logout", font=("Segoe UI", 16), fg_color="red", command=self.destroy)
        self.logout_button.pack(side="bottom", pady=20, padx=10, fill="x")
        
        # Main content area.
        self.content_frame = ctk.CTkFrame(self, corner_radius=10, fg_color="#0E1E2C")
        self.content_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        
        self.show_optimal_routes()

    def update_content(self, page):
        # For demonstration, we only implement optimal routes.
        # In a full application, you'd switch to different UIs.
        if page == "optimal_routes":
            self.show_optimal_routes()
        else:
            # Clear content and show a placeholder.
            for widget in self.content_frame.winfo_children():
                widget.destroy()
            placeholder = ctk.CTkLabel(self.content_frame, text=f"{page.title()} page not implemented.", font=("Segoe UI", 20))
            placeholder.pack(pady=20)

    def show_optimal_routes(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.route_ui = RouteOptimizationUI(self.content_frame)
        self.route_ui.pack(fill="both", expand=True)

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    app = TransportEYEApp()
    app.mainloop()
