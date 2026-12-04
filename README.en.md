<div align="center">

# TechRZN-Blocklist-Collection

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Maintainer: TechRZN](https://img.shields.io/badge/Maintainer-TechRZN-green.svg)](https://github.com/TechRZN)
[![Website: techrzn.com](https://img.shields.io/badge/Website-techrzn.com-00D2FF.svg)](https://techrzn.com)

**A curated collection of blocklists to improve security and privacy across networks (DNS, Firewall, NAS).**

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
> **High-Performance Blocklists • Automatically Updated • Cleaned**

Welcome to the **TechRZN Filter-Hub** (`https://techrzn.com`). This repository provides a high-efficiency solution for **AdGuard Home, Pi-hole, and Technitium**. Through automated deduplication, length filtering (max. 80 characters), entry caps (max. 1,200,000 entries per list), and a curated whitelist, it delivers strong protection without unnecessary overblocking.

---

## ❤️ Support & Community
If the **TechRZN Filter-Hub** helps keep your network safer, support on Patreon is always appreciated!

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
> **Stability & Compatibility:** To keep essential system and everyday services (such as Windows Updates, Apple iCloud, and streaming logins) working smoothly despite comprehensive blocklists, a global whitelist (`sources/whitelist.raw` + remote sources) is maintained.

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
> **Deliberate Separation:** These lists are provided separately to prevent overblocking and let every household decide whether to enable them.

<p align="center">
  <a href="https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_jugendschutz.txt">
    <img src="https://img.shields.io/badge/TECHRZN_KIDS_SAFETY-COPY_LINK-red?style=for-the-badge&logo=familysearch&logoColor=white" height="40" />
  </a>
</p>

- **TechRZN Kids Safety:** Family protection filter against inappropriate and harmful youth content (`techrzn_jugendschutz.txt`).
- **TechRZN NSFW:** Standalone filter for explicit adult content (`techrzn_nsfw.txt`).

---

## 🛠️ TechRZN Specialized Modules (20 Categories)
*Curated and automatically maintained for practical reliability in home and production networks.*

| Status | Module | Focus & Protection | Link |
| :---: | :--- | :--- | :---: |
| 🛡️ | **TechRZN Ads** | **Ad Shield:** Advertising networks and ad servers. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ads.txt) |
| 🕵️‍♂️ | **TechRZN Tracking** | **Tracking:** Telemetry, analytics, and trackers. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_tracking.txt) |
| 🦠 | **TechRZN Malware** | **Malware Defense:** Blocks malware distribution and C2 domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_malware.txt) |
| 🎣 | **TechRZN Phishing** | **Anti-Phishing:** Protection against phishing pages and scams. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_phishing.txt) |
| 🛑 | **TechRZN Threat Intel** | **Threat Intelligence:** Botnets and active threat sources. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_threat_intel.txt) |
| 🛍️ | **TechRZN Fakeshops** | **Shopping Guard:** Blocks known fraudulent and fake online stores. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fakeshops.txt) |
| 🎰 | **TechRZN Gambling** | **Gambling Filter:** Blocks casinos, betting sites, and gambling platforms. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_gambling.txt) |
| 🪙 | **TechRZN Crypto** | **Crypto Guard:** Blocks cryptominers and malicious crypto domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_crypto.txt) |
| ❤️ | **TechRZN Dating** | **Dating Filter:** Blocks dating platforms. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dating.txt) |
| 📧 | **TechRZN Spam** | **Spam Shield:** Filters known spam and aggressive marketing domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam.txt) |
| 🌐 | **TechRZN Spam TLDs** | **Spam TLDs:** Abusive or suspicious top-level domains from raw blocklist sources. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam_tlds.txt) |
| 🧪 | **TechRZN Fake Science** | **Fact Filter:** Pseudoscientific and misleading sources. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fake_science.txt) |
| 🔓 | **TechRZN Bypass** | **Bypass Block:** Proxy, tunnel, and filter-evasion domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_bypass.txt) |
| 📱 | **TechRZN Native** | **Device Telemetry:** Device and vendor telemetry endpoints. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_native_tracker.txt) |
| 💥 | **TechRZN Popups** | **Popup Blocker:** Blocks intrusive pop-up and ad-redirect domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_popups.txt) |
| 🎭 | **TechRZN Domain Squatting** | **Lookalike Guard:** Typosquatting and domain-squatting domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_domain_squatting.txt) |
| 🚸 | **TechRZN Kids Safety** | **Kids Safety:** Filter against youth-endangering content. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_jugendschutz.txt) |
| 🆕 | **TechRZN NRD** | **Newly Registered Domains:** Recently registered domains (max. 1.2M entries). | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nrd.txt) |
| 🔞 | **TechRZN NSFW** | **NSFW Filter:** Separate filter for explicit adult domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nsfw.txt) |
| 🛡️ | **TechRZN DNSBunker** | **Security Feed:** Additional blocklist entries from DNSBunker. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dnsbunker.txt) |

