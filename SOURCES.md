# 📚 Quellen & Pipeline-Dokumentation (`SOURCES.md`) <a name="top"></a>

Diese Datei beschreibt, wie die **TechRZN Blocklist Collection** ihre Daten bezieht, bereinigt und aus den **17 Kategorien** in `blocklists/techrzn_<kategorie>.txt` sowie `blocklists/techrzn_whitelist.txt` aufbaut.

In deinem Build-Skript werden die Quell-URLs dynamisch aus den jeweiligen `.raw`-Dateien unter `sources/` eingelesen – ergänzt durch lokale Einträge aus `sources/whitelist.raw` und entfernte Allowlist-Quellen (`REMOTE_WHITELIST_URLS`).

---

## 🧭 Inhaltsverzeichnis <a name="toc"></a>

1. [So fließen Quellen in den Build ein](#pipeline)
2. [Übersicht aller 17 Kategorien & Quell-Dateien](#kategorien)
3. [Whitelist-Quellen (`sources/whitelist.raw` & Remote)](#whitelist-quellen)
4. [Lizenzen, Urheberrecht & Haftung](#lizenzen)

---

## ⚙️ So fließen Quellen in den Build ein <a name="pipeline"></a>

* **Keine 1:1-Kopie:** Jede Zeile aus den in `sources/*.raw` hinterlegten URLs wird über `clean_domain()` geprüft, normalisiert und bereinigt.
* **Normalisierung & Bereinigung:**
  * Entpackt Adblock-Ausnahmen (`@@`), entfernt Hosts-Präfixe (`0.0.0.0`, `127.0.0.1`, `::1`), Protokolle, Pfade, Ports, `||`, `^` und führende `www.`/`www2.`/`www3.`-Präfixe.
  * Wandelt Unicode-/Umlaut-Domains über IDNA in Punycode (`xn--...`) um und validiert das Domain-Format per Regex.
  * Filtert lokale/reservierte TLDs (`BLOCKED_TLDS`) sowie bekannte Tippfehler-TLDs (`TYPO_TLDS`) heraus.
  * Begrenzt die Domain-Länge auf maximal **80 Zeichen** (`MAX_DOMAIN_LEN = 80`) und deckelt jede Liste auf maximal **1.200.000 Einträge** (`MAX_ENTRIES_PER_LIST = 1_200_000`).
* **Whitelist-Abgleich & Ausgabe:** Domains aus der geladenen Whitelist werden aus den Blocklisten herausgefiltert. Geänderte Listen werden alphabetisch sortiert im Format `||domain^` nach `blocklists/` geschrieben (`existing_domains_match()` verhindert unnötige Schreibvorgänge bei unveränderten Listen).

**[Nach oben](#toc)**

---

## 📦 Übersicht aller 17 Kategorien & Quell-Dateien <a name="kategorien"></a>

| Kategorie | Quell-Datei (`CATEGORIES`) | Ziel-Blockliste |
|:----------|:---------------------------|:----------------|
| `ads` | `sources/ads.raw` | `blocklists/techrzn_ads.txt` |
| `tracking` | `sources/tracking.raw` | `blocklists/techrzn_tracking.txt` |
| `malware` | `sources/malware.raw` | `blocklists/techrzn_malware.txt` |
| `phishing` | `sources/phishing.raw` | `blocklists/techrzn_phishing.txt` |
| `threat_intel` | `sources/threat_intel.raw` | `blocklists/techrzn_threat_intel.txt` |
| `fakeshops` | `sources/fakeshops.raw` | `blocklists/techrzn_fakeshops.txt` |
| `gambling` | `sources/gambling.raw` | `blocklists/techrzn_gambling.txt` |
| `crypto` | `sources/techrzn-crypto.raw` | `blocklists/techrzn_crypto.txt` |
| `dating` | `sources/dating.raw` | `blocklists/techrzn_dating.txt` |
| `spam` | `sources/spam.raw` | `blocklists/techrzn_spam.txt` |
| `fake_science` | `sources/fake_science.raw` | `blocklists/techrzn_fake_science.txt` |
| `bypass` | `sources/bypass.raw` | `blocklists/techrzn_bypass.txt` |
| `native_tracker` | `sources/native_tracker.raw` | `blocklists/techrzn_native_tracker.txt` |
| `popups` | `sources/popups.raw` | `blocklists/techrzn_popups.txt` |
| `domain_squatting` | `sources/domain_squatting.raw` | `blocklists/techrzn_domain_squatting.txt` |
| `jugendschutz` | `sources/jugendschutz.raw` | `blocklists/techrzn_jugendschutz.txt` |
| `nrd` | `sources/newly_registered_domains.raw` | `blocklists/techrzn_nrd.txt` |

> **Tipp:** Trage die konkreten URLs aus deinen `sources/*.raw`-Dateien (am besten zusammen mit der jeweiligen Lizenzangabe) direkt in die entsprechenden Abschnitte dieser `SOURCES.md` ein, damit Besucher sofort sehen, welche Feeds in welcher Kategorie stecken.

**[Nach oben](#toc)**

---

## 🛡️ Whitelist-Quellen <a name="whitelist-quellen"></a>

Die Whitelist (`blocklists/techrzn_whitelist.txt`) wird aus zwei Quellen gespeist:

1. **Lokale Whitelist:** `sources/whitelist.raw` (eigene gepflegte Ausnahmen).
2. **Externe Remote-Whitelist (`REMOTE_WHITELIST_URLS`):**
   * `https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/whitelist-referral.txt`

**[Nach oben](#toc)**

---

## ⚖️ Lizenzen, Urheberrecht & Haftung <a name="lizenzen"></a>

* **Eigenständige Quelllizenzen:** Jede in `sources/*.raw` oder `REMOTE_WHITELIST_URLS` verwendete externe Quelle unterliegt den Lizenz- und Nutzungsbedingungen ihres jeweiligen Betreibers/Autors.
* **GPLv3-Ausrichtung:** Die fertigen Listen der **TechRZN Blocklist Collection** werden unter der **GNU General Public License v3.0 (GPL-3.0)** bereitgestellt. Bei der Auswahl externer Feeds wird darauf geachtet, dass deren Lizenzen mit einer GPLv3-Weitergabe vereinbar sind.
* **Drittmarken & Eigenverantwortung:** Namen und Projekte Dritter gehören ihren jeweiligen Inhabern; eine Nennung bedeutet keine Partnerschaft oder Befürwortung. Wer die Listen kommerziell oder in Organisationen einsetzt, prüft eigenverantwortlich sowohl die **GPL-3.0** als auch etwaige Vorgaben der jeweiligen Upstream-Quellen.
* **Urheberrecht an Website & Code:** Das Layout, Design, Branding (**TechRZN**) sowie nicht unter GPLv3 stehende Bestandteile dieser Website unterliegen dem Urheberrecht von **Jörg Berns** (Kleve, Deutschland).
* **Keine Gewähr & keine Rechtsberatung:** Die Bereitstellung erfolgt ohne Gewährleistung im Sinne der §§ 15 und 16 der GPL-3.0 und stellt keine Rechtsberatung dar. Hinweise zu Lizenzen oder Quellen bitte per [GitHub-Issue](https://github.com/TechRZN-DNS/TechRZN-Blocklist-Collection/issues) oder an [info@techrzn.de](mailto:info@techrzn.de).

**[Nach oben](#toc)** · **[Zurück zur Übersicht](README.md)**
