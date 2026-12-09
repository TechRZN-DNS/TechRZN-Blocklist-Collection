# FAQ – TechRZN DNS Blocklist Collection

Ein praktischer Leitfaden zur Funktionsweise der **TechRZN-Blocklists**, welche Liste zu deinem Setup passt, wie die automatisierte Deduplizierung funktioniert und warum bestimmte Domains bewusst nicht blockiert werden. Falls dir ein Fachbegriff unbekannt ist, findest du am Ende im [Glossar](#glossar) alle wichtigen Erklärungen.

## Inhaltsverzeichnis

1. [Schnellstart-Anleitung (Quick Setup)](#quicksetup)
2. [Welche TechRZN-Liste soll ich verwenden?](#whatshouldiuse)
3. [Kann ich mehrere Listen gleichzeitig kombinieren?](#combining)
4. [Welches Format brauche ich für meinen DNS-Server oder Adblocker?](#formats)
5. [Wie funktioniert die automatische Bereinigung & Deduplizierung?](#pipeline)
6. [Warum werden Werbeanzeigen in YouTube, Spotify oder Apps nicht blockiert?](#inappads)
7. [Warum werden Cookie-Banner (CMPs) nicht blockiert?](#cmps)
8. [Wie aktuell sind die Listen und wie oft werden sie gebaut?](#updates)
9. [Woher stammen die Daten?](#sources)
10. [Was passiert, wenn eine legitime Seite nicht mehr lädt (False Positive)?](#falsepositives)
11. [Support & Probleme melden](#support)
12. [Lizenzierung, Urheberrecht & Haftung](#licensing)
    - [Was bedeutet die GPL-3.0 für die Blocklisten?](#gplusecases)
    - [Urheberrecht für Design & Infrastruktur (`techrzn.com`)](#copyright)
    - [Haftungsausschluss](#liability)
13. [Glossar](#glossar)

---

## <a name="quicksetup"></a> 1. Schnellstart-Anleitung (Quick Setup)

Der schnellste Weg zu einem sauberen DNS-Schutz ohne lange Theorie:

1. **System & Format bestimmen:** Nutzt du einen netzwerkweiten DNS-Blocker wie **AdGuard Home**, **Pi-hole** oder **TechnitiumDNS**, schützt du alle Geräte im Heimnetz gleichzeitig. Browser-Blocker wie **uBlock Origin** oder **Brave** schützen nur den jeweiligen Browser – die Kombination aus beidem bietet den besten Schutz.
2. **Passende Liste wählen:** Starte für den Alltag mit einer der Kernlisten (z. B. Ads/Tracker) und ergänze bei Bedarf Spezialfilter wie **Malware**, **Phishing**, **Ransomware**, **Native Tracking** oder **Jugendschutz** (siehe [Abschnitt 2](#whatshouldiuse) sowie [MY_BLOCKLIST.md](MY_BLOCKLIST.md)).
3. **Link auf dem TechRZN Filter-Hub kopieren:** Öffne [techrzn.com](https://techrzn.com) oder das [GitHub-Repository](https://github.com/TechRZN-DNS/TechRZN-Blocklist-Collection) und kopiere die Raw-URL der gewünschten Liste.
4. **In deinem DNS-Server eintragen:**
   - **AdGuard Home:** *Filter ➔ DNS-Sperrlisten ➔ Sperrliste hinzufügen ➔ Eigene Liste hinzufügen*, Namen vergeben, URL einfügen und speichern.
   - **Pi-hole:** *Group Management ➔ Lists*, URL unter *Address* einfügen, **Add blocklist** klicken und anschließend unter *Tools ➔ Update Gravity* auf **Update** klicken.
5. **Browser-Blocker ergänzen:** Installiere zusätzlich uBlock Origin oder aktiviere Brave Shields (Empfehlung: bei Verwendung von AdGuard Home doppelte Filterlisten im Browser deaktivieren, um Ressourcen zu sparen).
6. **Funktion im Query-Log prüfen:** Surfe ein paar Minuten und prüfe im Anfrageprotokoll deines DNS-Servers, ob geblockte Anfragen erscheinen.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="whatshouldiuse"></a> 2. Welche TechRZN-Liste soll ich verwenden?

Die **TechRZN-Blocklist-Collection** umfasst **27 spezialisierte Module** (1 Whitelist + 26 Blocklisten – vollständige Liste in [MY_BLOCKLIST.md](MY_BLOCKLIST.md)). Statt einer einzigen riesigen Liste kannst du gezielt die Kategorien aktivieren, die zu deinem Haushalt oder Netzwerk passen:

| Kategorie | Empfohlen für | Risiko von Einschränkungen (False Positives) |
|:---|:---|:---|
| **Basis-Schutz (Ads, Tracking, Popups)** | Alle Setups – blockiert klassische Werbenetzwerke, Tracking-Dienste und Layer-Popups | Gering. Ideal für den unbetreuten Alltagsbetrieb |
| **Security (Malware, Ransomware, Phishing, Threat Intel, Fraud)** | Alle Setups – schützt vor Schadsoftware, Erpressungstrojanern, Phishing, Botnetzen und Fakeshops | Sehr gering. Sollte in keinem Setup fehlen |
| **Native Tracking (Smart-TV & Geräte-Telemetrie)** | Haushalte mit Smart-TVs (Samsung, LG, Philips), Windows-PCs und Smartphones | Gering bis moderat. Kann Hersteller-Telemetrie einschränken |
| **Jugendschutz & NSFW (Optional)** | Familiennetzwerke und Kinder-Geräte | Moderat bis hoch (gewollt strikte Filterung) |
| **High-Security & Sonderfilter (NRD, Squatting, DynDNS, Bypass, Social, Piracy)** | Erfahrene Admins, die bei Bedarf selbst Domains freigeben können | Moderat bis hoch. Kann Komfortfunktionen oder bestimmte Plattformen blockieren |

> [!TIP]
> **Empfehlung für den Einstieg:** Kombiniere die **TechRZN Whitelist** (als Allowlist) mit **Ads**, **Tracking**, **Malware**, **Phishing**, **Fraud & Fakeshops** sowie **Native Tracking**. Diese Kombination deckt den Großteil unerwünschter Verbindungen ab, ohne den Alltag im Heimnetz zu stören.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="combining"></a> 3. Kann ich mehrere Listen gleichzeitig kombinieren?

**Ja.** Die spezialisierten TechRZN-Listen sind genau dafür entwickelt worden, modular miteinander kombiniert zu werden (z. B. Ads + Tracking + Malware/Phishing + Native Tracking).

**Worauf du achten solltest:**
- **Keine doppelten Listen laden:** Lade nicht dieselbe Liste in zwei verschiedenen Formaten gleichzeitig.
- **Kombination mit HaGeZi-Listen:** Wenn du bereits eine große Multi-Liste von HaGeZi (z. B. *Pro* oder *Pro++*) einsetzt, nutze die TechRZN-Speziallisten gezielt als Ergänzung für Bereiche, die du noch feiner steuern möchtest. AdGuard Home und Pi-hole deduplizieren identische Regeln beim Einlesen automatisch.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="formats"></a> 4. Welches Format brauche ich für meinen DNS-Server oder Adblocker?

Die TechRZN-Domainlisten werden standardmäßig in der kompakten **Adblock-Syntax** (`||example.com^`) ausgeliefert. Unsere IP-Liste (`techrzn_ips.txt`) nutzt reines IP-/CIDR-Format für Firewalls.

| Format | Syntax-Beispiel | Geeignet für |
|:---|:---|:---|
| **Adblock-Syntax (Standard)** | `\|\|example.com^` | AdGuard Home, Pi-hole (v6+), uBlock Origin, Brave Shields |
| **IP / CIDR (Firewall-Liste)** | `203.0.113.0/24` | OPNsense, pfSense, Router-Firewalls, IP-Sets |

> [!NOTE]
> **Hinweis zu Brave & Chrome:** Wenn du bereits **AdGuard Home** mit den TechRZN-Listen netzwerkweit einsetzt, musst du die Listen nicht zusätzlich im Browser abonnieren. Das vermeidet doppelte Prüfungen und spart Arbeitsspeicher.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="pipeline"></a> 5. Wie funktioniert die automatische Bereinigung & Deduplizierung?

Alle Listen der **TechRZN-Blocklist-Collection** werden vollautomatisiert über unsere Python-Build-Pipeline (`scripts/build.py`) und **GitHub Actions** erzeugt und validiert:

1. **Syntax-Normalisierung & IDNA:** Unterschiedliche Quellformate (Hosts, Adblock, Plain-Domains) werden in ein einheitliches Adblock-Format (`||domain.tld^`) überführt und Umlaut-Domains sauber in Punycode (IDNA) konvertiert.
2. **Strikte Validierung:** Ungültige Zeichen, Kommentare, lokale/reservierte TLDs (`.local`, `.lan`, `.home` etc.), bekannte Tippfehler-TLDs (`.con`, `.cmo`, `.deu` etc.) sowie Domains über 253 Zeichen werden automatisch herausgefiltert.
3. **Deduplizierung:** Doppelte Einträge innerhalb einer Liste werden restlos entfernt, um den RAM-Verbrauch auf deinem DNS-Server minimal zu halten.
4. **Größen- und Stabilitätskontrolle:** Ein automatisches Hard-Limit von **1.200.000 Einträgen pro Liste** schützt davor, dass fehlerhafte Upstream-Quellen eine Liste unkontrolliert aufblähen und schwächere Router oder DNS-Blocker überlasten.
5. **Whitelist-Abgleich:** Bekannte False Positives werden vor der Veröffentlichung automatisch gegen die globale TechRZN-Whitelist geprüft und entfernt.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="inappads"></a> 6. Warum werden Werbeanzeigen in YouTube, Spotify oder Apps nicht blockiert?

Das ist eine technische Grenze der **DNS-Filterung** und kein Fehler der Listen:

Ein DNS-Blocker entscheidet nur anhand des **Domainnamens**, ob eine Verbindung erlaubt wird. Plattformen wie **YouTube, Spotify, Twitch, Instagram oder Facebook** liefern ihre Werbevideos und Banner über **exakt dieselben Domains und Server** aus wie die eigentlichen Inhalte. Würde man diese Domain per DNS blockieren, wäre der gesamte Dienst nicht mehr nutzbar.

**Die Lösung (Defense-in-Depth):**
- **Netzwerkebene (DNS):** AdGuard Home / Pi-hole mit TechRZN-Listen blockiert alle externen Tracker, Telemetrie-Server, Werbenetzwerke und Schadsoftware-Domains auf allen Geräten (inklusive Smart-TVs und IoT).
- **Browserebene (Content-Blocker):** Erweiterungen wie **uBlock Origin** oder **Brave Shields** analysieren den Seiteninhalt direkt im Browser und blenden Werbeelemente aus, die von derselben Domain stammen.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="cmps"></a> 7. Warum werden Cookie-Banner (CMPs) nicht blockiert?

Consent Management Platforms (CMPs wie *OneTrust*, *Cookiebot* oder *Usercentrics*) werden auf DNS-Ebene bewusst **nicht pauschal blockiert**:

- Viele Websites verweigern den Seitenaufbau, blockieren das Scrollen oder deaktivieren eingebettete Videos/Karten komplett, wenn das Consent-Skript per DNS nicht geladen werden kann.
- Zudem nimmst du dir damit die Möglichkeit, aktiv auf „Alle ablehnen“ zu klicken.
- Für das automatische Wegklicken oder Ausblenden von Cookie-Bannern sind spezialisierte Browser-Erweiterungen (z. B. *I still don't care about cookies* oder entsprechende Filter in uBlock Origin) deutlich besser geeignet, da sie gezielt Ausnahmen pro Website setzen können.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="updates"></a> 8. Wie aktuell sind die Listen und wie oft werden sie gebaut?

Die Build-Pipeline läuft **automatisiert täglich über GitHub Actions**. Sobald ein Build abgeschlossen ist, stehen die aktualisierten Listen sofort im Repository, als GitHub Release und über den [TechRZN Filter-Hub](https://techrzn.com) bereit.

- **Empfohlenes Update-Intervall in AdGuard Home / Pi-hole:** Stelle das Aktualisierungsintervall in deinem DNS-Server auf **12 bis 24 Stunden**. Häufigere Abfragen sind nicht nötig und schonen sowohl deine Bandbreite als auch die Server-Infrastruktur.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="sources"></a> 9. Woher stammen die Daten?

Die TechRZN-Listen kombinieren geprüfte, öffentlich zugängliche Open-Source-Threat-Feeds und Community-Filterlisten (u. a. **HaGeZi**, **RPList**, **AdGuard Team** und **Abuse.ch**) mit eigenen Analysen aus realen Netzwerk-Logs, Telemetrie-Auswertungen und Community-Meldungen. Eine vollständige Übersicht findest du in [SOURCES.md](SOURCES.md).

Jede Quelle durchläuft vor der Veröffentlichung die TechRZN-Bereinigungs- und Validierungs-Pipeline (siehe [Abschnitt 5](#pipeline)), damit keine fehlerhaften Regeln oder bekannten False Positives ungeprüft übernommen werden.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="falsepositives"></a> 10. Was passiert, wenn eine legitime Seite nicht mehr lädt (False Positive)?

Auch bei sorgfältiger Pflege kann es vorkommen, dass eine benötigte Subdomain einer Website oder App blockiert wird:

1. **Query-Log prüfen:** Öffne das Anfrageprotokoll in AdGuard Home oder Pi-hole unmittelbar nach dem Auftreten des Fehlers und filtere nach *Blockiert*.
2. **Verursacher identifizieren:** Oft ist nicht die Hauptdomain der Website blockiert, sondern ein eingebundener Dienst (z. B. ein Login-Provider, CDN oder Zahlungsdienstleister).
3. **Sofort-Hilfe (Allowlist):** Gib die betroffene Domain in deinem DNS-Server lokal frei (z. B. in AdGuard Home über den Button *Freigeben* direkt im Query-Log).
4. **An TechRZN melden:** Melde die Domain gerne über GitHub, damit sie dauerhaft in die globale TechRZN-Whitelist aufgenommen werden kann (siehe [Abschnitt 11](#support)).

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="support"></a> 11. Support & Probleme melden

Du hast einen **False Positive** entdeckt oder eine aktive **Phishing-/Tracking-Domain** gefunden, die noch nicht blockiert wird?

- **GitHub Issues:** Öffne ein Ticket im [TechRZN-Blocklist-Collection Issue-Tracker](https://github.com/TechRZN-DNS/TechRZN-Blocklist-Collection/issues) und wähle die passende Vorlage:
  - **„✅ Allowlist-Anfrage (False Positive melden)“** für fälschlicherweise blockierte Domains
  - **„🛡️ Denylist-Anfrage (Neue Domain melden)“** für neue Werbe-, Tracking-, Phishing- oder Fakeshop-Domains
- **Sicherheitslücken im Code/Workflow:** Bitte nicht öffentlich als Issue posten, sondern vertraulich über **Security ➔ Advisories** melden (siehe [SECURITY.md](SECURITY.md)).

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="licensing"></a> 12. Lizenzierung, Urheberrecht & Haftung

Bei **TechRZN** gelten klare und strikt getrennte Regelungen für die offenen Blocklisten einerseits und das Web-Portal bzw. die Markenidentität andererseits:

### <a name="gplusecases"></a> Was bedeutet die GPL-3.0 für die Blocklisten?

Alle DNS-Blocklisten, Whitelists und Build-Skripte der **TechRZN-Blocklist-Collection** stehen unter der **GNU General Public License v3.0 (GPL-3.0)** (siehe [LICENSE](LICENSE)):

- **Freie Nutzung:** Du darfst die Listen privat und kommerziell kostenlos in deinem DNS-Server, Router oder Browser einsetzen.
- **Weitergabe & Anpassung:** Du darfst die Listen teilen, forken und verändern – unter der Bedingung, dass abgeleitete Werke ebenfalls unter der **GPL-3.0** veröffentlicht werden, die Lizenz beiliegt und die Herkunft (**TechRZN**) transparent genannt wird.

### <a name="copyright"></a> Urheberrecht für Design & Infrastruktur (`techrzn.com`)

Die **GPL-3.0 gilt ausschließlich für die Blocklist-Dateien und Skripte** im Repository.
Das visuelle Design, Layout, HTML/CSS/JS-Code (`index.html`), Grafiken, Logos sowie der Markenname **TechRZN** auf [techrzn.com](https://techrzn.com) unterliegen dem **Urheberrecht (All Rights Reserved)** von **Jörg Berns (TechRZN)** und dürfen ohne ausdrückliche schriftliche Genehmigung nicht kopiert, geklont oder unter fremdem Namen veröffentlicht werden.

### <a name="liability"></a> Haftungsausschluss

Die Nutzung der Blocklisten erfolgt auf eigene Verantwortung. Die Listen werden „wie besehen“ (*as-is*) ohne Gewähr auf Vollständigkeit, Fehlerfreiheit oder ununterbrochene Verfügbarkeit bereitgestellt. Für eventuelle Einschränkungen einzelner Websites, Apps oder Dienste sowie für daraus entstehende Schäden wird keine Haftung übernommen.

**[Nach oben](#inhaltsverzeichnis)**

---

## <a name="glossar"></a> 13. Glossar

| Begriff | Erklärung |
|:---|:---|
| **Adblock-Syntax** | Filterformat (z. B. `\|\|domain.tld^`), das von AdGuard Home, Pi-hole, uBlock Origin und Brave verstanden wird und automatisch alle Subdomains einschließt. |
| **AdGuard Home** | Selbstgehosteter DNS-Server, der Werbung, Tracker und Schadsoftware netzwerkweit für alle verbundenen Geräte blockiert. |
| **Allowlist (Whitelist)** | Ausnahmeliste für Domains, die trotz aktiver Sperrlisten immer durchgelassen werden. |
| **CNAME-Cloaking** | Technik, bei der Tracker über eine scheinbar harmlose Subdomain der besuchten Website eingebunden werden, die per DNS-CNAME auf einen Tracking-Server verweist. |
| **Deduplizierung** | Automatischer Bereinigungsschritt, der doppelte Einträge entfernt, um Speicherplatz und Ladezeiten im DNS-Server zu reduzieren. |
| **DNS (Domain Name System)** | Das „Telefonbuch des Internets“, das Domainnamen in IP-Adressen übersetzt. |
| **DoH / DoT / DoQ** | Verschlüsselte DNS-Protokolle (*DNS-over-HTTPS*, *DNS-over-TLS*, *DNS-over-QUIC*), die DNS-Anfragen vor Mitlesen und Manipulation schützen. |
| **False Positive** | Eine eigentlich harmlose oder benötigte Domain, die versehentlich durch eine Sperrliste blockiert wird. |
| **GPL-3.0** | Offene Copyleft-Lizenz, unter der die TechRZN-Blocklisten und Build-Skripte veröffentlicht sind. |
| **Query-Log** | Anfrageprotokoll eines DNS-Servers, in dem alle erlaubten und blockierten Domain-Anfragen live eingesehen werden können. |
| **TIF (Threat Intelligence Feeds)** | Sicherheitslisten mit aktiv gemeldeten Malware-, Phishing- und Command-and-Control-Domains. |

**[Nach oben](#inhaltsverzeichnis)**
