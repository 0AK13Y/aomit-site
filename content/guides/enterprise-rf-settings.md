---
title: Enterprise RF Settings
summary: Quick-reference RF design targets for high-density offices, location tracking, and stadiums.
section: guides
order: 1
---

## Let Me Save You Some Time

Design targets I use for predictive and validation surveys.

| Target | High-density office | Location tracking | Stadium |
|---|---|---|---|
| Primary RSSI | -65 dBm | -62 dBm | -67 dBm |
| Secondary RSSI | -72 dBm | -67 dBm | -72 dBm |
| SNR (2.4/5GHz) | 25 dB | 25 dB | 15 dB |
| SNR (6GHz) | 35 dB | 35 dB | 25 dB |
| RTT | 200 ms | 200 ms | 400 ms |
| Channel width | 20 MHz | 20 MHz | 20 MHz |
| Minimum data rate | 24 Mbps | 12 Mbps | 12 Mbps |
| Coverage overlap | 15-20% | 20% | 10% |
| Max radio power (predictive) | 20 dBm | 20 dBm | 25 dBm |

**Notes**

- 20 MHz channels assume high-density AP placement to prevent co-channel interference (CCI).
- High-density office: plan for 1 AP per 800-1,000 sq ft. Building floor plans may push density higher.
- Location tracking: a minimum of 3 access points within 70 feet of each other for triangulation.
