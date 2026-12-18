# 16-QAM Digital Communication System (GNU Radio)

## Overview
A complete digital communication system in GNU Radio that transmits an audio signal using 16-QAM over a simulated AWGN channel with adjustable noise. Performance is evaluated by computing the Bit Error Rate (BER) in Python.

## Files
| File | Description |
|---|---|
| `communicatio_system.grc` | GNU Radio Companion flowgraph |
| `communicatio_system.py` | Python script generated from the flowgraph |
| `ber_check.py` | Compares transmitted and received bits and computes BER |
| `find_delay.py` | Finds the TX/RX delay using cross-correlation |
| `audio.wav` | Input audio (mono) |

## System Description
**Transmitter:** WAV File Source -> Throttle -> Float to Char (8-bit) -> 16-QAM Constellation Modulator (RRC pulse shaping, roll-off 0.35, 4 samples/symbol).

**Channel:** Channel Model (AWGN) with a `Noise Voltage` slider (0 to 1).

**Receiver:** Symbol Sync (Gardner TED) -> Constellation Decoder -> Skip Head -> Unpack K Bits (4) -> Pack K Bits (8) -> Char to Float -> Band-pass Filter (300-3400 Hz) -> Audio Sink.

**Visualization:** Time sink, frequency sinks, and constellation sinks (before the channel, after the channel, and after synchronization).

## Requirements
- GNU Radio 3.10 (with PyQt5)
- Python 3
- NumPy
- SciPy (used by `find_delay.py`)

## How to Run
1. Open `communicatio_system.grc` in GNU Radio Companion (or run the `.py`).
2. Update the path of `audio.wav` in the WAV File Source block.
3. Update the paths of the two File Sink blocks (`tx_data.bin`, `rx_data.bin`).
4. Set `Noise Voltage`, run for a few seconds, then stop.
5. Run `python find_delay.py` to estimate the TX/RX delay (ignore the first segment). A constant negative delay of -N means RX leads TX by N bits: set `d = N` in `ber_check.py`.
6. Run `python ber_check.py` in the folder containing the recorded files.

## BER Measurement
- TX bytes are recorded after `Float To Char`.
- RX bytes are recorded after `Pack K Bits (k=8)`.
- `ber_check.py` unpacks both files into bits, shifts RX by the measured delay, skips the first 100,000 bits (synchronizer lock period), and counts mismatches.
- The delay (`d` in `ber_check.py`) was measured with cross-correlation and may change from run to run, so it should be re-measured for each new recording.

## Results (Noise Voltage = 0)
- 0 errors out of 1,725,120 bits (BER = 0)
- Constant TX/RX delay of 64 bits across the whole recording (no slips)
- Reception was byte-aligned and the recovered audio was clear
- The first 100,000 bits were excluded to allow the Symbol Sync to lock