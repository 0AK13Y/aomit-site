---
title: Migration to 6GHz
summary: Enhancing wireless security and migration strategies for Wi-Fi 6E.
section: blogs
order: 1
---

## Migration to 6GHz wireless networks

With the introduction of Wi-Fi 6E/6GHz, the available RF space has significantly increased. For my non-technical readers, Wi-Fi 6 and Wi-Fi 6E are not the same: Wi-Fi 6E brings the new 6GHz frequency, which you can read more about in my previous article discussing [Wi-Fi 6E Advancements](/blogs/wifi-6e-advancement).

This expansion enhances performance and reduces sources of interference and noise, paving the way for more reliable and high-quality wireless connections. However, this advancement also necessitates new and improved security measures for WLAN/SSID configurations.

## Enhanced Security Requirements for 6GHz Networks

The new 6GHz standard enforces security protocols to enhance wireless communications. Devices operating in the 6GHz band must comply with the following security standards:

- **WPA3:** Mandates the use of Protected Management Frames (PMF/802.11w) to enhance protection against attacks on management frames.
- **Opportunistic Wireless Encryption (OWE):** Replaces "Open SSID" by providing encryption without requiring authentication, ensuring data privacy even on open networks commonly found in cafes.
- **Simultaneous Authentication of Equals (SAE):** Substitutes Pre-Shared Key (PSK) methods, offering robust resistance to offline password attacks through improved cryptographic algorithms.

Additionally, more advanced encryption methods, such as WPA3 Enterprise-192, are supported. Certain legacy protocols and configurations, such as PMF disabled/optional, TKIP, and WEP, are explicitly prohibited.

## 6GHz Deployment Considerations

In an ideal greenfield 6GHz deployment, the new security standards would be implemented seamlessly, offering enhanced security by default. However, most deployments will involve integrating the new 6GHz networks with existing 2.4GHz and 5GHz networks. This coexistence poses several challenges:

- **Security incompatibility:** Existing WLAN/SSID configurations, particularly those using WPA2 Enterprise (802.1x), web auth, or WPA2-PSK, will not meet the new security requirements for 6GHz. Consequently, these networks cannot be broadcast directly in the new band and will require updates to comply with the new standards.
- **Planning and testing:** Migrating to the new security standards will necessitate careful planning and thorough testing to ensure a smooth transition without disrupting existing services.
- **Backward compatibility:** Older devices that do not support the new security protocols may face compatibility issues, making the migration more complex than simply updating configurations.

## Strategies for Migrating Existing Deployments (Brownfield)

Despite the challenges, various strategies can facilitate the coexistence of new 6GHz access points and clients with older devices and standards:

- **Mixed-mode deployment:** New access points and clients support WPA3 and 6GHz, while older devices continue to operate under WPA2 or earlier standards.
- **Gradual migration:** Upgrade devices and configurations in phases, ensuring compatibility and minimizing disruption.
- **Comprehensive planning:** Build a detailed migration plan that includes timelines, testing protocols, and contingency measures for issues during the transition.

By understanding and addressing these challenges, organizations can migrate their WLAN/SSID configurations to take full advantage of 6GHz while maintaining robust security and compatibility.

## Transition Mode and 6GHz Networks

Some may suggest using WPA2/WPA3 transition mode to simplify the migration to 6GHz. This approach was designed for introducing WPA3 into legacy bands. It should not be used here: it will cause more headaches than it's worth, and it doesn't resolve the underlying security issue of leaving WPA2 enabled.

### Understanding WPA3 transition mode

WPA3 transition mode allows a hybrid scenario where WPA2 and WPA3 coexist, with Protected Management Frames (PMF) set to optional and the group key using legacy encryption. However, 6GHz networks require strict adherence to WPA3 standards, prohibiting the use of transition mode. You can't simply switch an existing WLAN from WPA2 to transition mode for 6GHz; it's not supported in the new band.

