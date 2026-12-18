import numpy as np

# File Sink blocks
TX_FILE = r"C:\Users\menna\Downloads\tx_data.bin"   # transmitted 
RX_FILE = r"C:\Users\menna\Downloads\rx_data.bin"   # received

# Convert from bytes to bits
tx = np.unpackbits(np.fromfile(TX_FILE, dtype=np.uint8))
rx = np.unpackbits(np.fromfile(RX_FILE, dtype=np.uint8))

# Alignment: RX leads TX by 64 bits (measured with cross-correlation),
# so tx[i] corresponds to rx[i + 64]
d = 64
rx = rx[d:]

# Ignore the first 100,000 bits (Symbol Sync lock period)
SKIP = 100_000
n = min(len(tx), len(rx)) - SKIP

# Count bit errors
errors = np.count_nonzero(tx[SKIP:SKIP + n] != rx[SKIP:SKIP + n])
print("Errors:", errors, "out of", n, "bits")
print("BER =", errors / n)
