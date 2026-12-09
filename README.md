<div align="center">

# TechRZN-Blocklist-Collection

[![Lizenz: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Maintainer: TechRZN](https://img.shields.io/badge/Maintainer-TechRZN-green.svg)](https://github.com/TechRZN)
[![Webseite: techrzn.com](https://img.shields.io/badge/Webseite-techrzn.com-00D2FF.svg)](https://techrzn.com)

**Eine professionelle Sammlung von Blocklisten zur Verbesserung der Sicherheit und Privatsphäre in Netzwerken (DNS, Firewall, NAS).**

---
</div>

<div align="center">

<p align="center">
  <a href="https://techrzn.com">
    <img src="techrzn-banner.jpg" width="820" alt="TechRZN DNS Filter-Hub" />
  </a>
</p>

<p align="center">
  Sprache: 🇩🇪 <b>[Deutsch]</b> | 🇺🇸 <a href="README.en.md">[English]</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/STATUS-INFRASTRUKTUR_AKTIV-00C853?style=for-the-badge&logo=statuspage&logoColor=white" />
  <img src="https://img.shields.io/badge/DATENBANK-OPTIMIERT-FF6B6B?style=for-the-badge&logo=databricks&logoColor=white" />
  <img src="https://img.shields.io/badge/UPLINK-2.5_GBIT_BACKBONE-7957d5?style=for-the-badge&logo=wi-fi&logoColor=white" />
</p>

---

## 🛰️ Mission & Vision
> **High-Performance Blocklisten • Automatisiert aktualisiert • Bereinigt**

Willkommen beim **TechRZN Filter-Hub** (`https://techrzn.com`). Dieses Repository bietet eine hocheffiziente Lösung für **AdGuard Home, Pi-hole und Technitium**. Durch automatisierte Deduplizierung, Längenfilter (max. 80 Zeichen), Größenlimits (max. 1,2 Mio. Einträge pro Liste) und eine kuratierte Whitelist sorgen wir für starken Schutz ohne unnötiges „Overblocking“.

---

## ❤️ Support & Community
Wenn der **TechRZN Filter-Hub** dir hilft, dein Netzwerk sicherer zu machen, freue ich mich über deine Unterstützung auf Patreon!

<p align="center">
  <a href="https://patreon.com/TechRZN">
    <img src="https://img.shields.io/badge/PATREON-BECOME_A_SUPPORTER-orange?style=for-the-badge&logo=patreon&logoColor=white" height="45" />
  </a>
  <br>
  <img src="https://img.shields.io/badge/Status-Community_Project-orange?style=for-the-badge&logo=patreon" height="25" />
  <img src="https://img.shields.io/github/stars/TechRZN-DNS/TechRZN-Blocklist-Collection?style=for-the-badge&logo=github&color=7957d5" height="25" />
</p>

---

## 🛡️ Die TechRZN Whitelist (Empfohlen)
> **Stabilität & Kompatibilität:** Damit wichtige Systemdienste (z. B. Windows Updates, Apple iCloud, Streaming-Logins) trotz umfangreicher Blocklisten reibungslos funktionieren, pflegen wir eine globale Whitelist (`sources/whitelist.raw` + Remote-Quellen).

<p align="center">
  <a href="https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_whitelist.txt">
    <img src="https://img.shields.io/badge/WHITELIST-LINK_KOPIEREN-blue?style=for-the-badge&logo=github&logoColor=white" height="45" />
  </a>
</p>

- **Funktion:** Reduziert „False Positives“ (versehentliches Blockieren legitimer Dienste).
- **Wartung:** Wird laufend aktualisiert, um einen zuverlässigen Betrieb im Alltag zu unterstützen.

---

## 🚸 Jugendschutz & NSFW (Optional)
> [!WARNING]
> **Bewusste Trennung:** Diese Listen werden separat angeboten, um „Overblocking“ zu vermeiden und jedem Haushalt die freie Wahl zu lassen, ob dieser Filter aktiviert werden soll.

<p align="center">
  <a href="https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_jugendschutz.txt">
    <img src="https://img.shields.io/badge/TECHRZN_KIDS_SAFETY-LINK_KOPIEREN-red?style=for-the-badge&logo=familysearch&logoColor=white" height="40" />
  </a>
</p>

- **TechRZN Kids Safety:** Filter für Familiensicherheit gegen ungeeignete und jugendgefährdende Inhalte (`techrzn_jugendschutz.txt`).
- **TechRZN NSFW:** Separater Filter für explizite Erwachsenen-Inhalte (`techrzn_nsfw.txt`).

---

## 🛠️ TechRZN Spezial-Module (26 Kategorien)
*Kuratiert und automatisiert gepflegt für maximale Praxistauglichkeit in Heim- und Produktivnetzwerken. Eine Übersicht nach Zweck findest du in [MY_BLOCKLIST.md](MY_BLOCKLIST.md).*

| Status | Modul | Fokus & Schutzwirkung | Link |
| :---: | :--- | :--- | :---: |
| 🛡️ | **TechRZN Ads** | **Werbe-Schild:** Werbenetzwerke und Ad-Server. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ads.txt) |
| 🤝 | **TechRZN Affiliate** | **Affiliate-Blocker:** Affiliate-Tracking- und Redirect-Netzwerke. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_affiliate.txt) |
| 🕵️‍♂️ | **TechRZN Tracking** | **Tracking:** Telemetrie, Analytics und Tracker. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_tracking.txt) |
| 📱 | **TechRZN Native Tracking** | **Geräte-Check:** Geräte-, Hersteller- und Smart-TV-Telemetrie. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_native_tracking.txt) |
| 💥 | **TechRZN Popups** | **Popup-Sperre:** Blockiert störende Popup- und Layer-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_popups.txt) |
| 🔓 | **TechRZN Bypass** | **Tunnel-Block:** VPN-, Proxy- und DNS-Umgehungsdienste. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_bypass.txt) |
| 🦠 | **TechRZN Malware** | **Virenschutz:** Blockiert Malware- und C2-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_malware.txt) |
| 🔐 | **TechRZN Ransomware** | **Ransomware-Abwehr:** Erpressungstrojaner und Ransomware-Infrastruktur. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ransomware.txt) |
| 🎣 | **TechRZN Phishing** | **Betrugsschutz:** Schutz vor gefälschten Login-Seiten und Scams. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_phishing.txt) |
| 🛑 | **TechRZN Threat Intel** | **Gefahrenabwehr:** Botnetze und aktive Bedrohungsquellen. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_threat_intel.txt) |
| 🛡️ | **TechRZN DNSBunker** | **Sicherheits-Feed:** Ergänzende Bedrohungs- und Sicherheitsfeeds aus DNSBunker. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dnsbunker.txt) |
| 🆕 | **TechRZN NRD** | **Newly Registered Domains:** Frisch registrierte Domains (max. 1,2 Mio. Einträge). | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nrd.txt) |
| 🎭 | **TechRZN Squatting** | **Lookalike-Schutz:** Domains mit Tippfehlern und Domain-Squatting. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_squatting.txt) |
| 🌍 | **TechRZN DynDNS** | **DynDNS-Schutz:** Dynamische DNS-Dienste (häufig für C2 und Phishing genutzt). | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dyn_dns.txt) |
| 🧱 | **TechRZN IPs** | **Firewall-Sperrliste:** Manuell gepflegte IP- und Netzwerk-Sperrliste. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ips.txt) |
| 🛍️ | **TechRZN Fraud & Fakeshops** | **Einkaufsschutz:** Sperrt bekannte Betrugs-, Scam- und Fakeshop-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fraud.txt) |
| 🪙 | **TechRZN Crypto** | **Krypto-Schild:** Blockiert Krypto-Miner und schädliche Krypto-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_crypto.txt) |
| 📧 | **TechRZN Spam** | **Spam-Schutz:** Filtert bekannte Spam- und aggressive Marketing-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam.txt) |
| 🌐 | **TechRZN Spam TLDs** | **Spam-TLDs:** Top-Level-Domains mit extrem hohem Spam- und Missbrauchsanteil. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam_tlds.txt) |
| 🧪 | **TechRZN Fake Science** | **Faktencheck:** Pseudowissenschaftliche und irreführende Quellen. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fake_science.txt) |
| 🚸 | **TechRZN Kids Safety** | **Jugendschutz:** Filter gegen jugendgefährdende Inhalte. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_jugendschutz.txt) |
| 🔞 | **TechRZN NSFW** | **Erwachseneninhalte:** Separater Filter für explizite NSFW-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nsfw.txt) |
| 🎰 | **TechRZN Gambling** | **Spielerschutz:** Sperrt Glücksspiel-, Casino- und Wettseiten. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_gambling.txt) |
| ❤️ | **TechRZN Dating** | **Dating-Filter:** Blockiert Dating-Plattformen im Netzwerk. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dating.txt) |
| 💬 | **TechRZN Social** | **Social-Blocker:** Blockiert soziale Netzwerke und Kurzvideo-Plattformen. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_social.txt) |
| 🏴‍☠️ | **TechRZN Piracy** | **Piracy-Schutz:** Blockiert illegale Streaming-, Torrent- und Warez-Portale. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_piracy.txt) |

