import spidev
import time
import csv
from pathlib import Path

# SPI configuration
spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 1350000

# Gesture classes
gestures = ["straight", "slight", "half", "full", "tap"]
RECORD_TIME = 10
SAMPLE_INTERVAL = 0.02
DATA_DIR = Path("dataset")
DATA_DIR.mkdir(exist_ok=True)


def read_flex():
    adc = spi.xfer2([1, (8 << 4), 0])
    value = ((adc[1] & 3) << 8) + adc[2]
    return value


def main():
    print("\n===== FLEX SENSOR DATA COLLECTION =====")
    print("Total gestures:", len(gestures))
    print("Recording duration:", RECORD_TIME, "seconds")
    try:
        for gesture in gestures:
            input(f"\nPrepare {gesture.upper()} and press Enter...")
            print("Starting in:")
            for i in range(5, 0, -1):
                print(i)
                time.sleep(1)

            filename = DATA_DIR / f"{gesture}.csv"
            start = time.monotonic()
            next_sample = start
            count = 0

            with open(filename, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["timestamp", "flex"])
                print("Recording", gesture, "...")
                while time.monotonic() - start < RECORD_TIME:
                    now = time.monotonic()
                    if now >= next_sample:
                        value = read_flex()
                        writer.writerow([time.time(), value])
                        count += 1
                        next_sample += SAMPLE_INTERVAL
                    else:
                        time.sleep(max(0, next_sample - now))

            print(f"Saved {count} samples to {filename}")
    except KeyboardInterrupt:
        print("\nData collection interrupted by user.")
    finally:
        spi.close()
        print("SPI connection closed.")


if __name__ == "__main__":
    main()
