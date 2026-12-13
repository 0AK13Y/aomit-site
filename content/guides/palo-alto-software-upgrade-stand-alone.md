---
title: Palo Alto Software Upgrade (Standalone)
summary: Prep, backup, upgrade, and validation checklist for a standalone PAN-OS firewall.
section: guides
order: 4
---

## Maintenance Preparation

- Validate there are no pending changes that need to be committed.
- Take a named configuration snapshot.
- Export the named snapshot to your local workstation.
- Validate you have SSH access to the firewall.
- Check the release notes for known issues and for any intermediate versions required when jumping multiple releases. When you cross a feature release, the base image for that release must be downloaded on the firewall before the maintenance release.
- Confirm the target release's minimum content (Apps and Threats) version and install it first if needed.

## Taking a Device Backup

Take device backups and export them to your local workstation before you begin.

1. Go to **Device > Setup > Operations**.
2. **Save named configuration snapshot**.
3. **Export named configuration snapshot**.

## Upgrade via the Web Interface

Software images are downloaded and installed from **Device > Software**.

1. Select **Check Now** for the latest releases from Palo Alto Networks. Even if the version you want is already listed, refresh anyway to prevent download issues.
2. Select **Download** next to the target PAN-OS version and wait for the download to complete. Once downloaded, validate the software package.
3. Select **Install** next to the downloaded image. The install takes roughly 15 to 60 minutes.
4. At the end of the installation you'll be prompted to reboot. You can skip it and schedule the reboot after hours to complete the upgrade.

## Validation Checks

After the reboot, verify:

- DHCP is working.
- The firewall can connect to Palo Alto Networks cloud services for NGFW features.
- Site-to-site VPN tunnels come back up.
- Remote access VPN works (test both an admin and a staff user).
- Outbound traffic is working.
- Dynamic routing (BGP, OSPF, RIP) re-establishes.
