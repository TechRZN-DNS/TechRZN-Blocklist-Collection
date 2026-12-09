# 📚 Externe Quellen & Lizenzen (`SOURCES.md`) <a name="top"></a>

Diese Übersicht dokumentiert die externen Datenquellen, die als **Eingabedaten (Input)** in die automatisierte Build-Pipeline der **TechRZN Blocklist Collection** einfließen: **HaGeZi** (`dns-blocklists`), **RPList** sowie **AdGuard-Filterlisten** (`AdguardTeam`) – ergänzt um eigene Einträge und Pflege.

**Keine Quelle wird unverändert oder 1:1 kopiert.** Jede Zeile aus den in `sources/*.raw` hinterlegten URLs wird über `clean_domain()` geprüft, normalisiert, bereinigt (u. a. Deduplizierung, IDNA/Punycode, Längenbegrenzung auf max. 80 Zeichen, Filter für lokale/ungültige/Tippfehler-TLDs, Hard-Limit von 1.200.000 Einträgen pro Liste) und gegen die Whitelist (`sources/whitelist.raw` sowie `REMOTE_WHITELIST_URLS` wie `whitelist-referral.txt`) abgeglichen. Dass eine Quelle hier genannt wird, bedeutet, dass sie den Build informiert – nicht, dass jeder Eintrag unverändert in einer Zieldatei landet.

---

## ⚖️ Lizenzen, kommerzielle Nutzung & Haftung <a name="lizenzen"></a>

