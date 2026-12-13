---
title: Wi-Fi 6E Advancements
summary: What Wi-Fi 6 and 6E actually change, and what to plan for (coverage, PoE, uplinks) before you upgrade.
section: blogs
order: 6
---

## What Makes Wi-Fi 6 (802.11ax) Better Than Wi-Fi 5 (802.11ac)

IEEE 802.11ax, also known as Wi-Fi 6, is designed to theoretically support data rates of up to 10 Gbps. That rate comes from a combination of factors.

**Orthogonal Frequency Division Multiple Access (OFDMA):** a multiple access technique that lets several devices transmit at the same time on different subcarriers. It lets the access point (AP) use the available bandwidth efficiently and improves the overall data rate.

**1024-QAM:** the next major improvement is in the encoding used for AP-to-station communication, which increases from 256-QAM (Quadrature Amplitude Modulation) to 1024-QAM. That means less fragmentation between wired and wireless communication and greater throughput.

**Target Wake Time (TWT):** also introduced in Wi-Fi 6, TWT lets devices schedule their wake-up times to conserve power.

The higher-order modulation requires a higher signal-to-noise ratio (SNR) to transmit accurately, so it may not perform as well in environments with heavy interference. It can also be more sensitive to channel impairments such as fading and multipath distortion, which affect the data rate.

## What Makes Wi-Fi 6E So Good

Wi-Fi 6E is an extension of 802.11ax that adds support for the 6GHz band, spectrum dedicated to unlicensed use and newly opened to Wi-Fi networks. In my opinion, the IEEE should have created a new standard name to prevent future confusion.

The main advantage of Wi-Fi 6E is the additional spectrum. The 6GHz band is much larger than the 2.4GHz and 5GHz bands, so it can support more devices and higher data rates. There's also a reduction in management beacon frames for 6E. WPA3 is required for Wi-Fi 6E, which is great for security, since WPA2 with a PSK can be cracked by a script kiddie in less than 20 minutes. Another change for the packet sniffers out there: all BSSIDs are advertised in a single beacon frame, which significantly reduces management overhead that can easily consume 20% of total throughput with just three BSSIDs.

The 6GHz band is also less crowded than 2.4GHz and 5GHz, so it's less prone to interference and gives a more reliable connection. This is most noticeable in dense AP deployments, where wider channels (80MHz and up) become practical thanks to the 1200MHz of unlicensed spectrum the FCC approved.

Overall, the main advantage of Wi-Fi 6E is the extra spectrum and capacity, which allow higher data rates and more reliable connections. It's especially useful in crowded environments with high bandwidth demand, such as public venues and office buildings.

## Final Thoughts

The positives definitely support upgrading to Wi-Fi 6E, but there are considerations to take into account.

- **Coverage:** 6GHz doesn't propagate as far as 5GHz. If you're doing a one-for-one AP replacement, make sure the existing APs aren't already at max power; my testing showed a radio power increase of 3 to 5 dBm was needed. I wouldn't try to cover more than 1,200 square feet per access point.
- **Power:** most vendors keep backward compatibility and support for IoT devices still on 2.4GHz, so the majority of high-end, high-density APs need about 60 watts of PoE. Alternatively, you can disable features like USB ports or the 2.4GHz radio to stay on existing 30-watt PoE switches. Some vendors also support PoE on both Ethernet ports through LAG.
- **Uplinks and upstream throughput:** to get the most out of the AP, review your firewall and switch throughput limits. I recommend a 5 Gigabit uplink, or two 2.5 Gigabit ports, for high-density APs. The theoretical 10 Gbps is unrealistic for most budgets, and you're unlikely to reach it.
