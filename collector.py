import os
import paho.mqtt.client as mqtt
import mysql.connector

db = mysql.connector.connect(
    host="mysql",
    user="ralfs",
    password=os.environ["MYSQL_PASSWORD"],
    database="ralfs_db"
)

cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS readings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    temperature FLOAT,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")
db.commit()

def on_connect(client, userdata, flags, reason_code, properties):
    client.subscribe("sensors/temperature")

def on_subscribe(client, userdata, mid, reason_codes, properties):
    print("Ready to receive data", flush=True)

def on_message(client, userdata, msg):
    try:
        value = float(msg.payload.decode())
    except ValueError:
        return

    db.ping(reconnect=True)
    cursor.execute(
        "INSERT INTO readings (temperature) VALUES (%s)",
        (value,)
    )
    db.commit()
    print("Saved:", value, flush=True)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_subscribe = on_subscribe
client.on_message = on_message
client.connect("mosquitto", 1883)
client.loop_forever()
