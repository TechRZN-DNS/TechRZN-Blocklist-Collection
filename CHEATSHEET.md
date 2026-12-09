# 📑 TechRZN Blocklists – Kurzübersicht (Cheat Sheet) <a name="top"></a>

Eine kompakte, praxisorientierte Referenz für alle Module der **TechRZN Blocklist Collection**: Was jedes Modul filtert, für welches Einsatzszenario es gedacht ist, welche Besonderheiten zu beachten sind und wie die genaue Datei im Ordner `blocklists/` heißt.

**Weiterführende Bereiche:** [Projekt-Übersicht (README)](README.md) · [Häufige Fragen (FAQ)](FAQ.md) · [Externe Quellen (SOURCES.md)](SOURCES.md) · [Filter-Hub & Direkt-Kopierfunktion](https://techrzn.com)

---

## 🧭 Inhaltsverzeichnis <a name="toc"></a>

1. [Empfohlene Kombinationen (Setups)](#empfohlene-setups)
2. [Kombinations- & Kompatibilitätsregeln](#kombinationsregeln)
3. [Werbung, Tracking & Telemetrie](#cat-werbung)
4. [Sicherheit & Bedrohungsabwehr](#cat-sicherheit)
5. [Betrug, Fakeshops & Manipulation](#cat-betrug)
6. [Inhalte, Jugendschutz & Zugriffskontrolle](#cat-inhalte)
7. [Whitelist & Firewall-IP-Liste](#cat-system)

---

## 🎯 Empfohlene Kombinationen (Setups) <a name="empfohlene-setups"></a>

Die **TechRZN Blocklist Collection** ist konsequent modular aufgebaut. Statt einer starren Riesenliste kombinierst du gezielt nur die Bausteine, die zu deinem Netzwerk passen:

| Gewünschtes Schutzziel | Empfohlene TechRZN-Kombination |
|:-----------------------|:---------------------------------|
| **Alltags- & Basis-Schutz** (geringer Pflegeaufwand, ideal für jeden Haushalt) | `techrzn_ads.txt` + `techrzn_tracking.txt` + `techrzn_malware.txt` + `techrzn_phishing.txt` + **Whitelist** (`techrzn_whitelist.txt`) |
| **Erweiterter Sicherheits- & Betrugsschutz** (für anspruchsvolle Heimnetze) | **Basis-Schutz** + `techrzn_ransomware.txt` + `techrzn_threat_intel.txt` + `techrzn_squatting.txt` + `techrzn_nrd.txt` + `techrzn_fraud.txt` + `techrzn_crypto.txt` + `techrzn_spam.txt` + `techrzn_spam_tlds.txt` + `techrzn_popups.txt` + `techrzn_dnsbunker.txt` |
| **Smart-TV-, Smartphone- & Geräte-Schutz** (weniger Hersteller-Telemetrie) | **Basis-Schutz** + `techrzn_native_tracking.txt` |
| **Familien- & Kinder-Netzwerk** (strikter Schutz & Anti-Umgehung) | **Basis-Schutz** + `techrzn_jugendschutz.txt` + `techrzn_nsfw.txt` + `techrzn_gambling.txt` + `techrzn_dating.txt` + `techrzn_bypass.txt` |
| **Maximale Absicherung & Bedrohungsabwehr** (Admin im Netzwerk vorhanden) | Alle 26 DNS-Blocklisten aus `blocklists/techrzn_*.txt` + **Whitelist** (`techrzn_whitelist.txt`) |
| **Ergänzung zu einer bestehenden Multi-Liste** (z. B. neben *HaGeZi Pro*) | `techrzn_fraud.txt` + `techrzn_native_tracking.txt` + `techrzn_jugendschutz.txt` (optional) + **Whitelist** (`techrzn_whitelist.txt`) |
| **Schutz auf Firewall-Ebene** (OPNsense, pfSense, Router-/NAS-Firewall) | `techrzn_ips.txt` *(ausschließlich in der Firewall einbinden, nicht als DNS-Sperrliste)* |

> **Wichtig zur Whitelist:** Trage `techrzn_whitelist.txt` in AdGuard Home immer unter **Filter ➔ DNS-Allowlists** und in Pi-hole unter **Group Management ➔ Lists (Typ: Allow)** ein – niemals als Sperrliste.

> **Browser-Hinweis:** DNS-Filter prüfen Domain-Anfragen, bevor eine Verbindung aufgebaut wird. Werbung, die über exakt dieselbe Hauptdomain wie der eigentliche Inhalt ausgeliefert wird (z. B. direkt im Videostream bei YouTube oder Spotify), lässt sich auf DNS-Ebene technisch nicht herausfiltern. Kombiniere deinen DNS-Filter daher idealerweise mit einem Browser-Blocker wie **uBlock Origin** oder **Brave Shields**.

**[Nach oben](#toc)**

---

## 🧩 Kombinations- & Kompatibilitätsregeln <a name="kombinationsregeln"></a>

- **Modulare Struktur:** Jedes der 26 DNS-Blocklisten-Module (plus Whitelist = 27 Hauptlisten) deckt ein klar abgegrenztes Themengebiet ab. Du musst keine komplexen Überschneidungs-Tabellen pflegen, sondern aktivierst einfach die gewünschten Module nebeneinander.
- **Automatische Deduplizierung & Limits:** Sowohl unsere tägliche Build-Pipeline (max. 253 Zeichen Domainlänge, IDNA-Normalisierung, Filterung ungültiger/lokaler TLDs sowie Hard-Limit von **1.200.000 Einträgen** pro Liste) als auch DNS-Server wie AdGuard Home und Pi-hole bereinigen doppelte Einträge beim Einlesen automatisch.
- **Kombination mit Drittlisten:** Alle TechRZN-Module lassen sich problemlos parallel zu externen Sammlungen (wie *HaGeZi* oder *AdGuard DNS Filter*) betreiben. Vermeide lediglich, dieselbe Datei mehrfach unter verschiedenen URLs einzutragen.
- **Unterstützte Systeme:** Direkt nutzbar in **AdGuard Home**, **Pi-hole v6+**, **TechnitiumDNS** sowie **FRITZ!OS (ab 8.40)**.

**[Nach oben](#toc)**

---

## 🛡️ Werbung, Tracking & Telemetrie <a name="cat-werbung"></a>

| Modul | Was wird blockiert? | Fehlalarm-Risiko | Einsatzempfehlung & Hinweise | Dateiname |
|:------|:--------------------|:-----------------|:-----------------------------|:----------|
| **TechRZN Ads** | Klassische Werbenetzwerke, Banner-Server und Ad-Delivery-Domains | Sehr gering | Unverzichtbarer Grundbaustein für jedes DNS-Setup. | `blocklists/techrzn_ads.txt` |
| **TechRZN Tracking** | Analyse-Skripte, CNAME-Tracker und Betriebssystem-Telemetrie (Windows, Android, iOS) | Gering | Reduziert Datensammlung im Hintergrund; im Zusammenspiel mit `techrzn_whitelist.txt` sehr stabil. | `blocklists/techrzn_tracking.txt` |
| **TechRZN Native Tracking** | Herstellerspezifische Telemetrie- und Tracking-Schnittstellen von Smart-TVs, Streaming-Boxen und Mobilgeräten | Gering bis moderat | Ideal für Haushalte mit Smart-TVs (Samsung, LG, Philips etc.) und IoT-Geräten. | `blocklists/techrzn_native_tracking.txt` |
| **TechRZN Popups** | Aggressive Overlay-Werbung, Pop-up-Skripte und Weiterleitungs-Layer | Gering | Sorgt für deutlich ruhigeres Surfen auf werbelastigen Portalen. | `blocklists/techrzn_popups.txt` |
| **TechRZN Spam** | Aggressive Marketing-Infrastrukturen und bekannte Spam-Versand-Domains | Sehr gering | Sinnvolle Ergänzung zum Basis-Schutz. | `blocklists/techrzn_spam.txt` |
| **TechRZN Spam TLDs** | Bekannte Spam- und Missbrauchs-Top-Level-Domains (`sources/spam-tlds-adblock.raw`) | Moderat | Gut geeignet für striktere Filterprofile; bei Bedarf gezielt testen. | `blocklists/techrzn_spam_tlds.txt` |

**[Nach oben](#toc)**

---

## 🔒 Sicherheit & Bedrohungsabwehr <a name="cat-sicherheit"></a>

| Modul | Was wird blockiert? | Fehlalarm-Risiko | Einsatzempfehlung & Hinweise | Dateiname |
|:------|:--------------------|:-----------------|:-----------------------------|:----------|
| **TechRZN Malware** | Schadsoftware-Verteiler, Infektions-URLs und Command-&-Control-Server (C2) | Sehr gering | Pflichtmodul für jedes Heim- und Firmennetzwerk. | `blocklists/techrzn_malware.txt` |
| **TechRZN Phishing** | Gefälschte Login-Seiten, Bank- & Paketdienst-Scams und Credential-Harvesting | Sehr gering | Pflichtmodul zum Schutz vor Identitäts- und Passwortdiebstahl. | `blocklists/techrzn_phishing.txt` |
| **TechRZN Ransomware** | Erpressungstrojaner-Infrastruktur, Ransomware-Gateways und zugehörige C2-Domains | Sehr gering | Wichtige Sicherheits-Ergänzung neben Malware und Phishing. | `blocklists/techrzn_ransomware.txt` |
| **TechRZN Threat Intel** | Aktive Botnetz-Infrastrukturen, Exploit-Kits und gemeldete Angriffs-Domains | Gering | Empfohlen für maximale Sicherheitsabdeckung auf Basis aktueller Threat-Feeds. | `blocklists/techrzn_threat_intel.txt` |
| **TechRZN DNSBunker** | Ergänzende Sicherheits- und Blocklist-Einträge (`sources/dnsbunker.raw`) | Gering | Nützliche Zusatzschicht für erweiterte Sicherheitsprofile. | `blocklists/techrzn_dnsbunker.txt` |
| **TechRZN NRD** | Frisch registrierte Domains (*Newly Registered Domains*), die häufig für kurzlebige Phishing-Kampagnen genutzt werden | Moderat | Sehr wirksam gegen brandneue Betrugswellen; bei neu gestarteten Projekten gelegentlich Freigabe per Allowlist nötig. | `blocklists/techrzn_nrd.txt` |
| **TechRZN DynDNS** | Dynamische DNS-Anbieter, die häufig für wechselnde C2- oder Remote-Endpunkte genutzt werden | Gering bis moderat | Sinnvoll für Sicherheits- und Kontrollprofile; bei eigenen DynDNS-Hosts ggf. auf die Allowlist setzen. | `blocklists/techrzn_dyn_dns.txt` |

**[Nach oben](#toc)**

---

## 🎭 Betrug, Fakeshops & Manipulation <a name="cat-betrug"></a>

| Modul | Was wird blockiert? | Fehlalarm-Risiko | Einsatzempfehlung & Hinweise | Dateiname |
|:------|:--------------------|:-----------------|:-----------------------------|:----------|
| **TechRZN Fraud** | Bekannte betrügerische Online-Shops und Fake-Handelsplattformen (`sources/fakeshops.raw`) | Sehr gering | Schützt zuverlässig vor Vorkasse-Betrug beim Online-Shopping. | `blocklists/techrzn_fraud.txt` |
| **TechRZN Squatting** | Tippfehler-Domains (*Typosquatting*) und täuschend echt nachgeahmte Markennamen (`sources/domain_squatting.raw`) | Gering | Verhindert, dass ein versehentlicher Vertipper in der Adresszeile auf einer Falle landet. | `blocklists/techrzn_squatting.txt` |
| **TechRZN Crypto** | Ungewollte Browser-Cryptominer (*Cryptojacking*) und Krypto-Betrugsseiten | Sehr gering | Schützt Endgeräte vor heimlicher CPU-Auslastung und Wallet-Scams. | `blocklists/techrzn_crypto.txt` |
| **TechRZN Fake Science** | Bekannte Desinformations- und Pseudowissenschafts-Portale | Gering | Optionaler Qualitäts- und Faktenschutz für Familien- und Bildungsnetze. | `blocklists/techrzn_fake_science.txt` |

**[Nach oben](#toc)**

---

## 🚸 Inhalte, Jugendschutz & Zugriffskontrolle <a name="cat-inhalte"></a>

| Modul | Was wird blockiert? | Fehlalarm-Risiko | Einsatzempfehlung & Hinweise | Dateiname |
|:------|:--------------------|:-----------------|:-----------------------------|:----------|
| **TechRZN Jugendschutz** | Jugendgefährdende Inhalte, Gewalt- und Drogenportale | Gewollt strikt | Bewusst als separates Opt-in-Modul gepflegt, damit Erwachsenen-Haushalte kein Overblocking erleben. | `blocklists/techrzn_jugendschutz.txt` |
| **TechRZN NSFW** | Explizite Erwachsenen-Inhalte (`sources/nsfw.raw`) | Gering (in der Kategorie) | Als separates Modul gepflegt, damit es gezielt in Familien- oder Arbeitsnetzen aktiviert werden kann. | `blocklists/techrzn_nsfw.txt` |
| **TechRZN Bypass** | Öffentliche DoH-/VPN-Endpunkte, Web-Proxies und Tunnel-Dienste zur Filterumgehung | Moderat bis hoch | Für Kinder- oder Schulnetze. **Tipp:** Zusätzlich ausgehende Verbindungen auf Port `53` und `853` in der Firewall sperren, damit Clients den lokalen DNS-Server nicht umgehen können. | `blocklists/techrzn_bypass.txt` |
| **TechRZN Gambling** | Online-Casinos, Sportwetten-Anbieter und Glücksspiel-Plattformen | Gering (in der Kategorie) | Ideal für Spielerschutz, Familien- und Arbeitsplatz-Netzwerke. | `blocklists/techrzn_gambling.txt` |
| **TechRZN Dating** | Dating-Plattformen und Kontaktportale | Gering (in der Kategorie) | Für Kinder-, Jugend- oder reine Arbeitsnetzwerke gedacht. | `blocklists/techrzn_dating.txt` |
| **TechRZN Social** | Ausgewählte soziale Netzwerke und Plattformen | Moderat bis hoch | Gezielt für Fokus-, Arbeits- oder Jugendschutz-Profile geeignet. | `blocklists/techrzn_social.txt` |

**[Nach oben](#toc)**

---

## ✅ Whitelist & Firewall-IP-Liste <a name="cat-system"></a>

| Datei | Zweck | Einbindung | Dateiname |
|:------|:------|:-----------|:----------|
| **TechRZN Global Whitelist** | Hält wichtige System- und Alltagsdienste (z. B. Windows-Updates, Apple iCloud, Streaming-Logins) funktionsfähig und verhindert Fehlalarme. | In AdGuard Home / Pi-hole als **Allowlist** eintragen. | `blocklists/techrzn_whitelist.txt` |
| **TechRZN IPs** | Kuratierte Liste bösartiger IP-Adressen für den Schutz auf Netzwerk-/Paketebene. | Ausschließlich in **Firewalls** (OPNsense, pfSense, Router/NAS) einbinden – **nicht** in DNS-Blocklisten. | `blocklists/techrzn_ips.txt` |

---

> **Lizenz- & Urheberrechtshinweis:** Alle Blocklist- und Whitelist-Dateien im Verzeichnis `blocklists/` stehen unter der **GNU General Public License v3.0 (GPL-3.0)**. Diese Dokumentation ist Teil der [TechRZN Blocklist Collection](https://github.com/TechRZN-DNS/TechRZN-Blocklist-Collection) (© 2026 Jörg Berns / TechRZN, Kleve).

**[Zurück zum Inhaltsverzeichnis](#toc)** · **[Zur Haupt-README](README.md)**
