**Geolocation Tracker Project**

**Project Description**
This project is a Python-based geolocation tracker that detects the user’s location using their IP address and displays it on an interactive map.

**Technologies Used**
Python
Flask
Requests
Folium

**Project Setup Instructions**
Install Python on your system
Open VS Code and create a new project folder
Create a file named app.py inside the folder
Open terminal in VS Code

**Install Required Libraries**
Run the following command
pip install flask requests folium

**How to Run the Project**
Open terminal in VS Code
Run the command
python app.py
After running the server, open browser
Go to [http://127.0.0.1:5000](http://127.0.0.1:5000)

**Project Working Procedure**
The application sends a request to an IP geolocation API
The API returns location data such as IP, city, country, latitude, and longitude
The data is processed in Python
Folium library generates an interactive map
A marker is placed on the detected location
The result is displayed in the browser

**Output Description**
Displays IP address of the user
Displays city and country information
Displays latitude and longitude
Shows an interactive map with location marker

**Conclusion**
This project demonstrates how to use Python for fetching geolocation data using an IP address and visualizing it on a map using Folium.
