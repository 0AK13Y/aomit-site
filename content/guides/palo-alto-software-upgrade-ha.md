---
title: Palo Alto Software Upgrade (HA Pair)
summary: Staged, minimal-downtime PAN-OS upgrade for an active/passive HA pair.
section: guides
order: 5
---

## Maintenance Preparation

- Confirm there are no pending changes to commit.
- Take a named configuration snapshot on both devices.
- Export the named snapshots to your local workstation.
- Validate SSH access to both firewalls.
- Review the release notes for known issues with the target PAN-OS version.
- If jumping multiple versions, determine whether an intermediate upgrade is required, and download the base image for each feature release you cross.

## Taking a Device Backup

Take and export backups before the upgrade, on each firewall:

1. Go to **Device > Setup > Operations**.
2. Select **Save named configuration snapshot**.
3. Select **Export named configuration snapshot** and download it to your workstation.

## Minimizing Downtime

Stage the upgrade across both firewalls to limit impact:

1. Start with the passive node.
2. After verifying it, fail over to the upgraded node.
3. Then upgrade the previously active node.

While downtime is minimized, some packets may drop during failover. Do the upgrade in a maintenance window.

## Disable Preemption

Disable preemption so the firewalls don't change roles unnecessarily during the upgrade.

1. Go to **Device > High Availability > General > Election Settings**.
2. Uncheck **Preemptive** on both firewalls.
3. Commit on each firewall.

## Upgrade the Passive Firewall

1. Go to **Device > Software**.
2. Select **Check Now** to refresh the available versions.
3. Download the target PAN-OS version. If it was already downloaded, download it again to avoid potential issues.
4. When the download completes, select **Install**. Don't reboot until you're ready.
5. Reboot the passive device to complete the upgrade.
6. After the reboot, confirm:
    - The device is running the new PAN-OS version.
    - HA shows a version mismatch (expected) and the peers are still connected.
    - Avoid configuration changes until both peers run the same version.

## Upgrade the Active Firewall

1. On the active firewall, go to **Device > High Availability > Operational Commands**.
2. Select **Suspend local device**. This forces a failover to the already-upgraded node; GlobalProtect and existing sessions should stay up.
3. On the now-suspended firewall, go to **Device > Software**, download and install the same PAN-OS version, and reboot when ready.
4. After it boots, go to **Device > High Availability > Operational Commands** and select **Make local device functional** so it rejoins as passive.

## Validation Checks

After both firewalls are upgraded:

- HA status is synchronized and config sync succeeds.
- DHCP service works.
- Internet access and security services (URL Filtering, WildFire, and so on) work.
- Site-to-site VPN tunnels re-establish.
- Remote access VPN works (GlobalProtect, both a staff and an admin user).
- Outbound and inbound traffic flow.
- Dynamic routing neighbors (BGP, OSPF, RIP) re-establish.

## Re-enable Preemption

1. Go to **Device > High Availability > General > Election Settings**.
2. Re-check **Preemptive** on both firewalls.
3. Commit the changes.
