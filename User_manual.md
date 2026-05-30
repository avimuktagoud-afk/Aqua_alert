# USER_MANUAL.md

# AquaAlert User Manual

## Introduction

Welcome to AquaAlert, a smart water quality monitoring and alert system designed to monitor water conditions in real time. AquaAlert collects sensor data, analyzes water quality parameters, and sends alerts when unsafe conditions are detected.

---

## System Overview

AquaAlert monitors:

- pH Level
- Turbidity
- Water Temperature
- Water Level

The system continuously analyzes sensor readings and notifies users when values exceed safe thresholds.

---

## Features

### Real-Time Monitoring
View live water quality data through the dashboard.

### Automated Alerts
Receive notifications when water quality becomes unsafe.

### Historical Data Tracking
Monitor trends and previous sensor readings.

### User-Friendly Dashboard
Access all water quality information from a single interface.

---

## System Requirements

### Hardware Requirements

- ESP32 or Arduino Microcontroller
- pH Sensor
- Turbidity Sensor
- Temperature Sensor
- Water Level Sensor
- Stable Internet Connection

### Software Requirements

- Python 3.10+
- Google Chrome, Firefox, Edge, or Safari
- Required project dependencies

---

## Installation Guide

### Step 1: Clone the Repository

```bash
git clone https://code.swecha.org/trisha_maniar_13/aquaalert.git
cd aquaalert
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Sensors

1. Connect all sensors to the microcontroller.
2. Verify wiring connections.
3. Configure calibration settings if required.

### Step 4: Run the Application

```bash
python app.py
```

---

## Dashboard Usage

### Home Screen

The dashboard displays:

- Current pH Value
- Turbidity Level
- Water Temperature
- Water Level Status
- Active Alerts

### Monitoring Data

Sensor readings update automatically in real time.

---

## Alert System

The system generates alerts when:

| Condition | Alert Trigger |
|-----------|--------------|
| Low Water Level | Water level below threshold |
| High Turbidity | Turbidity exceeds safe limit |
| Unsafe pH | pH outside acceptable range |
| Sensor Failure | Sensor stops responding |

---

## Water Quality Metrics

### pH Level

| Range | Status |
|---------|---------|
| 6.5 - 8.5 | Safe |
| Below 6.5 | Acidic |
| Above 8.5 | Alkaline |

### Turbidity

Lower turbidity values generally indicate cleaner water.

### Temperature

Water temperature can affect water quality and aquatic life.

### Water Level

Tracks available water quantity and storage conditions.

---

## Troubleshooting

### No Sensor Data Displayed

Possible Causes:

- Sensor disconnected
- Incorrect wiring
- Microcontroller not powered

Solutions:

- Verify sensor connections.
- Restart the system.
- Check power supply.

### Alerts Not Working

Possible Causes:

- Network issue
- Notification service unavailable

Solutions:

- Verify internet connection.
- Restart the application.

### Dashboard Not Loading

Possible Causes:

- Backend server not running
- Browser issue

Solutions:

- Start the backend server.
- Refresh the browser.

---

## Maintenance

Regularly:

- Clean sensors.
- Recalibrate sensors.
- Check hardware connections.
- Update software dependencies.

---

## Best Practices

- Follow sensor installation guidelines.
- Protect electronic components from water exposure.
- Monitor alerts regularly.
- Perform periodic system maintenance.

---

## Frequently Asked Questions

### How often are readings updated?

Sensor readings update in real time based on the configured interval.

### Can AquaAlert work offline?

Basic monitoring can work locally, but alerts and remote access require internet connectivity.

### Can additional sensors be added?

Yes. AquaAlert can be extended to support compatible sensors.

---

## Support

For technical assistance, contact the AquaAlert maintainers through the project repository.

---

## Version Information

**Document Version:** 1.0  
**Project:** AquaAlert  
**Last Updated:** May 2026