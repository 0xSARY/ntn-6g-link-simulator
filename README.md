# 6G Non-Terrestrial Network (NTN) Link & Latency Simulator

A Python wireless link-budget and propagation simulator comparing **UAV relays**, **High-Altitude Platform Stations (HAPS)**, and **LEO Satellites** for on-demand and emergency 6G connectivity.

## Key Metrics Modeled
- **Free-Space Path Loss (FSPL):** Signal attenuation across altitude and carrier frequency (Sub-6 GHz to Ka-band).
- **Signal-to-Noise Ratio (SNR):** Thermal noise floor vs. received signal strength.
- **Shannon Channel Capacity:** Theoretical peak throughput (Mbps) per platform tier.
- **Propagation Latency:** One-way air/space transmission delay (ms).

## How to Run
```bash
python simulator.py
```
