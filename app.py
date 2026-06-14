from flask import Flask, render_template_string
import requests
import folium

app = Flask(__name__)

@app.route('/')
def home():

    # Get location using IP
    response = requests.get("http://ip-api.com/json/")
    data = response.json()

    latitude = data['lat']
    longitude = data['lon']
    city = data['city']
    country = data['country']
    ip = data['query']

    # Create map
    my_map = folium.Map(
        location=[latitude, longitude],
        zoom_start=10
    )

    # Add marker
    folium.Marker(
        [latitude, longitude],
        popup=f"{city}, {country}"
    ).add_to(my_map)

    map_html = my_map._repr_html_()

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Geolocation Tracker</title>
    </head>
    <body>
        <h1>Geolocation Tracker</h1>

        <h3>Location Information</h3>

        <p><b>IP Address:</b> {ip}</p>
        <p><b>City:</b> {city}</p>
        <p><b>Country:</b> {country}</p>
        <p><b>Latitude:</b> {latitude}</p>
        <p><b>Longitude:</b> {longitude}</p>

        {map_html}
    </body>
    </html>
    """

    return render_template_string(html)

if __name__ == '__main__':
    app.run(debug=True)