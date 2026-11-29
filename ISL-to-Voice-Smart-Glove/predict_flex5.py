import spidev
import time
import joblib
import numpy as np
from collections import deque
from pathlib import Path

MODEL_PATH = Path("flex5_model.pkl")
WINDOW_SIZE = 15
SAMPLE_INTERVAL = 0.02
STABLE_PREDICTIONS = 3

ISL_LABELS = {
    "straight": "seedhi",
    "slight": "thodi mudi",
    "half": "aadhi mudi",
    "full": "poori mudi",
    "tap": "dabaya"
}


def extract_features(values):
    return [
        np.mean(values),
        np.std(values),
        np.min(values),
        np.max(values)
    ]


def read_flex(spi):
    adc = spi.xfer2([1, (8 << 4), 0])
    return ((adc[1] & 3) << 8) + adc[2]


def main():
    if not MODEL_PATH.exists():
        print(f"Error: Model file '{MODEL_PATH}' not found. Run train_flex5.py first.")
        return

    model = joblib.load(MODEL_PATH)

    spi = spidev.SpiDev()
    spi.open(0, 0)
    spi.max_speed_hz = 1350000

    window = deque(maxlen=WINDOW_SIZE)
    recent_preds = deque(maxlen=STABLE_PREDICTIONS)
    last_announced = None

    print("\n===== REAL-TIME ISL GESTURE PREDICTION =====")
    print("Press Ctrl+C to stop.\n")

    try:
        while True:
            start = time.monotonic()
            val = read_flex(spi)
            window.append(val)

            if len(window) == WINDOW_SIZE:
                features = np.array([extract_features(list(window))])
                pred = model.predict(features)[0]
                recent_preds.append(pred)

                if (
                    len(recent_preds) == STABLE_PREDICTIONS
                    and len(set(recent_preds)) == 1
                    and pred != last_announced
                ):
                    hindi_label = ISL_LABELS.get(pred, pred)
                    print(f"Gesture: {pred.upper()} -> Hindi: {hindi_label}")
                    last_announced = pred

            elapsed = time.monotonic() - start
            time.sleep(max(0, SAMPLE_INTERVAL - elapsed))
    except KeyboardInterrupt:
        print("\nPrediction stopped by user.")
    finally:
        spi.close()
        print("SPI connection closed.")


if __name__ == "__main__":
    main()