---

## 🛠️ Einrichtung & Optimierung

<details>
<summary><b>📖 Schritt-für-Schritt Installation (AdGuard & Pi-hole)</b></summary>
<br>
<blockquote>
<h3>🛡️ AdGuard Home</h3>
1. Gehe zu <b>Filter</b> ➔ <b>DNS-Sperrlisten</b>.<br>
2. Klicke auf <b>Sperrliste hinzufügen</b> ➔ <b>Benutzerdefinierte Liste hinzufügen</b>.<br>
3. Füge die Links der gewünschten TechRZN-Module ein.<br>

<h3>🥧 Pi-hole</h3>
1. Gehe zu <b>Adlists</b> im linken Menü.<br>
2. Füge die Modul-URLs einzeln ein.<br>
3. <b>Wichtig:</b> Führe ein Update unter <i>Tools</i> ➔ <i>Update Gravity</i> aus.
</blockquote>
</details>

<details>
<summary><b>⚙️ Empfohlene AdGuard Home Einstellungen</b></summary>
<br>
<blockquote>
Bewährte Richtwerte für den Betrieb (getestet auf <b>UGREEN NAS DXP4800 Plus / 2.5 Gbit/s</b>):<br><br>
<b>1. DNS-Cache & TTL</b><br>
- Cache-Größe: <code>104.857.600</code> (100 MB)<br>
- Optimistisches Caching: <b>Aktiviert</b> ✅<br>
- TTL-Minimalwert: <code>3600</code> (1 Stunde)<br>
- TTL-Maximalwert überschreiben: <code>84600</code> (24 Stunden) ✅<br><br>
<b>2. Sicherheit & Filterung</b><br>
- DNSSEC: <b>Aktiviert</b> ✅<br>
- Blockierungsmodus: <code>Null IP</code><br>
- Upstream-Timeout: <code>2</code> Sek ⚡<br>
- TTL der blockierten Antwort: <code>300</code> Sek
</blockquote>
</details>

