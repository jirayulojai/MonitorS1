import sys
from turtledemo.nim import COLOR

from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout
from PySide6.QtGui import QColor, QPalette
from PySide6.QtCore import QTimer, QTime, Qt
import requests
import json

# Replace with your token retrieval logic
# For example, using a login mutation to get a JWT token
# or getting it from your API provider's dashboard
TOKEN = "eyJraWQiOiJhcC1zb3V0aGVhc3QtMS1wcm9kLTAiLCJhbGciOiJFUzI1NiJ9.eyJzdWIiOiJqaXJheXUubG9AYWVyb3RoYWkuY28udGgiLCJpc3MiOiJhdXRobi1hcC1zb3V0aGVhc3QtMS1wcm9kIiwiZGVwbG95bWVudF9pZCI6IjIzMTUiLCJ0eXBlIjoidXNlciIsImV4cCI6MTc1ODk1ODAzNSwiaWF0IjoxNzU2MzY2MDM1LCJqdGkiOiJjNGYyYmNiNy02ZTk5LTQ1MTUtYjFlMi1lODRiMTMwMjI5NTAifQ.L9o1lindPRslgw8K6Z-zzfMb1mlublgPLpoETrhNPVfXDqIF1iNVTz8L3ooqbe2xZaG7SSTVEPUk6B5hFmU-Bg"

# Define the GraphQL endpoint and the token
api_url = "https://apse1-2002.sentinelone.net/web/api/v2.1/unifiedalerts/graphql"
headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
}

# Define your GraphQL query
query = """
    query GetCriticalEDRAlerts {
  alerts(filters: [
    {
      fieldId: "severity",
      stringEqual: {
        value: "CRITICAL"
      }
    },
    {
     fieldId: "status",
     stringEqual: {
        value: "NEW"
     }
    },
    {
      fieldId: "detectionProduct",
      stringIn: {
        values: ["EDR"]
      }
    }
  ]) {

    totalCount
  }
}
"""

# Package the query in a JSON payload
data = {"query": query}
a = 0

class AutoRefreshWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Monitor XDR")
        self.setGeometry(100, 100, 400, 150)

        # Create a layout and a label
        layout = QVBoxLayout()
        self.time_label = QLabel("รอผลการตรวจสอบ...", self)
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("font-size: 24px;")

        palette = self.palette()
        if(a > 0):
            palette.setColor(QPalette.ColorRole.Window, QColor("red"))
        else:
            palette.setColor(QPalette.ColorRole.Window, QColor("green"))

        self.setPalette(palette)
        self.setAutoFillBackground(True)

        layout.addWidget(self.time_label)
        self.setLayout(layout)

        # Set up the QTimer
        self.timer = QTimer(self)
        #self.timer.setInterval(1000)  # Interval in milliseconds (1000 ms = 1 second)

        # Connect the timer's timeout signal to the update function
        self.timer.timeout.connect(self.update_time)


        # Start the timer
        self.timer.start()


    def update_time(self):
        """This function will be called every second by the QTimer."""
        current_time = QTime.currentTime()
        #self.time_label.setText(current_time.toString("hh:mm:ss")
        print("Time updated:", current_time.toString("hh:mm:ss"))

        try:
            # Make the POST request to the GraphQL API
            response = requests.post(api_url, headers=headers, data=json.dumps(data))
            response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)

            # Parse and print the JSON response
            result = response.json()
            print(json.dumps(result['data']['alerts']['totalCount'], indent=2))
            palette = self.palette()
            if(result['data']['alerts']['totalCount'] > 0):
                a=1
                palette.setColor(QPalette.ColorRole.Window, QColor("red"))
                self.time_label.setText("Critical ตรวจสอบและแจ้งผู้ดูแลระบบ")
            else:
                a=0
                palette.setColor(QPalette.ColorRole.Window, QColor("green"))
                self.time_label.setText("สถานะปกติ")

            self.setPalette(palette)
            self.setAutoFillBackground(True)

            self.timer.setInterval(60000) # Interval in milliseconds (1000 ms = 1 second)

        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")



if __name__ == "__main__":
    app = QApplication(sys.argv)
    #window = ColoredWindow()
    window = AutoRefreshWindow()
    window.show()
    sys.exit(app.exec())