# TechRZN Blocklisten – Übersicht nach Zweck

Übersicht aller 27 Module im Ordner `blocklists/` des Repositories `TechRZN-DNS/TechRZN-Blocklist-Collection` (Webseite: [techrzn.com](https://techrzn.com)).

## 1. System & Kompatibilität (False-Positive-Schutz)

| Modul | Zweck | Link |
| :--- | :--- | :--- |
| **Whitelist** | Verhindert Fehlblockierungen bei System- & Streaming-Diensten (als Allowlist eintragen) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_whitelist.txt) |

## 2. Sicherheit, Malware, Phishing & Bedrohungsabwehr

| Modul | Zweck | Link |
| :--- | :--- | :--- |
| **Malware** | Schutz vor Schadsoftware und Command-&-Control-Servern | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_malware.txt) |
| **Ransomware** | Spezifischer Schutz vor Erpressungstrojanern und Ransomware-Infrastruktur | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ransomware.txt) |
| **Phishing** | Schutz vor gefälschten Login-Seiten und Scams | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_phishing.txt) |
| **Threat Intel** | Botnetze und aktive Bedrohungsquellen | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_threat_intel.txt) |
| **DNSBunker** | Kuratierte Bedrohungs- und Sicherheitsfeeds (DNSBunker-Integration) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dnsbunker.txt) |
| **NRD** | Frisch registrierte Domains (Newly Registered Domains) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nrd.txt) |
| **Squatting** | Abwehr von Lookalike- und Typosquatting-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_squatting.txt) |
| **DynDNS** | Dynamische DNS-Dienste (häufig für C2-Server und Phishing genutzt) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dyn_dns.txt) |
| **IPs** | Manuell gepflegte IP- und Netzwerk-Sperrliste (für Firewall-Ebene) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ips.txt) |

## 3. Privatsphäre, Werbung, Tracking & Telemetrie

| Modul | Zweck | Link |
| :--- | :--- | :--- |
| **Ads** | Blockiert Werbenetzwerke und Ad-Server | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ads.txt) |
| **Affiliate** | Blockiert Affiliate-Tracking- und Redirect-Netzwerke | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_affiliate.txt) |
| **Tracking** | Web-Analytics, Tracker und Telemetrie | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_tracking.txt) |
| **Native Tracking** | Geräte-, Hersteller- und Smart-TV-Telemetrie | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_native_tracking.txt) |
| **Popups** | Blockiert störende Popup- und Layer-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_popups.txt) |
| **Bypass** | Blockiert VPN-, Proxy- und DNS-Umgehungsdienste | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_bypass.txt) |

## 4. Betrugsschutz, Finanzen & Desinformation

| Modul | Zweck | Link |
| :--- | :--- | :--- |
| **Fraud & Fakeshops** | Sperrt bekannte Betrugs-, Scam- und Fakeshop-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fraud.txt) |
| **Crypto** | Blockiert Browser-Miner und schädliche Krypto-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_crypto.txt) |
| **Spam** | Filtert Spam- und aggressive Marketing-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam.txt) |
| **Spam TLDs** | Blockiert Top-Level-Domains mit extrem hohem Spam- und Missbrauchsanteil | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam_tlds.txt) |
| **Fake Science** | Pseudowissenschaftliche und irreführende Quellen | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fake_science.txt) |

## 5. Familie, Jugendschutz & Freizeitfilter (Optional)

| Modul | Zweck | Link |
| :--- | :--- | :--- |
| **Jugendschutz** | Optionaler Schutz vor jugendgefährdenden Inhalten | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_jugendschutz.txt) |
| **NSFW** | Blockiert nicht jugendfreie / nicht arbeitsplatzgeeignete Inhalte | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nsfw.txt) |
