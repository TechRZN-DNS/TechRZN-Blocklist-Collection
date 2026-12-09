<div align="center">

# TechRZN-Blocklist-Collection

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Maintainer: TechRZN](https://img.shields.io/badge/Maintainer-TechRZN-green.svg)](https://github.com/TechRZN)
[![Website: techrzn.com](https://img.shields.io/badge/Website-techrzn.com-00D2FF.svg)](https://techrzn.com)

**A professional collection of blocklists designed to enhance security and privacy across networks (DNS, Firewall, NAS).**

---
</div>

<div align="center">

<p align="center">
  <a href="https://techrzn.com">
    <img src="techrzn-banner.jpg" width="820" alt="TechRZN DNS Filter-Hub" />
  </a>
</p>

<p align="center">
  Language: 🇩🇪 <a href="README.md">[Deutsch]</a> | 🇺🇸 <b>[English]</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/STATUS-INFRASTRUCTURE_ACTIVE-00C853?style=for-the-badge&logo=statuspage&logoColor=white" />
  <img src="https://img.shields.io/badge/DATABASE-OPTIMIZED-FF6B6B?style=for-the-badge&logo=databricks&logoColor=white" />
  <img src="https://img.shields.io/badge/UPLINK-2.5_GBIT_BACKBONE-7957d5?style=for-the-badge&logo=wi-fi&logoColor=white" />
</p>

---

## 🛰️ Mission & Vision
> **High-Performance Blocklists • Automatically Updated • Sanitized**

Welcome to the **TechRZN Filter-Hub** (`https://techrzn.com`). This repository delivers a high-efficiency solution for **AdGuard Home, Pi-hole, and Technitium**. Through automated deduplication, length filtering (max. 80 characters), strict list size caps (max. 1.2M entries per list), and a curated whitelist, we provide strong protection without unnecessary overblocking.

---

## ❤️ Support & Community
If the **TechRZN Filter-Hub** helps keep your network safer, consider supporting the project on Patreon!

<p align="center">
  <a href="https://patreon.com/TechRZN">
    <img src="https://img.shields.io/badge/PATREON-BECOME_A_SUPPORTER-orange?style=for-the-badge&logo=patreon&logoColor=white" height="45" />
  </a>
  <br>
  <img src="https://img.shields.io/badge/Status-Community_Project-orange?style=for-the-badge&logo=patreon" height="25" />
  <img src="https://img.shields.io/github/stars/TechRZN-DNS/TechRZN-Blocklist-Collection?style=for-the-badge&logo=github&color=7957d5" height="25" />
</p>

---

## 🛡️ The TechRZN Whitelist (Recommended)
> **Stability & Compatibility:** To ensure essential system services (e.g., Windows Updates, Apple iCloud, streaming logins) continue working smoothly alongside strict blocklists, we maintain a global whitelist (`sources/whitelist.raw` + remote feeds).

<p align="center">
  <a href="https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_whitelist.txt">
    <img src="https://img.shields.io/badge/WHITELIST-COPY_LINK-blue?style=for-the-badge&logo=github&logoColor=white" height="45" />
  </a>
</p>

- **Purpose:** Reduces false positives (accidental blocking of legitimate services).
- **Maintenance:** Continuously updated to support reliable day-to-day operation.

---

## 🚸 Kids Safety & NSFW (Optional)
> [!WARNING]
> **Intentional Separation:** These lists are provided separately to avoid overblocking and give every household full control over whether to enable these filters.

<p align="center">
  <a href="https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_jugendschutz.txt">
    <img src="https://img.shields.io/badge/TECHRZN_KIDS_SAFETY-COPY_LINK-red?style=for-the-badge&logo=familysearch&logoColor=white" height="40" />
  </a>
</p>

- **TechRZN Kids Safety:** Family-safety filter blocking inappropriate and youth-endangering content (`techrzn_jugendschutz.txt`).
- **TechRZN NSFW:** Dedicated filter for explicit adult content (`techrzn_nsfw.txt`).

---

## 🛠️ TechRZN Specialized Modules (26 Categories)
*Curated and automatically maintained for maximum real-world reliability in home and production networks. See [MY_BLOCKLIST.md](MY_BLOCKLIST.md) for a categorized overview by purpose.*

| Status | Module | Focus & Protection | Link |
| :---: | :--- | :--- | :---: |
| 🛡️ | **TechRZN Ads** | **Ad Shield:** Advertising networks and ad servers. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ads.txt) |
| 🤝 | **TechRZN Affiliate** | **Affiliate Blocker:** Affiliate tracking and redirect networks. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_affiliate.txt) |
| 🕵️‍♂️ | **TechRZN Tracking** | **Tracking:** Telemetry, web analytics, and trackers. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_tracking.txt) |
| 📱 | **TechRZN Native Tracking** | **Device Telemetry:** Device, vendor, and Smart-TV telemetry. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_native_tracking.txt) |
| 💥 | **TechRZN Popups** | **Popup Blocker:** Blocks intrusive popup and overlay ad domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_popups.txt) |
| 🔓 | **TechRZN Bypass** | **Bypass Block:** VPN, proxy, and DNS-bypass services. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_bypass.txt) |
| 🦠 | **TechRZN Malware** | **Malware Defense:** Blocks malware distribution and C2 domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_malware.txt) |
| 🔐 | **TechRZN Ransomware** | **Ransomware Shield:** Dedicated protection against ransomware infrastructure. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ransomware.txt) |
| 🎣 | **TechRZN Phishing** | **Phishing Protection:** Blocks fake login pages and credential scams. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_phishing.txt) |
| 🛑 | **TechRZN Threat Intel** | **Threat Defense:** Botnets and active threat intelligence feeds. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_threat_intel.txt) |
| 🛡️ | **TechRZN DNSBunker** | **Security Feed:** Supplemental threat and security feeds from DNSBunker. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dnsbunker.txt) |
| 🆕 | **TechRZN NRD** | **Newly Registered Domains:** Freshly registered domains (capped at 1.2M entries). | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nrd.txt) |
| 🎭 | **TechRZN Squatting** | **Lookalike Defense:** Typosquatting and domain-squatting domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_squatting.txt) |
| 🌍 | **TechRZN DynDNS** | **DynDNS Protection:** Dynamic DNS providers frequently abused for C2 and phishing. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dyn_dns.txt) |
| 🧱 | **TechRZN IPs** | **Firewall Blocklist:** Manually curated IP and network blocklist. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ips.txt) |
| 🛍️ | **TechRZN Fraud & Fakeshops** | **Shopping Shield:** Blocks known scam, fraud, and fake-shop domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fraud.txt) |
| 🪙 | **TechRZN Crypto** | **Crypto Shield:** Blocks browser crypto-miners and malicious crypto domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_crypto.txt) |
| 📧 | **TechRZN Spam** | **Spam Shield:** Filters known spam and aggressive marketing domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam.txt) |
| 🌐 | **TechRZN Spam TLDs** | **Spam TLDs:** Top-level domains with disproportionately high spam and abuse rates. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam_tlds.txt) |
| 🧪 | **TechRZN Fake Science** | **Fact Check:** Pseudoscientific and misleading sources. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fake_science.txt) |
| 🚸 | **TechRZN Kids Safety** | **Youth Protection:** Filter against age-inappropriate content. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_jugendschutz.txt) |
| 🔞 | **TechRZN NSFW** | **Adult Content:** Dedicated filter for explicit NSFW domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nsfw.txt) |
| 🎰 | **TechRZN Gambling** | **Gambling Block:** Blocks online casinos, betting, and gambling platforms. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_gambling.txt) |
| ❤️ | **TechRZN Dating** | **Dating Filter:** Blocks online dating platforms across the network. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dating.txt) |
| 💬 | **TechRZN Social** | **Social Blocker:** Blocks social media networks and short-video platforms. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_social.txt) |
| 🏴‍☠️ | **TechRZN Piracy** | **Piracy Shield:** Blocks illegal streaming, torrent, and warez portals. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_piracy.txt) |

