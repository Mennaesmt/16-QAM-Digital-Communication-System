import numpy as np
from scipy.signal import fftconvolve

TX_FILE = "tx_data.bin"
RX_FILE = "rx_data.bin"

tx = np.unpackbits(np.fromfile(TX_FILE, dtype=np.uint8)).astype(np.int8)
rx = np.unpackbits(np.fromfile(RX_FILE, dtype=np.uint8)).astype(np.int8)
print("TX bits:", len(tx), "| RX bits:", len(rx))

W = 100_000                      # segment length
txpm = 2.0 * tx - 1              # 0/1 -> -1/+1

for s in range(0, len(rx) - W + 1, W):
    seg = 2.0 * rx[s:s + W] - 1
    corr = fftconvolve(txpm, seg[::-1], mode="valid")
    q = int(np.argmax(corr))     # where this RX segment matches inside TX
    score = corr[q] / W
    est_ber = (1 - score) / 2    # score = 1 - 2*BER
    print(f"seg {s:>8} | delay {q - s:>7} | byte-aligned: {(q - s) % 8 == 0} | est. BER {est_ber:.5f}")