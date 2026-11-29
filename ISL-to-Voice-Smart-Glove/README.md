# ISL-to-Voice Smart Glove

## Overview

An IoT and Machine Learning based prototype designed
to recognize finger-bending patterns using a flex sensor
and Raspberry Pi 4.

The system reads sensor values through an MCP3008 ADC,
collects gesture data, trains an SVM classifier, and
predicts gestures in real time.

The recognized classes are mapped to Hindi labels.

## Technologies Used

- Python
- Raspberry Pi 4
- Flex Sensor
- MCP3008 ADC
- SPI Communication
- NumPy
- Pandas
- Scikit-learn
- Support Vector Machine (SVM)
- Joblib

## Hardware Components

1. Raspberry Pi 4
2. Flex Sensor
3. MCP3008 ADC
4. 10k Ohm Resistor
5. Breadboard
6. Jumper Wires

## Project Structure

```text
ISL-to-Voice-Smart-Glove/
|
|-- dataset/
|   |-- .gitkeep
|-- docs/
|   |-- wiring.md
|-- collect_flex5.py
|-- train_flex5.py
|-- predict_flex5.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## Hardware Connections

### Flex Sensor and Voltage Divider

- One flex sensor terminal -> 3.3V
- Other flex sensor terminal -> MCP3008 CH0
- 10k resistor first terminal -> same CH0 row
- 10k resistor second terminal -> GND

The flex sensor and fixed resistor form a
voltage divider.

### MCP3008 to Raspberry Pi 4

| MCP3008 | Raspberry Pi |
|---------|--------------|
| VDD     | 3.3V         |
| VREF    | 3.3V         |
| AGND    | GND          |
| DGND    | GND          |
| CLK     | GPIO11       |
| DOUT    | GPIO9        |
| DIN     | GPIO10       |
| CS      | GPIO8        |
| CH0     | Flex output  |

## Software Setup

Create a virtual environment:

```bash
python3 -m venv islenv
```

Activate it:

```bash
source islenv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Enable SPI using:

```bash
sudo raspi-config
```

Navigate to:

`Interface Options -> SPI -> Enable`

## Step 1: Collect Training Data

```bash
python collect_flex5.py
```

The program records five classes:

- straight
- slight
- half
- full
- tap

Each class is recorded for 10 seconds.

## Step 2: Train the Model

```bash
python train_flex5.py
```

The training script:

1. Loads CSV files.
2. Creates windows of 15 sensor readings.
3. Extracts statistical features.
4. Trains an SVM classifier.
5. Evaluates model performance.
6. Saves the trained model.

Model file: `flex5_model.pkl`

## Step 3: Real-Time Prediction

```bash
python predict_flex5.py
```

The program reads sensor values, extracts features,
predicts gestures, and prints output only when
a new stable gesture is detected.

## Gesture Mapping

| Class | Hindi Label |
|-------|-------------|
| straight | seedhi |
| slight | thodi mudi |
| half | aadhi mudi |
| full | poori mudi |
| tap | dabaya |

## Working Pipeline

```text
Flex Sensor
     |
Voltage Divider
     |
Analog Voltage
     |
MCP3008 ADC
     |
SPI Communication
     |
Raspberry Pi 4
     |
Feature Extraction
     |
SVM Classifier
     |
Gesture Prediction
     |
Hindi Text Output
```

## Future Scope

- Integrate multiple flex sensors.
- Integrate MPU6050 for hand movement detection.
- Recognize more ISL gestures.
- Add text-to-speech output.
- Develop a complete wearable glove.

## Current Limitations

This is an early prototype using one flex sensor.
It classifies experimental finger-bending patterns
and does not yet recognize complete ISL signs.

The MPU6050 and voice output are planned extensions.
