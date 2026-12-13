---
title: Wi-Fi for Beginners
summary: Frequencies, channels, signal strength, SNR, and a practical checklist for "why isn't the Wi-Fi working?"
section: blogs
order: 7
---

## What Is Wi-Fi

Wi-Fi is a technology that lets devices connect to a network, and through it the internet, wirelessly using radio waves. It works through a wireless router or access point (AP), which sends and receives data over the air using a series of antennas.

To connect, you first need to be in range of an access point. APs transmit on specific frequency ranges, usually the 2.4GHz, 5GHz, or 6GHz bands.

On a given channel, an AP works like a hub: only one device can transmit at a time. APs and clients use carrier sense multiple access with collision avoidance (CSMA/CA) to share the medium. It lets a device detect when others are using the channel and avoid transmitting at the same time.

## What Is a Frequency

Electromagnetic waves, such as radio waves, are characterized by their frequency. Different frequencies have different properties and suit different purposes. Low-frequency radio waves (535kHz to 1605kHz), like those used for AM radio, travel long distances and penetrate solid objects, but they aren't efficient at carrying data. High-frequency radio waves, like those used for Wi-Fi, carry far more data, but they don't travel as far and are more affected by obstacles.

## Wi-Fi Frequency Bands

The Wi-Fi Alliance has done a tremendous job standardizing the wireless technologies we've come to rely on, including the frequencies and channels, so we don't have vendor interoperability issues. There are three primary bands in use today, oldest to newest:

- **2.4GHz:** the most common band for Wi-Fi, used by laptops, smartphones, tablets, and smart home devices. It's crowded and prone to interference from other devices such as Bluetooth and microwaves. Disable it when possible.
- **5GHz:** generally less crowded than 2.4GHz and typically used by devices that need higher data rates, such as gaming consoles and streaming devices. It's attenuated more by physical barriers such as walls and floors, which affects range.
- **6GHz:** the newest band, opened for Wi-Fi in 2020-2021 and used by Wi-Fi 6E and later devices. It's much larger than the 2.4GHz and 5GHz bands, so it supports more devices and higher data rates. Because it's the highest frequency of the three, it has the shortest range and is the most affected by walls and obstacles. Not every device supports it yet, but it will be the go-to band going forward.

## What Is a Wireless Channel

In Wi-Fi networks, channels separate networks from one another. Think of a channel as a specific slice within a frequency band. It's important that neighboring access points are assigned different channels to prevent interference between them. Different Wi-Fi standards and bands offer different numbers of channels.

## Why Channel Separation Matters

Channel separation prevents interference between networks. Interference happens when two or more devices transmit on the same frequency at the same time and their signals collide. The results are lower data rates, dropped connections, and poor quality.

A common term when troubleshooting wireless is **SNR**, signal-to-noise ratio. SNR measures the strength of the signal relative to the background noise on the channel, expressed in decibels (dB). It's calculated as received signal strength minus the noise floor.

SNR determines how well a receiver can detect and decode the signal. A higher SNR lets the receiver distinguish the signal from the noise and improves reliability.

**Example:** if your received signal from the nearest AP is -67dBm and the noise floor is -92dBm, your SNR is 25dB, which is very good. 25dB or better is the common target for VoIP.

Indoor APs commonly transmit anywhere from 9dBm to 30dBm. A good wireless design, or statically assigned transmit power, prevents connectivity issues. **More power is not better.**

## What Is a Good Connection

In general, a signal of -65dBm or stronger is considered good for wireless voice, typically enough for reliable calls without drops or significant delay. That isn't always achievable, but anything weaker than about -72dBm and you'll likely have problems on your most important video call. Low-rate data works at around -80dBm, but the quality of the RF environment (see SNR above) ultimately decides how well things work.

## How Received Signal Strength Is Measured

RSS (received signal strength, often shown as RSSI) measures the strength of a wireless signal where it's received. It's usually expressed in dBm, decibels relative to one milliwatt (0dBm = 1mW). Received Wi-Fi signals are a tiny fraction of a milliwatt, which is why the values are negative: -50dBm is a strong signal and -80dBm is a weak one. This article doesn't cover how different APs and antennas affect coverage patterns or power requirements.

## Why Isn't the Wi-Fi Working?

If I had a dollar for every time I heard this, I'd be a millionaire. Once the wireless is fully deployed, it's rarely the access point or the WLC at fault. Here are the most common issues when SNR and RSS aren't the problem, in two categories. Always start by asking who is affected. If it's a large part of the network, the issue most likely lies with DHCP, DNS, or a hardware failure.

### Not able to connect to the Wi-Fi

- **Incorrect credentials:** on a secured network you may need a username and password. Enter the wrong ones and you won't connect.
- **Network congestion:** too many devices on the same AP, common in stadiums, can prevent anyone from connecting.
- **Outdated software or firmware:** outdated drivers or firmware may not be compatible with the network. Make sure the device runs the newest drivers.
- **Hardware issues:** damaged or malfunctioning hardware causes connectivity problems.
- **Incorrect certificate:** WPA2-Enterprise and WPA3-Enterprise commonly require a certificate. Verify the right certificate is installed and check its expiration date, since they're often renewed yearly.

### Connected, but nothing works

- **DHCP:** the scope may be out of addresses, or the DHCP server may be unresponsive. Check whether the device got an IP address. This may only affect new users connecting. Also make sure there isn't a static IP on the device.
- **Default gateway:** you have an IP address but nothing works? The default gateway may be unreachable. If it's one person, it's likely a VLAN tagging issue. If it's everyone, fix gateway reachability.
- **DNS:** the culprit that loves to bring down the internet. If you can ping an internet address (for example 8.8.8.8) but can't load web pages, it's DNS.