---

## 🛠️ Setup & Optimization

<details>
<summary><b>📖 Step-by-Step Installation (AdGuard & Pi-hole)</b></summary>
<br>
<blockquote>
<h3>🛡️ AdGuard Home</h3>
1. Go to <b>Filters</b> ➔ <b>DNS blocklists</b>.<br>
2. Click <b>Add blocklist</b> ➔ <b>Add a custom list</b>.<br>
3. Paste the URLs of the desired TechRZN modules.<br>

<h3>🥧 Pi-hole</h3>
1. Open <b>Adlists</b> in the left sidebar.<br>
2. Add the module URLs one by one.<br>
3. <b>Important:</b> Run an update via <i>Tools</i> ➔ <i>Update Gravity</i>.
</blockquote>
</details>

<details>
<summary><b>⚙️ Recommended AdGuard Home Settings</b></summary>
<br>
<blockquote>
Proven baseline values for daily operation (tested on <b>UGREEN NAS DXP4800 Plus / 2.5 Gbit/s</b>):<br><br>
<b>1. DNS Cache & TTL</b><br>
- Cache size: <code>104.857.600</code> (100 MB)<br>
- Optimistic caching: <b>Enabled</b> ✅<br>
- Override minimum TTL: <code>3600</code> (1 hour)<br>
- Override maximum TTL: <code>84600</code> (24 hours) ✅<br><br>
<b>2. Security & Filtering</b><br>
- DNSSEC: <b>Enabled</b> ✅<br>
- Blocking mode: <code>Null IP</code><br>
- Upstream timeout: <code>2</code> sec ⚡<br>
- Blocked response TTL: <code>300</code> sec
</blockquote>
</details>

