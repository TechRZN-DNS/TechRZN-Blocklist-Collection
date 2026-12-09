# 🤝 Mitwirken an TechRZN / Contributing to TechRZN

[Deutsch](#wie-kann-ich-helfen) | [English below](#english-version)

Vielen Dank, dass du helfen möchtest, den **TechRZN Filter-Hub** (`https://techrzn.com`) und die **TechRZN-Blocklist-Collection** noch besser zu machen!

### 🛡️ <a name="wie-kann-ich-helfen"></a> Wie kann ich helfen?
1. **Neue Domains melden:** Wenn du eine Domain findest, die Werbung schaltet, trackt oder gefährlich ist (z. B. Malware, Ransomware, Phishing, Fraud & Fakeshops, Squatting oder schädliche Krypto-Domains), erstelle bitte ein [Issue](https://github.com/TechRZN-DNS/TechRZN-Blocklist-Collection/issues/new/choose) über die Vorlage **„🛡️ Denylist-Anfrage (Neue Domain melden)“**.
2. **Fehlblockierungen (False Positives):** Wenn eine legitime Seite oder ein Systemdienst trotz Filter nicht mehr funktioniert, melde das bitte über die Vorlage **„✅ Allowlist-Anfrage (False Positive melden)“**, damit wir die Domain prüfen und ggf. in die Whitelist (`techrzn_whitelist.txt`) aufnehmen können.
3. **Verbesserungen:** Hast du Ideen für die Build-Skripte (`scripts/`), die GitHub Actions oder die Listenstruktur? Pull Requests sind willkommen!

### 📝 Regeln
- Bitte bleib höflich und sachlich.
- Gib bei Meldungen immer an, welche **Domain** betroffen ist, welches **Modul** (siehe [MY_BLOCKLIST.md](MY_BLOCKLIST.md), z. B. Ads, Tracking, Malware, Ransomware, Phishing, Fraud, Squatting, NRD, Crypto) es betrifft und was genau das Problem ist (z. B. *"Werbung wird trotz Filter angezeigt"* oder *"Login auf beispiel.de blockiert"*).
- **Sicherheitslücken** im Code oder Workflow bitte **nicht** öffentlich als Issue posten, sondern vertraulich über **Security ➔ Advisories** melden (siehe [SECURITY.md](SECURITY.md)).

### ⚖️ Lizenz & Urheberrecht bei Beiträgen
- **Build-Skripte, Quellen & Blocklisten:** Mit deiner Einreichung erklärst du dich einverstanden, dass dein Beitrag unter der **GNU General Public License v3.0 (GPLv3)** veröffentlicht wird (siehe [LICENSE](LICENSE)).
- **Website-Design, Branding & UI-Assets:** **Copyright &copy; 2026 Jörg Berns (TechRZN)**. Alle Rechte vorbehalten.

---

## 🇺🇸 <a name="english-version"></a> English Version

Thank you for your interest in improving the **TechRZN Filter-Hub** (`https://techrzn.com`) and the **TechRZN-Blocklist-Collection**!

### 🛡️ How can I contribute?
1. **Report new domains:** If you find a domain that serves ads, tracks users, or is malicious (e.g., malware, ransomware, phishing, fraud & fake shops, squatting, or harmful crypto domains), please open an [Issue](https://github.com/TechRZN-DNS/TechRZN-Blocklist-Collection/issues/new/choose) using the **“🛡️ Denylist-Anfrage (Neue Domain melden)”** template.
2. **False Positives:** If a legitimate website or system service stops working despite filtering, please report it via the **“✅ Allowlist-Anfrage (False Positive melden)”** template so we can review it and add it to the whitelist (`techrzn_whitelist.txt`) if appropriate.
3. **Improvements:** Do you have ideas for the build scripts (`scripts/`), GitHub Actions, or repository structure? Pull requests are welcome!

### 📝 Guidelines
- Please be respectful and constructive.
- Always specify the affected **domain**, the relevant **module** (see [MY_BLOCKLIST.md](MY_BLOCKLIST.md), e.g., Ads, Tracking, Malware, Ransomware, Phishing, Fraud, Squatting, NRD, Crypto), and describe the exact issue (e.g., *"Ads are still visible despite the filter"* or *"Login on example.com blocked"*).
- Please do **not** disclose code or workflow **security vulnerabilities** in public issues—report them privately via **Security ➔ Advisories** (see [SECURITY.md](SECURITY.md)).

### ⚖️ Licensing & Copyright for Contributions
- **Build scripts, sources & blocklists:** By submitting a contribution, you agree that it will be licensed under the **GNU General Public License v3.0 (GPLv3)** (see [LICENSE](LICENSE)).
- **Website design, branding & UI assets:** **Copyright &copy; 2026 Jörg Berns (TechRZN)**. All rights reserved.

---
*TechRZN – Keep it clean, keep it safe.*