- **Eigenständige Quelllizenzen:** Alle eingebundenen Projekte – **HaGeZi**, **RPList** und **AdGuard** (sowie gegebenenfalls darin enthaltene Unterquellen) – unterliegen ihren eigenen Lizenzen und Nutzungsbedingungen in den jeweiligen Repositories und Dateien. Prüfe vor der Einbindung einer Quelle immer deren aktuelle Lizenz im Quell-Repository.
- **GPLv3-Ausrichtung:** Die fertigen Listen der **TechRZN Blocklist Collection** werden unter der **GNU General Public License v3.0 (GPL-3.0)** veröffentlicht. Bei der Auswahl externer Feeds wird nach bestem Wissen und Gewissen darauf geachtet, dass deren Lizenzen mit einer GPLv3-Weitergabe vereinbar sind (z. B. GPL-3.0 bei AdGuard-Filtern).
- **Keine Marken- oder Empfehlungsbindung:** Namen, Projekte und Repositories Dritter (wie *HaGeZi*, *RPList* und *AdGuard*) gehören ihren jeweiligen Inhabern. Die Nennung als Quelle stellt keine offizielle Partnerschaft, Befürwortung oder Zugehörigkeit zu TechRZN dar.
- **Eigenverantwortung bei kommerzieller / organisatorischer Nutzung:** Unternehmen, ISPs, VPN-/DNS-Anbieter, Sicherheitsdienstleister oder andere Organisationen prüfen eigenverantwortlich, ob ihr Einsatzszenario sowohl durch die **GPL-3.0** (für die fertigen TechRZN-Listen) als auch durch etwaige Nutzungsbedingungen der Upstream-Quellen abgedeckt ist. TechRZN kann keine Rechte an Daten Dritter einräumen.
- **Urheberrecht an Website & Branding:** Layout, Design, Grafiken, Logos und der Markenname **TechRZN** dieser Website unterliegen dem Urheberrecht von **Jörg Berns** (Kleve, Deutschland) und fallen nicht pauschal unter die GPLv3 der Blocklist-Dateien.
- **Keine Gewähr & keine Rechtsberatung:** Die Bereitstellung erfolgt ohne Gewährleistung im Sinne der §§ 15 und 16 der GPL-3.0 und stellt keine Rechtsberatung dar. Hinweise zu Lizenzen oder Quellen bitte per [GitHub-Issue](https://github.com/TechRZN-DNS/TechRZN-Blocklist-Collection/issues) oder an [info@techrzn.de](mailto:info@techrzn.de).

---

## 🧭 Inhaltsverzeichnis <a name="toc"></a>

1. [Hauptquellen im Überblick](#hauptquellen)
2. [Zuordnung zu den 26 Kategorien & Quell-Dateien](#kategorien)
3. [Whitelist-Quellen](#whitelist-quellen)

---

## 🌐 Hauptquellen im Überblick <a name="hauptquellen"></a>

- **HaGeZi (`dns-blocklists`):** Umfangreiche, regelmäßig gepflegte DNS-Sperrlisten für Werbung, Tracking, Malware, Ransomware, Phishing, Betrug/Fakes, Umgehungen (Bypass) und Gerätelemetrie.
- **RPList:** Ergänzende DNS-Blocklist-Quelle, die deine Kategorien (insbesondere Werbung, Tracking, Betrug/Fake und Sicherheit) zusätzlich abdeckt und im Build bereinigt sowie dedupliziert wird.
- **AdGuard-Listen (`AdguardTeam`):** Bewährte Open-Source-Filterlisten (u. a. *AdGuard DNS Filter*, *Base/Tracking/Spyware/Pop-up-Filter* sowie *CNAME-Tracker*-Listen unter GPL-3.0 / MIT).
- **Eigene Einträge & Pflege:** Manuell gepflegte Domains und Anpassungen aus eigener Praxis und Community-Meldungen.

**[Nach oben](#toc)**

---

## 📦 Zuordnung zu den 26 Kategorien & Quell-Dateien <a name="kategorien"></a>

Dein Python-Skript liest die jeweiligen Quell-URLs aus den `.raw`-Dateien unter `sources/` ein und schreibt die bereinigten Listen nach `blocklists/techrzn_<kategorie>.txt`:

| Kategorie | Quell-Datei (`CATEGORIES`) | Ziel-Blockliste |
|:----------|:---------------------------|:----------------|
| `ads` | `sources/ads.raw` | `blocklists/techrzn_ads.txt` |
| `affiliate` | `sources/affiliate.raw` | `blocklists/techrzn_affiliate.txt` |
| `tracking` | `sources/tracking.raw` | `blocklists/techrzn_tracking.txt` |
| `native_tracking` | `sources/native_tracking.raw` | `blocklists/techrzn_native_tracking.txt` |
| `popups` | `sources/popups.raw` | `blocklists/techrzn_popups.txt` |
| `bypass` | `sources/bypass.raw` | `blocklists/techrzn_bypass.txt` |
| `malware` | `sources/malware.raw` | `blocklists/techrzn_malware.txt` |
| `ransomware` | `sources/ransomware.raw` | `blocklists/techrzn_ransomware.txt` |
| `phishing` | `sources/phishing.raw` | `blocklists/techrzn_phishing.txt` |
| `threat_intel` | `sources/threat_intel.raw` | `blocklists/techrzn_threat_intel.txt` |
| `dnsbunker` | `sources/dnsbunker.raw` | `blocklists/techrzn_dnsbunker.txt` |
| `nrd` | `sources/newly_registered_domains.raw` | `blocklists/techrzn_nrd.txt` |
| `squatting` | `sources/squatting.raw` | `blocklists/techrzn_squatting.txt` |
| `dyn_dns` | `sources/dyn_dns.raw` | `blocklists/techrzn_dyn_dns.txt` |
| `ips` | `sources/ips.raw` | `blocklists/techrzn_ips.txt` |
| `fraud` | `sources/fraud.raw` | `blocklists/techrzn_fraud.txt` |
| `crypto` | `sources/techrzn-crypto.raw` | `blocklists/techrzn_crypto.txt` |
| `spam` | `sources/spam.raw` | `blocklists/techrzn_spam.txt` |
| `spam_tlds` | `sources/spam-tlds-adblock.raw` | `blocklists/techrzn_spam_tlds.txt` |
| `fake_science` | `sources/fake_science.raw` | `blocklists/techrzn_fake_science.txt` |
| `jugendschutz` | `sources/jugendschutz.raw` | `blocklists/techrzn_jugendschutz.txt` |
| `nsfw` | `sources/nsfw.raw` | `blocklists/techrzn_nsfw.txt` |
| `gambling` | `sources/gambling.raw` | `blocklists/techrzn_gambling.txt` |
| `dating` | `sources/dating.raw` | `blocklists/techrzn_dating.txt` |
| `social` | `sources/social.raw` | `blocklists/techrzn_social.txt` |
| `piracy` | `sources/piracy.raw` | `blocklists/techrzn_piracy.txt` |

> **Praxis-Tipp:** Sobald du die exakten Raw-URLs von HaGeZi, RPList und AdGuard in deine `sources/*.raw`-Dateien einträgst, kannst du dieselben URLs in dieser `SOURCES.md` zusätzlich auflisten, damit jeder nachvollziehen kann, welche spezifischen Listen pro Kategorie genutzt werden.

**[Nach oben](#toc)**

---

## 🛡️ Whitelist-Quellen <a name="whitelist-quellen"></a>

Die Whitelist (`blocklists/techrzn_whitelist.txt`) kombiniert:

1. **Lokale Whitelist:** `sources/whitelist.raw`
2. **Remote Whitelist (`REMOTE_WHITELIST_URLS`):** `https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/whitelist-referral.txt`

**[Nach oben](#toc)** · **[Zurück zur Übersicht](README.md)**