---

## 🛠️ Setup & Optimization

<details>
<summary><b>📖 Step-by-Step Installation (AdGuard & Pi-hole)</b></summary>
<br>
<blockquote>
<h3>🛡️ AdGuard Home</h3>
1. Go to <b>Filters</b> ➔ <b>DNS blocklists</b>.<br>
2. Click <b>Add blocklist</b> ➔ <b>Add a custom list</b>.<br>
3. Paste the URLs of the TechRZN modules you want to use.<br>

<h3>🥧 Pi-hole</h3>
1. Go to <b>Adlists</b> in the left sidebar.<br>
2. Add the module URLs one by one.<br>
3. <b>Important:</b> Run an update under <i>Tools</i> ➔ <i>Update Gravity</i>.
</blockquote>
</details>

<details>
<summary><b>⚙️ Recommended AdGuard Home Settings</b></summary>
<br>
<blockquote>
Proven baseline values (tested on <b>UGREEN NAS DXP4800 Plus / 2.5 Gbps</b>):<br><br>
<b>1. DNS Cache & TTL</b><br>
- Cache size: <code>104857600</code> (100 MB)<br>
- Optimistic caching: <b>Enabled</b> ✅<br>
- Minimum TTL: <code>3600</code> (1 hour)<br>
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
*Tested and operated on dedicated home network and NAS hardware in Kleve, Germany.*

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
      <b>NETWORK</b><br>Netgear &amp; Zyxel 2.5 GbE Full-Managed (LACP)<br>
      <img src="https://img.shields.io/badge/HYBRID_DSL_%2B_5G-00D2FF?style=flat-square" alt="Networking" />
    </td>
    <td align="left" style="padding: 20px;">
      <b>MASS STORAGE</b><br>80 TB WD Red Pro Total Capacity<br>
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
- **Server Connection:** Full-Duplex 2.5 Gbps LACP
- **Core &amp; Distribution Switches:** Netgear &amp; Zyxel 2.5 GbE Full-Managed (VLAN, LACP, QoS)
- **Structured Cabling:** 100% Cat 8 Patch &amp; Installation Cables

</details>

---

<div align="center">

---

## 🛡️ License & Copyright

- **Build Scripts & Blocklists (`scripts/`, `blocklists/`):** Licensed under the **GNU General Public License v3.0 (GPLv3)** – see [LICENSE](LICENSE).
- **Website Design, Branding & UI Assets (`index.html`, Logos, Graphics):** **Copyright &copy; 2026 Jörg Berns (TechRZN)**. All rights reserved.

**Location: Kleve, Germany**

</div>

## 🙏 Credits & Sources
This project uses and combines curated sources and projects such as **HaGeZi**, **RPList**, **AdGuard Team**, and **Abuse.ch**. See [SOURCES.md](SOURCES.md) for details.

**Last Updated: December 2026**
<br>
<img src="https://capsule-render.vercel.app/render?type=soft&color=7957d5&height=30&section=footer" width="100%" />

</div>