Transition mode is effective for easing into WPA3 in legacy bands, enabling older devices to coexist with new ones supporting WPA3 and PMF. However, it can lead to erratic behavior or connectivity issues for multiple clients, and it does not meet the stringent security requirements of 6GHz.

### Transition Disable

While beneficial for security, this feature can cause connectivity issues in networks with mixed security settings across different locations, as clients may fail to connect to WPA2-only areas after migration.

## Migration Strategies for 6GHz

There are more than three migration strategies, but the ones I cover in detail are what have worked best for me in real deployments, and none of them use WPA3 transition mode.

### Full migration to WPA3

Move all SSIDs to WPA3, SAE, or OWE, with a single SSID across all bands, eliminating legacy security support. This is the quickest way but can create the largest number of support cases due to its lift-and-shift nature. There is a long list of compatibility issues with some of the requirements, and this option will surface them as soon as any older device tries to connect. Migrating the SSID profile on clients may be problematic depending on the operating system. Some devices will use the higher security right away; others will need adjusting.

**Drawbacks**

- Compatibility issues with older devices.
- Potentially problematic SSID profile migration on clients.
- Requires absolute control over all client devices.
- Users, especially on Apple products, will be prompted with a security message. An MDM platform can help mitigate this prompt.

**Positives**

- No need for additional SSIDs.
- Eliminates low-security SSIDs.

### Create a new broadcasting SSID

Create new SSIDs specifically for 6GHz, optionally broadcast in other bands, maximizing backward compatibility by leaving existing networks untouched.

**Example**

- Legacy SSID: `AOMIT`, broadcast on 5GHz only, WPA2 Enterprise
- Guest SSID: `AOMIT-GUEST`, web auth on 2.4/5GHz
- IoT: `AOMIT-IOT`, WPA2-PSK, for restricted sensor/camera devices on 2.4GHz
- What we would add: Wi-Fi 6 specific SSID `AOMITNG`, broadcast on 5 and 6GHz, WPA3 with 802.1x authentication and PMF

**Drawbacks**

- A new SSID has to be created and broadcast.
- Additional profile configuration is required on devices.
- Sensitive SSID naming considerations.

**Positives**

- No impact on existing networks.
- Gradual migration of devices to new security standards.
- Supports fast roaming between bands for the same WLAN.

### Same SSID, two WLAN profiles (no transition, duplicate SSID)

Leave the existing profile untouched and add a 6GHz-specific WLAN profile. Really create a duplicate SSID? It seems odd, and I was hesitant at first, but this has proven to be my favorite migration method. It doesn't address the primary security concerns for the 2.4/5GHz bands, which are left on WPA2, or open authentication for guest.

**Example**

- Legacy SSID: `AOMIT`, broadcast on 5GHz only, WPA2 Enterprise
- Guest SSID: `AOMIT-GUEST`, web auth on 2.4/5GHz
- IoT: `AOMIT-IOT`, WPA2-PSK, for restricted sensor/camera devices on 2.4GHz
- Add a Wi-Fi 6 specific WLAN profile: same `AOMIT` SSID with a different profile name, `AOMITNG`, broadcast on 6GHz, WPA3 with 802.1x authentication and PMF

**Drawbacks**

- Potential client issues with the same SSID having different security settings.
- No roaming support across different WLANs.
- Legacy bands remain on lower security protocols.

**Positives**

- No new SSIDs for clients to manage.
- Clients can fall back to 2.4GHz/5GHz if needed.
- Avoids interoperability issues with transition mode.

**Client device requirement:** the device has a Wi-Fi 6E radio.

## Conclusion

Each migration option comes with its own benefits and drawbacks, and the best choice depends on your organization's and end users' willingness to adapt to change. This migration is not a quick process and can lead to significant issues if not properly planned and communicated to staff. For more compatibility information, see this [Juniper Mist article](https://www.mist.com/documentation/practical-considerations-for-deploying-wi-fi-6e/#Roaming_between_security_types) that digs into client compatibility.
