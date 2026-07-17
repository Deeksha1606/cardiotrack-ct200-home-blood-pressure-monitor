# CardioTrack CT-200 Home Blood Pressure Monitor — Technical & User Manual

# Device Overview

The CardioTrack CT-200 is an oscillometric, upper-arm blood pressure monitor intended for home use by adult users. It measures systolic pressure, diastolic pressure, and pulse rate, and stores up to 200 readings across two user profiles.

## Intended Use

The CT-200 is intended to non-invasively measure blood pressure and pulse rate in adults with an arm circumference of 22–42 cm.

It is not intended for use on neonates, infants, or pregnant users, and is not a diagnostic device. Readings should be interpreted by a qualified clinician.

## Indications and Contraindications

The device should not be used:

- On the arm ipsilateral to a mastectomy
- On limbs with an active intravenous line
- On users with severe arrhythmia without clinician guidance

Oscillometric measurement may be unreliable in these situations.

# Physical and Electrical Specifications

## General Specifications

| Parameter | Value |
|-----------|-------|
| Measurement method | Oscillometric |
| Pressure range | 0–299 mmHg |
| Pulse range | 40–199 bpm |
| Accuracy (pressure) | ±3 mmHg |
| Accuracy (pulse) | ±5% |
| Power source | 4×AA batteries or 6V DC adapter |
| Display | Backlit LCD |

#### Battery Life Under Typical Use

Under normal usage (three measurements per day), four AA alkaline batteries provide approximately **250 measurement cycles** before replacement.

This value was revised downward after extended field testing.

A low-battery icon appears once battery capacity falls below **10%**.

## Cuff Specifications

The standard cuff fits arm circumferences of **22–32 cm**.

A large cuff (CT200-LC) supports **32–42 cm** and must be ordered separately.

Using the wrong cuff size produces inaccurate readings.

# Device Operation

## Powering On and Profile Selection

Press and hold the power button for **1 second**.

Use the profile button to choose **User 1** or **User 2**.

Measurements are stored under the currently selected profile.

## Cuff Inflation Sequence

The cuff inflates initially to **180 mmHg**.

If no pulse is detected, inflation continues in **30 mmHg increments** until **299 mmHg**.

This increment was reduced from **40 mmHg** to improve pulse detection reliability during field testing.

Deflation occurs in approximately **3 mmHg** steps.

## Result Display and Classification

The display shows:

- Systolic pressure
- Diastolic pressure
- Pulse rate
- Blood pressure classification

Classification:

1. Normal
2. Elevated
3. Hypertension Stage 1
4. Hypertension Stage 2
5. Hypertensive Crisis

## Auto Shutoff

The device powers off:

- After **60 seconds** on the home screen
- After **3 minutes** on the measurement screen

# Alarms and Safety Behavior

## Overpressure Protection

If cuff pressure exceeds **299 mmHg**, or exceeds **300 mmHg for more than 3 seconds**, the emergency valve opens and deflates the cuff within **2 seconds**.

## Error Codes

| Code | Meaning | Device Behavior |
|------|---------|-----------------|
| E1 | Cuff disconnected | Abort measurement |
| E2 | Motion artifact | Abort and retry |
| E3 | Overpressure | Auto-deflate within **1.5 seconds** |
| E4 | Low battery | Abort measurement |
| E5 | Internal sensor fault | Disable measurements |
| E6 | Bluetooth sync failure | Displays E6 during next sync attempt but does not affect measurement |

## Alarm Thresholds

Audible alarms are available only for **E1–E6**.

The **E3 overpressure alarm cannot be disabled**.

# Data Management

## Local Storage

Stores **100 readings per user profile**.

When memory becomes full, the oldest reading is overwritten automatically.

## Bluetooth Sync

Supports Bluetooth Low Energy.

Data sync occurs automatically when the mobile application is connected.

## Data Export

Beginning with firmware **1.4**, the companion application can export readings as a CSV file.

The export contains:

- Timestamp
- User profile
- Systolic pressure
- Diastolic pressure
- Pulse
- Classification

Export requires at least one successful Bluetooth synchronization during the current session.

# Maintenance and Cleaning

## Cleaning Instructions

- Use a soft dry cloth.
- Slightly damp cloth is allowed.
- Do not immerse in water.
- Do not use alcohol or abrasive cleaners.

## Calibration

Professional recalibration is recommended every **2 years** or after a significant impact.

There is no self-calibration feature.

# Troubleshooting

## Error Codes

If an error remains after **two retries**, contact CardioTrack support.

E5 indicates an internal sensor fault requiring servicing.

## Inconsistent Readings

Possible causes:

- Incorrect cuff placement
- Talking during measurement
- Body movement
- Measuring within 30 minutes of exercise
- Caffeine
- Smoking

Rest quietly for **5 minutes** before retrying.

# Regulatory Information

## Classification

The CT-200 is classified as a **Class II medical device** and complies with applicable clinical accuracy standards for oscillometric blood pressure monitors.