---

## 🏗️ Infrastructure & Test Environment
*Tested and operated on dedicated home-network and NAS hardware in Kleve, Germany.*

<table align="center" width="100%" style="border-collapse: collapse; background-color: #0d1117; border-radius: 12px; overflow: hidden; border: 1px solid #30363d;">
  <tr>
    <td align="left" style="padding: 20px;">
      <b>CORE NODE</b><br>UGREEN NAS DXP4800 Plus<br>
      <img src="https://img.shields.io/badge/24_GB_DDR5_RAM-7957d5?style=flat-square" alt="Memory" />
    </td>
    <td align="left" style="padding: 20px;">
      <b>DOCKER &amp; SYSTEM</b><br>2x Samsung 990 Pro NVMe + 1 TB System NVMe<br>
      <img src="https://img.shields.io/badge/NVMe_DOCKER_%26_CACHE-FF6B6B?style=flat-square" alt="Storage" />
    </td>
  </tr>
  <tr>
    <td align="left" style="padding: 20px;">
      <b>NETWORK</b><br>Netgear &amp; Zyxel 2.5 Gbit Full-Managed (LACP)<br>
      <img src="https://img.shields.io/badge/HYBRID_DSL_%2B_5G-00D2FF?style=flat-square" alt="Networking" />
    </td>
    <td align="left" style="padding: 20px;">
      <b>MASS STORAGE</b><br>80 TB WD Red Pro Total Storage<br>
      <img src="https://img.shields.io/badge/80_TB_WD_RED_PRO-00C853?style=flat-square" alt="Drives" />
    </td>
  </tr>
</table>

<details>
<summary><b>🖥️ Detailed System &amp; Network Specifications</b></summary>
<br>

#### Compute &amp; Storage Architecture
- **Core Server / NAS:** UGREEN DXP4800 Plus
- **System M.2 SSD (upgraded):** 1 TB Samsung 990 Pro NVMe M.2
- **Docker &amp; Cache SSDs:** 2x Samsung 990 Pro NVMe
- **HDD Storage Array:** 80 TB WD Red Pro Total Capacity

#### Switching, Uplink &amp; Cabling
- **WAN / Internet Uplink:** Hybrid DSL + 5G Fast Speed
- **Server Uplink:** Full-Duplex 2.5 Gbit LACP
- **Core &amp; Distribution Switches:** Netgear &amp; Zyxel 2.5 Gbit Full-Managed (VLAN, LACP, QoS)
- **Structured Cabling:** 100% Cat 8 Patch &amp; Installation Cables

</details>

---

<div align="center">

---

## 🛡️ License & Copyright

- **Build Scripts & Blocklists (`scripts/`, `blocklists/`):** Licensed under the **GNU General Public License v3.0 (GPLv3)** – see [LICENSE](LICENSE).
- **Website Design, Branding & UI Assets (`index.html`, logos, graphics):** **Copyright &copy; 2026 Jörg Berns (TechRZN)**. All rights reserved.

**Location: Kleve, Germany**

</div>

## 🙏 Credits & Sources
This project utilizes and combines curated feeds and projects such as **HaGeZi**, **RPList**, **AdGuard Team**, and **Abuse.ch**. See [SOURCES.md](SOURCES.md) for full details.

**Last Updated: December 2026**
<br>
<img src="https://capsule-render.vercel.app/render?type=soft&color=7957d5&height=30&section=footer" width="100%" />

</div>
