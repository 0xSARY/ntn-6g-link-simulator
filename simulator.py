import math

SPEED_OF_LIGHT = 3e8  # m/s
BOLTZMANN_K = 1.38e-23  # J/K
TEMP_K = 290  # Standard noise temperature (Kelvin)


def free_space_path_loss_db(distance_m: float, freq_ghz: float) -> float:
  """Calculates Free-Space Path Loss (FSPL) in dB."""
  freq_hz = freq_ghz * 1e9
  fspl = (4 * math.pi * distance_m * freq_hz / SPEED_OF_LIGHT) ** 2
  return 10 * math.log10(fspl)


def simulate_ntn_platform(
    name: str, altitude_km: float, freq_ghz: float, tx_power_dbm: float,
    tx_gain_dbi: float, rx_gain_dbi: float, bandwidth_mhz: float
):
  distance_m = altitude_km * 1000
  fspl_db = free_space_path_loss_db(distance_m, freq_ghz)
  rx_power_dbm = tx_power_dbm + tx_gain_dbi + rx_gain_dbi - fspl_db

  noise_watts = BOLTZMANN_K * TEMP_K * (bandwidth_mhz * 1e6)
  noise_dbm = 10 * math.log10(noise_watts) + 30
  snr_db = rx_power_dbm - noise_dbm
  snr_linear = 10 ** (snr_db / 10)

  # Shannon-Hartley capacity (Mbps) and one-way propagation latency (ms)
  capacity_mbps = bandwidth_mhz * math.log2(1 + max(snr_linear, 0))
  latency_ms = (distance_m / SPEED_OF_LIGHT) * 1000

  return {
      "Platform": name,
      "Altitude (km)": altitude_km,
      "Path Loss (dB)": round(fspl_db, 2),
      "SNR (dB)": round(snr_db, 2),
      "Max Throughput (Mbps)": round(capacity_mbps, 2),
      "One-Way Latency (ms)": round(latency_ms, 2),
  }


if __name__ == "__main__":
  platforms = [
      simulate_ntn_platform("UAV Relay (Drone)", 1.5, 3.5, 30, 8, 5, 20),
      simulate_ntn_platform("HAPS (Stratospheric)", 20.0, 28.0, 43, 25, 15, 100),
      simulate_ntn_platform("LEO Satellite", 550.0, 20.0, 50, 35, 30, 250),
  ]

  print(
      f"{'Platform':<22} | {'Alt(km)':<8} | {'FSPL(dB)':<9} | {'SNR(dB)':<8} | {'Throughput':<12} | {'Latency'}"
  )
  print("-" * 80)
  for p in platforms:
    print(
        f"{p['Platform']:<22} | {p['Altitude (km)']:<8} | {p['Path Loss (dB)']:<9} | {p['SNR (dB)']:<8} | {p['Max Throughput (Mbps)']:<8} Mbps | {p['One-Way Latency (ms)']} ms"
    )
