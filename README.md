# IoT Data Collection Project

## Description
This project collects temperature data using
MQTT and stores it automatically in MySQL.

## Components
- Ubuntu Virtual Machine
- SSH remote connection
- Mosquitto MQTT Broker
- MySQL Database
- Python Data Collector
- Docker Compose

## Installation
Generate local database passwords:
umask 077
printf 'MYSQL_ROOT_PASSWORD=%s\nMYSQL_PASSWORD=%s\n' "$(openssl rand -hex 16)" "$(openssl rand -hex 16)" > .env

Start the system:
sudo docker compose up -d --build

Check containers:
sudo docker compose ps

## Testing
Publish simulated temperature data:
mosquitto_pub -h 127.0.0.1 -p 1884 -t sensors/temperature -m "25.5"

## Results
All three containers started successfully.
Four simulated temperature readings were
successfully stored in the MySQL database.

## Ports
MQTT: 1884
MySQL: 3307
SSH: 22
