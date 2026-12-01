<div align="center">

# TechRZN-Blocklist-Collection

[![Lizenz: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Maintainer: TechRZN](https://img.shields.io/badge/Maintainer-TechRZN-green.svg)](https://github.com/TechRZN)

**Eine professionelle Sammlung von Blocklisten zur Verbesserung der Sicherheit und Privatsphäre in Netzwerken (DNS, Firewall, NAS).**

---
</div>

<div align="center">

<br>

<p align="center">
  <img src="techrzn.png" width="650" alt="TechRZN DNS Filter-Hub" />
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

Willkommen beim **TechRZN Filter-Hub** (`https://techrzn.com`). Dieses Repository bietet eine hocheffiziente Lösung für **AdGuard Home, Pi-hole und Technitium**. Durch automatisierte Deduplizierung, Größenlimits und eine kuratierte Whitelist sorgen wir für starken Schutz ohne unnötiges „Overblocking“.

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
> **Stabilität & Kompatibilität:** Damit wichtige Systemdienste (z. B. Windows Updates, Apple iCloud, Streaming-Logins) trotz umfangreicher Blocklisten reibungslos funktionieren, pflegen wir eine globale Whitelist.

<p align="center">
  <a href="https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_whitelist.txt">
    <img src="https://img.shields.io/badge/WHITELIST-LINK_KOPIEREN-blue?style=for-the-badge&logo=github&logoColor=white" height="45" />
  </a>
</p>

- **Funktion:** Reduziert „False Positives“ (versehentliches Blockieren legitimer Dienste).
- **Wartung:** Wird laufend aktualisiert, um einen zuverlässigen Betrieb im Alltag zu unterstützen.

---

## 🚸 Jugendschutz (Optional)
> [!WARNING]
> **Bewusste Trennung:** Diese Liste wird separat angeboten, um „Overblocking“ zu vermeiden und jedem Haushalt die freie Wahl zu lassen, ob dieser Filter aktiviert werden soll.

<p align="center">
  <a href="https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_jugendschutz.txt">
    <img src="https://img.shields.io/badge/TECHRZN_KIDS_SAFETY-LINK_KOPIEREN-red?style=for-the-badge&logo=familysearch&logoColor=white" height="40" />
  </a>
</p>

- **TechRZN Kids Safety:** Filter für Familiensicherheit gegen ungeeignete und jugendgefährdende Inhalte.

---

## 🛠️ Eigene TechRZN Spezial-Module
*Kuratiert und automatisiert gepflegt für maximale Praxistauglichkeit in Heim- und Produktivnetzwerken.*

| Status | Modul | Fokus & Schutzwirkung | Link |
| :---: | :--- | :--- | :---: |
| 🚫 | **TechRZN IPs** | **IP-Sperrliste:** Manuell gepflegte IP- und Netzwerk-Sperrliste. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ips.txt) |
| 🛡️ | **TechRZN Ads** | **Werbe-Schild:** Werbenetzwerke und Ad-Server. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ads.txt) |
| 🕵️‍♂️ | **TechRZN Tracking** | **Tracking:** Telemetrie, Analytics und Tracker. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_tracking.txt) |
| 🦠 | **TechRZN Malware** | **Virenschutz:** Blockiert Malware- und C2-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_malware.txt) |
| 🎣 | **TechRZN Phishing** | **Betrugsschutz:** Schutz vor Phishing-Seiten und Scams. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_phishing.txt) |
| 🆕 | **TechRZN NRD** | **Newly Registered Domains:** Frisch registrierte Domains (7-Tage-Fenster, max. 1,2 Mio. Einträge). | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nrd.txt) |
| 🎭 | **TechRZN Domain Squatting** | **Lookalike-Schutz:** Domains mit Tippfehlern und Domain-Squatting. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_domain_squatting.txt) |
| 🛑 | **TechRZN Threat Intel** | **Gefahrenabwehr:** Botnetze und aktive Bedrohungsquellen. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_threat_intel.txt) |
| 🛍️ | **TechRZN Fakeshops** | **Einkaufsschutz:** Sperrt bekannte Betrugs- und Fakeshop-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fakeshops.txt) |
| 🎰 | **TechRZN Gambling** | **Spielerschutz:** Sperrt Glücksspiel-, Casino- und Wettseiten. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_gambling.txt) |
| 🪙 | **TechRZN Crypto** | **Krypto-Schild:** Blockiert Krypto-Miner und schädliche Krypto-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_crypto.txt) |
| ❤️ | **TechRZN Dating** | **Dating-Filter:** Blockiert Dating-Plattformen. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dating.txt) |
| 📧 | **TechRZN Spam** | **Spam-Schutz:** Filtert bekannte Spam- und aggressive Marketing-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam.txt) |
| 🧪 | **TechRZN Fake Science** | **Faktencheck:** Pseudowissenschaftliche und irreführende Quellen. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fake_science.txt) |
| 🔓 | **TechRZN Bypass** | **Tunnel-Block:** Umgehungs- und Proxy-/Tunnel-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_bypass.txt) |
| 📱 | **TechRZN Native** | **Geräte-Check:** Geräte- und Hersteller-Telemetrie. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_native_tracker.txt) |
| 💥 | **TechRZN Popups** | **Popup-Sperre:** Blockiert störende Popup- und Werbe-Domains. | [🔗](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_popups.txt) |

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
- TTL der blockierten Antwort:
