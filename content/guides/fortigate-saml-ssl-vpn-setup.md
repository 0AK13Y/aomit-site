---
title: FortiGate SAML SSL VPN Setup
summary: SAML SSO for FortiGate SSL VPN with Microsoft Entra ID (formerly Azure AD) and Conditional Access MFA.
section: guides
order: 3
---

> **Heads-up (FortiOS 7.6.3 and later):** Fortinet removed SSL VPN tunnel mode in FortiOS 7.6.3. Only web mode remains (now called Agentless VPN, off by default), and models with 2GB of RAM or less support neither. Fortinet's guidance is to move remote-access users to IPsec VPN. The steps below apply to FortiOS 7.4 and earlier, or to 7.6.x releases before 7.6.3. See Fortinet's [technical tip on SSL VPN mode changes](https://community.fortinet.com/fortigate-3/technical-tip-changes-on-ssl-vpn-modes-starting-from-v7-6-3-204117).

## Maintenance Preparation

**Assumptions**

- An FQDN record is published for the remote access VPN.
- The FortiGate is using a public certificate.
- Users are in Microsoft Entra ID (formerly Azure AD), either synced from on-prem AD or cloud-only.
- Proper remote access VPN groups exist to limit access.
- Conditional Access policies require MFA for the VPN app.
- The FortiGate SSL VPN portals and settings are already built (see [FortiGate SSL VPN Configuration](/guides/fortigate-ssl-vpn-configuration)).

## Configure the Enterprise Application in Entra ID

1. Sign in to the Microsoft Entra admin center.
2. Go to **Identity > Applications > Enterprise applications**.
3. Select **New application**, search for **FortiGate SSL VPN**, and add it.
4. Give the application a name. The name only matters if you publish the app in the user portal, which I don't recommend.
5. Under **Users and groups**, assign the groups allowed to connect.
6. Set up **Single sign-on** (SAML):
    - **Identifier (Entity ID)**, including the port if not 443: `https://<FORTIGATE-FQDN>/remote/saml/metadata`, for example `https://vpn.aomit.com/remote/saml/metadata`
    - **Reply URL**, including the port if not 443: `https://<FORTIGATE-FQDN>/remote/saml/login`, for example `https://vpn.aomit.com/remote/saml/login` or `https://vpn.aomit.com:9443/remote/saml/login`
    - **Sign on URL**, including the port if not 443: `https://<FORTIGATE-FQDN>/remote/saml/login`
7. Save, then download the **Federation Metadata XML** and the **Certificate (Base64)**.

## Configure the FortiGate

1. Import the Base64 certificate: **System > Certificates > Import > Remote Certificate**, and upload the Base64 certificate.
2. Create the SAML authentication server in the CLI.

**Template** (fill in the variables):

```
config user saml
    edit <saml-profile-name>
        set cert <FortiGate public certificate name>
        set entity-id <Identifier (Entity ID)>
        set single-sign-on-url <Reply URL>
        set single-logout-url <Logout URL>
        set idp-entity-id <Entra ID identifier>
        set idp-single-sign-on-url <Entra login URL>
        set idp-single-logout-url <Entra logout URL>
        set idp-cert <Base64 SAML certificate name>
        set user-name username
        set group-name group
    next
end
```

**Example:**

```
config user saml
    edit "AOMIT-AZURE-SAML"
        # cert = the name of your FortiGate web certificate
        set cert "vpn-aomit"
        set entity-id "https://vpn.aomit.com/remote/saml/metadata"
        set single-sign-on-url "https://vpn.aomit.com/remote/saml/login"
        set single-logout-url "https://vpn.aomit.com/remote/saml/logout"
        set idp-entity-id "https://sts.windows.net/<tenant-id>/"
        set idp-single-sign-on-url "https://login.microsoftonline.com/<tenant-id>/saml2"
        set idp-single-logout-url "https://login.microsoftonline.com/<tenant-id>/saml2"
        # idp-cert = the name of the imported Microsoft Base64 certificate
        set idp-cert "REMOTE_Cert_2"
        set user-name "username"
        set group-name "group"
    next
end
```

3. Create a user group: **User & Authentication > User Groups > Create New**.
    - Name it, for example, `AOMIT-AZURE-SAML`.
    - Under **Remote Groups**, select **Add** and choose `AOMIT-AZURE-SAML` (the SAML server created in the CLI above).
4. Reference this group in the SSL VPN authentication rule and in the `ssl.root` firewall policy.
