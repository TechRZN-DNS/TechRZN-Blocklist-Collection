# TechRZN Blocklisten – Übersicht nach Zweck

Übersicht aller 27 Module im Ordner `blocklists/` des Repositories `TechRZN-DNS/TechRZN-Blocklist-Collection` (Webseite: [techrzn.com](https://techrzn.com)).

## 1. System & Kompatibilität (False-Positive-Schutz)

| Modul | Datei | Zweck | Link |
| :--- | :--- | :--- | :--- |
| **Whitelist** | `techrzn_whitelist.txt` | Verhindert Fehlblockierungen bei System- & Streaming-Diensten (als Allowlist eintragen) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_whitelist.txt) |

## 2. Sicherheit, Malware, Phishing & Bedrohungsabwehr

| Modul | Datei | Zweck | Link |
| :--- | :--- | :--- | :--- |
| **Malware** | `techrzn_malware.txt` | Schutz vor Schadsoftware und Command-&-Control-Servern | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_malware.txt) |
| **Ransomware** | `techrzn_ransomware.txt` | Spezifischer Schutz vor Erpressungstrojanern und Ransomware-Infrastruktur | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ransomware.txt) |
| **Phishing** | `techrzn_phishing.txt` | Schutz vor gefälschten Login-Seiten und Scams | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_phishing.txt) |
| **Threat Intel** | `techrzn_threat_intel.txt` | Botnetze und aktive Bedrohungsquellen | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_threat_intel.txt) |
| **DNSBunker** | `techrzn_dnsbunker.txt` | Kuratierte Bedrohungs- und Sicherheitsfeeds (DNSBunker-Integration) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dnsbunker.txt) |
| **NRD** | `techrzn_nrd.txt` | Frisch registrierte Domains (Newly Registered Domains) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nrd.txt) |
| **Squatting** | `techrzn_squatting.txt` | Abwehr von Lookalike- und Typosquatting-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_squatting.txt) |
| **DynDNS** | `techrzn_dyn_dns.txt` | Dynamische DNS-Dienste (häufig für C2-Server und Phishing genutzt) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dyn_dns.txt) |
| **IPs** | `techrzn_ips.txt` | Manuell gepflegte IP- und Netzwerk-Sperrliste (für Firewall-Ebene) | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ips.txt) |

## 3. Privatsphäre, Werbung, Tracking & Telemetrie

| Modul | Datei | Zweck | Link |
| :--- | :--- | :--- | :--- |
| **Ads** | `techrzn_ads.txt` | Blockiert Werbenetzwerke und Ad-Server | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_ads.txt) |
| **Affiliate** | `techrzn_affiliate.txt` | Blockiert Affiliate-Tracking- und Redirect-Netzwerke | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_affiliate.txt) |
| **Tracking** | `techrzn_tracking.txt` | Web-Analytics, Tracker und Telemetrie | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_tracking.txt) |
| **Native Tracking** | `techrzn_native_tracking.txt` | Geräte-, Hersteller- und Smart-TV-Telemetrie | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_native_tracking.txt) |
| **Popups** | `techrzn_popups.txt` | Blockiert störende Popup- und Layer-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_popups.txt) |
| **Bypass** | `techrzn_bypass.txt` | Blockiert VPN-, Proxy- und DNS-Umgehungsdienste | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_bypass.txt) |

## 4. Betrugsschutz, Finanzen & Desinformation

| Modul | Datei | Zweck | Link |
| :--- | :--- | :--- | :--- |
| **Fraud & Fakeshops** | `techrzn_fraud.txt` | Sperrt bekannte Betrugs-, Scam- und Fakeshop-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fraud.txt) |
| **Crypto** | `techrzn_crypto.txt` | Blockiert Browser-Miner und schädliche Krypto-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_crypto.txt) |
| **Spam** | `techrzn_spam.txt` | Filtert Spam- und aggressive Marketing-Domains | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam.txt) |
| **Spam TLDs** | `techrzn_spam_tlds.txt` | Blockiert Top-Level-Domains mit extrem hohem Spam- und Missbrauchsanteil | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_spam_tlds.txt) |
| **Fake Science** | `techrzn_fake_science.txt` | Pseudowissenschaftliche und irreführende Quellen | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_fake_science.txt) |

## 5. Familie, Jugendschutz & Freizeitfilter (Optional)

| Modul | Datei | Zweck | Link |
| :--- | :--- | :--- | :--- |
| **Jugendschutz** | `techrzn_jugendschutz.txt` | Optionaler Schutz vor jugendgefährdenden Inhalten | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_jugendschutz.txt) |
| **NSFW** | `techrzn_nsfw.txt` | Blockiert nicht jugendfreie / nicht arbeitsplatzgeeignete Inhalte | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_nsfw.txt) |
| **Gambling** | `techrzn_gambling.txt` | Sperrt Online-Casinos, Wetten und Glücksspiel | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_gambling.txt) |
| **Dating** | `techrzn_dating.txt` | Blockiert Dating-Plattformen im Netzwerk | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_dating.txt) |
| **Social** | `techrzn_social.txt` | Blockiert soziale Netzwerke und Kurzvideo-Plattformen | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_social.txt) |
| **Piracy** | `techrzn_piracy.txt` | Blockiert illegale Streaming-, Torrent- und Warez-Portale | [Raw](https://raw.githubusercontent.com/TechRZN-DNS/TechRZN-Blocklist-Collection/main/blocklists/techrzn_piracy.txt) |

---

**Maintainer:** Jörg Berns (TechRZN) · Kleve, Deutschland · Lizenz: GPLv3 (Code & Listen) / Urheberrecht (Design & Branding)