---

## 🏗️ Infrastruktur & Testumgebung
*Getestet und betrieben auf dedizierter Heimnetz- und NAS-Hardware in Kleve, Deutschland.*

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
      <b>NETZWERK</b><br>Netgear &amp; Zyxel 2,5 Gbit Full-Managed (LACP)<br>
      <img src="https://img.shields.io/badge/HYBRID_DSL_%2B_5G-00D2FF?style=flat-square" alt="Networking" />
    </td>
    <td align="left" style="padding: 20px;">
      <b>MASSENSPEICHER</b><br>80 TB WD Red Pro Gesamtspeicher<br>
      <img src="https://img.shields.io/badge/80_TB_WD_RED_PRO-00C853?style=flat-square" alt="Drives" />
    </td>
  </tr>
</table>

<details>
<summary><b>🖥️ Detaillierte System- &amp; Netzwerk-Spezifikationen</b></summary>
<br>

#### Compute &amp; Storage-Architektur
- **Core Server / NAS:** UGREEN DXP4800 Plus
- **System-M.2 SSD (erneuert):** 1 TB Samsung 990 Pro NVMe M.2
- **Docker &amp; Cache SSDs:** 2x Samsung 990 Pro NVMe
- **HDD Storage Array:** 80 TB WD Red Pro Gesamtspeicher

#### Switching, Uplink &amp; Verkabelung
- **WAN / Internet-Anbindung:** Hybrid DSL + 5G Fast Speed
- **Server-Anbindung:** Full-Duplex 2.5 Gbit LACP
- **Core- &amp; Verteilungs-Switches:** Netgear &amp; Zyxel 2,5 Gbit Full-Managed (VLAN, LACP, QoS)
- **Strukturierte Verkabelung:** 100 % Cat 8 Patch- &amp; Verlegekabel

</details>

---

<div align="center">

---

## 🛡️ Lizenz & Urheberrecht

- **Build-Skripte & Blocklisten (`scripts/`, `blocklists/`):** Lizenziert unter der **GNU General Public License v3.0 (GPLv3)** – siehe [LICENSE](LICENSE).
- **Website-Design, Branding & UI-Assets (`index.html`, Logos, Grafiken):** **Copyright &copy; 2026 Jörg Berns (TechRZN)**. Alle Rechte vorbehalten.

**Standort: Kleve, Deutschland**

</div>

## 🙏 Credits & Quellen
Dieses Projekt nutzt und kombiniert kuratierte Quellen und Projekte wie **HaGeZi**, **RPList**, **AdGuard Team** und **Abuse.ch**. Details findest du in [SOURCES.md](SOURCES.md).

**Stand: Dezember 2026**
<br>
<img src="https://capsule-render.vercel.app/render?type=soft&color=7957d5&height=30&section=footer" width="100%" />

</div>
