# ThreatAtlas

ThreatAtlas is a Python-based cyber threat intelligence and visualization platform designed to identify, collect, analyze, and geographically display suspicious IP addresses worldwide.

## Global Threat Map

An interactive Grafana dashboard displaying the geographical distribution and concentration of reported suspicious IP addresses worldwide.

![Global Threat Map](https://github.com/the-angry-mob/CyberThreatMap/blob/main/images/graph.png)

## Features

- Automated threat intelligence collection using the AbuseIPDB API.
- IP geolocation enrichment using AlienVault OTX.
- Multithreaded processing for faster data collection.
- IPv4 and IPv6 support.
- MySQL database integration.
- Interactive global threat map using Grafana.
- Color-coded threat concentration and dynamic marker sizing.
- Custom data aggregation and visualization logic.

## System Architecture

The following diagram illustrates the complete data pipeline, from threat intelligence collection to geographical visualization.

![System Architecture](https://github.com/the-angry-mob/CyberThreatMap/blob/main/images/structure.png)

## Database

MySQL is used to store suspicious IP addresses and their associated geographical information, including countries, cities, latitudes and longitudes.

![MySQL Database](https://github.com/the-angry-mob/CyberThreatMap/blob/main/images/sql_image.png)

## Technologies

- **Language:** Python
- **Database:** MySQL
- **Visualization:** Grafana
- **Threat Intelligence:** AbuseIPDB and AlienVault OTX
- **Other:** REST APIs, SQL and Multithreading
