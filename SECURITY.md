# Security Policy – TechRZN

## Unterstützte Versionen

Sicherheitsupdates werden ausschließlich für den aktuellen Stand im `main`-Branch bereitgestellt. Ältere Releases oder archivierte Stände werden nicht aktiv gewartet.

| Version | Unterstützt |
| :--- | :---: |
| Aktueller `main`-Branch | :white_check_mark: |
| Ältere Releases / Archiv | :x: |

## Geltungsbereich & Abgrenzung

* **Sicherheitsrelevant (bitte privat melden):** Schwachstellen in Build-Skripten (`scripts/`), GitHub Actions Workflows, Website-Code (`index.html`) oder Manipulationsmöglichkeiten an der Build-Pipeline.
* **Nicht sicherheitsrelevant (bitte reguläres Issue nutzen):** Fehlalarme (*False Positives* – versehentlich blockierte Domains) oder Vorschläge für neue Filterregeln gehören nicht in die Security Advisories, sondern in die regulären **GitHub Issues** über die Vorlagen **„Allowlist-Anfrage (False Positive melden)“** bzw. **„Denylist-Anfrage (Neue Domain melden)“**.

## Sicherheitslücken melden

**Öffentliche Meldungen von Sicherheitslücken über reguläre Issues werden nicht toleriert und umgehend entfernt.** Sicherheitsrelevante Schwachstellen sind vertraulich und ausschließlich über die private Meldefunktion von GitHub einzureichen:

1. Öffne den Tab **„Security“** in diesem Repository.
2. Wähle links den Punkt **„Advisories“**.
3. Klicke auf **„Report a vulnerability“**, um den Bericht privat zu übermitteln.

### Ablauf nach der Meldung
Nach Eingang der Meldung erfolgt in der Regel innerhalb von **48 bis 72 Stunden** eine erste Sichtung. Bestätigte Schwachstellen werden im `main`-Branch behoben, bevor gegebenenfalls eine öffentliche Bekanntgabe erfolgt.

---

# Security Policy – TechRZN (English)

## Supported Versions

Security updates are provided exclusively for the latest state of the `main` branch. Older releases and archived versions are not actively maintained.

| Version | Supported |
| :--- | :---: |
| Current `main` branch | :white_check_mark: |
| Older releases / Archive | :x: |

## Scope & False Positives

* **Security-relevant (report privately):** Vulnerabilities in build scripts (`scripts/`), GitHub Actions workflows, website code (`index.html`), or build pipeline integrity issues.
* **Non-security reports (use standard Issues):** False positives (legitimate domains accidentally blocked) or filter requests should be submitted via regular **GitHub Issues** using the **“Allowlist-Anfrage (False Positive melden)”** or **“Denylist-Anfrage (Neue Domain melden)”** templates, not Security Advisories.

## Reporting a Vulnerability

**Public disclosure of security vulnerabilities via standard GitHub Issues is not permitted and will be removed immediately.** Please report security issues privately through GitHub's built-in advisory system:

1. Go to the **Security** tab of this repository.
2. Select **Advisories** in the left sidebar.
3. Click **Report a vulnerability** to submit your report privately.

### Disclosure Process
Submitted reports are typically reviewed within **48 to 72 hours**. Once verified, a fix is developed and deployed to the `main` branch prior to any public advisory.
