# Hardware Wiring Documentation

## 1. Raspberry Pi 4 Power

Physical Pin 1 -> Breadboard positive rail (3.3V)
Physical Pin 6 -> Breadboard negative rail (GND)

Check whether the breadboard power rails are split.
If they are split, connect the corresponding sections
using jumper wires.

## 2. Flex Sensor Voltage Divider

Flex sensor terminal 1 -> 3.3V
Flex sensor terminal 2 -> MCP3008 CH0 signal row

10k resistor terminal 1 -> MCP3008 CH0 signal row
10k resistor terminal 2 -> GND

All three connections at the signal junction must
share the same electrically connected row.

## 3. MCP3008 Pin Connections

Pin 16 VDD -> 3.3V
Pin 15 VREF -> 3.3V
Pin 14 AGND -> GND
Pin 13 CLK -> Raspberry Pi GPIO11
Pin 12 DOUT -> Raspberry Pi GPIO9
Pin 11 DIN -> Raspberry Pi GPIO10
Pin 10 CS -> Raspberry Pi GPIO8
Pin 9 DGND -> GND
Pin 1 CH0 -> Flex sensor output

## 4. Communication

MCP3008 communicates with Raspberry Pi using SPI.

SPI connections:

- SCLK -> Clock
- MOSI -> Master Out Slave In
- MISO -> Master In Slave Out
- CE0  -> Chip Select

## 5. Voltage Divider Formula

$$V_{out} = V_{in} \times \frac{R_{fixed}}{R_{flex} + R_{fixed}}$$

For our circuit:

- $V_{in} = 3.3\text{V}$
- $R_{fixed} = 10\text{k}\Omega$
- $R_{flex} = \text{Flex sensor resistance}$

As flex resistance changes, output voltage changes.

MCP3008 converts this analog voltage into a
10-bit digital value from 0 to 1023.

> **Note:** With the flex sensor connected to 3.3V and the 10kΩ resistor connected to GND, increasing flex resistance causes the output voltage to decrease. Always verify actual sensor readings rather than assuming bending increases the ADC value.
