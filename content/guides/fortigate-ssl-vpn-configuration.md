---
title: FortiGate SSL VPN Configuration
summary: Baseline FortiGate SSL VPN CLI config with a local user, group, portals, and geo-restricted source.
section: guides
order: 2
---

> **Heads-up (FortiOS 7.6.3 and later):** Fortinet removed SSL VPN tunnel mode in FortiOS 7.6.3. Only web mode remains (now called Agentless VPN, off by default), and models with 2GB of RAM or less support neither. Fortinet's guidance is to move remote-access users to IPsec VPN. The steps below apply to FortiOS 7.4 and earlier, or to 7.6.x releases before 7.6.3. See Fortinet's [technical tip on SSL VPN mode changes](https://community.fortinet.com/fortigate-3/technical-tip-changes-on-ssl-vpn-modes-starting-from-v7-6-3-204117).

## Basic SSL VPN Configuration

### Local user and group

```
config user local
    edit "vpn-user1"
        set type password
        set passwd <PASSWORD>
    next
end

config user group
    edit "admin-vpn"
        set member "vpn-user1"
    next
end
```

### Portals

```
config vpn ssl web portal
    edit "full-access"
        set tunnel-mode enable
        set ipv6-tunnel-mode enable
        set web-mode enable
        set ip-pools "SSLVPN_TUNNEL_ADDR1"
        set ipv6-pools "SSLVPN_TUNNEL_IPv6_ADDR1"
    next
    edit "web-access"
        set forticlient-download disable
    next
end
```

### SSL VPN settings

`source-address "USA"` assumes a geography address object named `USA` exists. The authentication rule maps the `admin-vpn` group to the `full-access` portal; everyone else lands on `web-access`.

```
config vpn ssl settings
    set servercert "Fortinet_Factory"
    set tunnel-ip-pools "SSLVPN_TUNNEL_ADDR1"
    set tunnel-ipv6-pools "SSLVPN_TUNNEL_IPv6_ADDR1"
    set dns-server1 1.1.1.1
    set dns-server2 9.9.9.9
    set port 10443
    set source-interface "wan1"
    set source-address "USA"
    set default-portal "web-access"
    config authentication-rule
        edit 1
            set groups "admin-vpn"
            set portal "full-access"
        next
    end
end
```

Replace `Fortinet_Factory` with a publicly trusted certificate for production, and remember you still need a firewall policy from `ssl.root` to the internal interfaces before tunnel users can reach anything.
