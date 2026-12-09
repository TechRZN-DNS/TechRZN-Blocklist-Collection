from __future__ import annotations

from datetime import datetime, timezone
import ipaddress
import os
import re
import time
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# --- KONFIGURATION ---
# Die Keys bestimmen den Dateinamen "blocklists/techrzn_<KEY>.txt"
# und sind 1:1 auf deine index.htm abgestimmt.
# Reihenfolge bestimmt bei DEDUPLICATE_ACROSS_CATEGORIES = True die Prioritaet:
# 1. Kritische Sicherheit & Bedrohungen
# 2. Betrug, Taeuschung & Missbrauch
# 3. Werbung, Tracking & Telemetrie
# 4. Inhalts-, Netzwerk- & TLD-Filter
CATEGORIES: dict[str, str | list[str]] = {
    "malware": "sources/malware.raw",
    "phishing": "sources/phishing.raw",
    "ransomware": "sources/ransomware.raw",
    "threat_intel": "sources/threat_intel.raw",
    "dnsbunker": "sources/dnsbunker.raw",
    "nrd": "sources/newly_registered_domains.raw",
    "dyn_dns": "sources/dyndns.raw",
    "fraud": "sources/fakeshops.raw",               # erzeugt blocklists/techrzn_fraud.txt
    "squatting": "sources/domain_squatting.raw",     # erzeugt blocklists/techrzn_squatting.txt
    "crypto": "sources/techrzn-crypto.raw",
    "fake_science": "sources/fake_science.raw",
    "spam": "sources/spam.raw",
    "tracking": "sources/tracking.raw",
    "native_tracking": "sources/native_tracker.raw", # erzeugt blocklists/techrzn_native_tracking.txt
    "affiliate": "sources/affiliate.raw",
    "ads": "sources/ads.raw",
    "popups": "sources/popups.raw",
    "bypass": "sources/bypass.raw",
    "piracy": ["sources/piracy.raw", "sources/anti.piracy.raw"],
    "gambling": "sources/gambling.raw",
    "nsfw": "sources/nsfw.raw",
    "jugendschutz": "sources/jugendschutz.raw",
    "dating": "sources/dating.raw",                  # erzeugt blocklists/techrzn_dating.txt
    "social": "sources/social.raw",
    "spam_tlds": "sources/spam-tlds-adblock.raw",
}

# IP-Listen werden ebenfalls unter blocklists/ als reine IP-/CIDR-Listen gespeichert
IP_CATEGORIES: dict[str, str] = {
    "ips": "sources/ips.raw",           # erzeugt blocklists/techrzn_ips.txt
    "doh_ips": "sources/doh-ips.raw",   # erzeugt blocklists/techrzn_doh_ips.txt
}

OUTPUT_DIR = "blocklists"
IP_OUTPUT_DIR = "blocklists"
WL_DIR = "blocklists"
LOCAL_WHITELIST = "sources/whitelist.raw"
WHITELIST_OUTPUT_FILE = os.path.join(WL_DIR, "techrzn_whitelist.txt")
REMOTE_WHITELIST_URLS: list[str] = [
    "https://raw.githubusercontent.com/hagezi/dns-blocklists/main/adblock/whitelist-referral.txt",
]
HEADERS = {"User-Agent": "Mozilla/5.0 TechRZN-Bot/1.7"}

# False = nur melden/zaehlen, wenn Domains in mehreren Kategorien auftauchen
# True  = jede Domain nur in der ersten passenden Kategorie behalten
DEDUPLICATE_ACROSS_CATEGORIES = True

MAX_DOMAIN_LEN = 253
MAX_ENTRIES_PER_LIST = 1_500_000
REQUEST_TIMEOUT = (5, 60)

# Offensichtlich lokale, reservierte oder im DNS-Blocklisting unerwuenschte TLDs
BLOCKED_TLDS = {
    "local",
    "localhost",
    "localdomain",
    "lan",
    "home",
    "internal",
    "intranet",
    "corp",
    "arpa",
    "example",
    "invalid",
    "test",
    "onion",
}

# Haeufige Tippfehler bei bekannten Top-Level-Domains (.com, .de, .org, .net)
TYPO_TLDS = {
    "con",
    "cmo",
    "ocm",
    "comm",
    "coom",
    "vom",
    "xom",
    "dom",
    "deu",
    "ogr",
    "ofr",
    "orgg",
    "nett",
    "nte",
}

# TLD: entweder klassisch (2-24 Buchstaben) oder Punycode (xn--...)
DOMAIN_RE = re.compile(
    r"^[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
    r"(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)*"
    r"\.(?:xn--[a-z0-9-]{2,59}|[a-z]{2,24})$"
)

# Erlaubt zusaetzlich reine Top-Level-Domains (z. B. fuer spam_tlds)
TLD_ONLY_RE = re.compile(r"^(?:xn--[a-z0-9-]{2,59}|[a-z]{2,24})$")


def create_session() -> requests.Session:
    """Erstellt eine HTTP-Session mit Retry-Logik fuer transiente Netzwerk- und Serverfehler."""
    session = requests.Session()
    session.headers.update(HEADERS)

    retry = Retry(
        total=3,
        backoff_factor=1.0,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
        raise_on_status=False,
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session


def normalize_url(url: str) -> str:
    """Bereinigt fuehrende/nachfolgende Leerzeichen einer Quell-URL."""
    return url.strip()


def clean_domain(line: str, allow_tld: bool = False) -> str | None:
    """Normalisiert Hosts-, Adblock- und Domain-Zeilen und validiert Domains sowie optional TLDs."""
    line = line.strip().lower()
    if not line or line.startswith(("#", "!", "[")):
        return None

    # Adblock-Ausnahmen wie "@@||example.com^" fuer Whitelist-Eintraege entpacken
    if line.startswith("@@"):
        line = line[2:].strip()
        if not line:
            return None

    # Inline-Kommentare entfernen
    for sep in ("#", "!"):
        if sep in line:
            line = line.split(sep, 1)[0].strip()

    if not line:
        return None

    # Hosts-Zeilen wie "0.0.0.0 domain.tld" oder "127.0.0.1 domain.tld"
    parts = line.split()
    if len(parts) >= 2 and parts[0] in ("0.0.0.0", "127.0.0.1", "::1"):
        line = parts[1]
    elif len(parts) > 1:
        return None

    # Protokoll, Pfad, Query, Port und saemtliche Adblock-Modifier ($all, $important, $doc...) entfernen
    if "://" in line:
        line = line.split("://", 1)[1]
    line = line.split("/", 1)[0].split("?", 1)[0].split(":", 1)[0]
    if "$" in line:
        line = line.split("$", 1)[0]

    line = line.replace("||", "").replace("^", "")
    line = line.removeprefix("*.")
    if allow_tld and line.startswith("*."):
        line = line[2:]
    line = line.replace("*", "")

    # Mehrfaches "www." am Anfang bereinigen (z. B. "www2." oder "www.www.")
    while line.startswith(("www.", "www2.", "www3.")):
        if line.startswith("www."):
            line = line[4:]
        elif line.startswith(("www2.", "www3.")):
            line = line[5:]

    line = line.strip(".")
    if not line or len(line) > MAX_DOMAIN_LEN:
        return None

    # Doppelte Punkte oder Bindestrich direkt am Label-Rand verwerfen
    if ".." in line or ".-" in line or "-." in line:
        return None

    # Umlaute / Unicode-Domains in Punycode (IDNA) wandeln, falls moeglich
    if not line.isascii():
        try:
            line = line.encode("idna").decode("ascii").lower()
        except Exception:
            return None

    # Spezialfall: Reine TLDs (z. B. fuer spam_tlds)
    if "." not in line:
        if allow_tld and TLD_ONLY_RE.match(line) and line not in BLOCKED_TLDS:
            return line
        return None

    if not DOMAIN_RE.match(line):
        return None

    tld = line.rsplit(".", 1)[-1]
    if tld in BLOCKED_TLDS:
        return None
    if not allow_tld and tld in TYPO_TLDS:
        return None

    return line


def clean_ip_or_cidr(line: str) -> str | None:
    """Validiert globale IPv4-/IPv6-Adressen und CIDR-Blöcke."""
    line = line.strip()
    if not line or line.startswith(("#", "!", "[")):
        return None

    for sep in ("#", "!", ";"):
        if sep in line:
            line = line.split(sep, 1)[0].strip()

    if not line:
        return None

    token = line.split()[0]
    try:
        net = ipaddress.ip_network(token, strict=False)
        if not net.is_global:
            return None
        # Einzel-IPs ohne /32 bzw. /128 ausgeben, Subnetze mit CIDR behalten
        if (net.version == 4 and net.prefixlen == 32) or (net.version == 6 and net.prefixlen == 128):
            return str(net.network_address)
        return str(net)
    except ValueError:
        return None


def read_source_urls(path: str) -> tuple[list[str], str | None]:
    """Liest gueltige Quell-URLs aus einer .raw-Datei ein."""
    if not os.path.exists(path):
        return [], "Quelle fehlt"
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            urls = [
                line.strip()
                for line in f
                if line.strip() and not line.strip().startswith("#")
            ]
        return urls, None
    except Exception as e:
        print(f"❌ Fehler beim Lesen von {path}: {e}")
        return [], "Lesefehler"


def fetch_remote_whitelist(
    session: requests.Session,
    url: str,
    failed_sources: list[tuple[str, str, str]],
) -> set[str]:
    """Laedt eine externe Whitelist und extrahiert bereinigte Domains."""
    found: set[str] = set()
    fetch_url = normalize_url(url)
    try:
        with session.get(fetch_url, timeout=REQUEST_TIMEOUT, stream=True) as r:
            r.raise_for_status()
            for raw_line in r.iter_lines(decode_unicode=True):
                if raw_line is None:
                    continue
                domain = clean_domain(raw_line, allow_tld=False)
                if domain:
                    found.add(domain)
    except Exception as e:
        failed_sources.append(("whitelist", fetch_url, str(e)))
        print(f"❌ Fehler bei Remote-Whitelist {fetch_url}: {e}")
    return found


def load_whitelist(
    path: str,
    session: requests.Session | None = None,
    remote_urls: list[str] | None = None,
    failed_sources: list[tuple[str, str, str]] | None = None,
) -> set[str]:
    """Kombiniert lokale und entfernte Whitelist-Eintraege zu einem deduplizierten Set."""
    wl: set[str] = set()
    errors = failed_sources if failed_sources is not None else []
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                for line in f:
                    d = clean_domain(line, allow_tld=False)
                    if d:
                        wl.add(d)
        except Exception as e:
            print(f"⚠️ Fehler beim Laden der Whitelist ({path}): {e}")

    if session and remote_urls:
        for url in remote_urls:
            wl.update(fetch_remote_whitelist(session, url, errors))

    return wl


def fetch_source(
    session: requests.Session,
    url: str,
    whitelist: set[str],
    limit: int,
    category: str,
    failed_sources: list[tuple[str, str, str]],
    allow_tld: bool = False,
) -> set[str]:
    """Laedt eine Domain-/Adblock-Quelle im Streaming-Modus und filtert Whitelist-Eintraege heraus."""
    found: set[str] = set()
    fetch_url = normalize_url(url)
    try:
        with session.get(fetch_url, timeout=REQUEST_TIMEOUT, stream=True) as r:
            r.raise_for_status()
            for raw_line in r.iter_lines(decode_unicode=True):
                if raw_line is None:
                    continue
                domain = clean_domain(raw_line, allow_tld=allow_tld)
                if domain and domain not in whitelist:
                    found.add(domain)
                    if len(found) >= limit:
                        break
    except Exception as e:
        failed_sources.append((category, fetch_url, str(e)))
        print(f"❌ Fehler bei URL {fetch_url}: {e}")
    return found


def fetch_ip_source(
    session: requests.Session,
    url: str,
    limit: int,
    category: str,
    failed_sources: list[tuple[str, str, str]],
) -> set[str]:
    """Laedt eine IP-/CIDR-Quelle im Streaming-Modus und validiert Adressbereiche."""
    found: set[str] = set()
    fetch_url = normalize_url(url)
    try:
        with session.get(fetch_url, timeout=REQUEST_TIMEOUT, stream=True) as r:
            r.raise_for_status()
            for raw_line in r.iter_lines(decode_unicode=True):
                if raw_line is None:
                    continue
                entry = clean_ip_or_cidr(raw_line)
                if entry:
                    found.add(entry)
                    if len(found) >= limit:
                        break
    except Exception as e:
        failed_sources.append((category, fetch_url, str(e)))
        print(f"❌ Fehler bei IP-URL {fetch_url}: {e}")
    return found


def existing_domains_match(output_path: str, sorted_domains: list[str]) -> bool:
    """Prueft, ob die vorhandene Zieldatei bereits exakt dieselben Adblock-Eintraege enthaelt."""
    if not os.path.exists(output_path):
        return False

    try:
        current_domains: list[str] = []
        with open(output_path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                s = line.strip()
                if s.startswith("||") and s.endswith("^"):
                    domain = s[2:-1].strip()
                    if domain:
                        current_domains.append(domain)
        return current_domains == sorted_domains
    except Exception:
        return False


def existing_lines_match(output_path: str, sorted_entries: list[str]) -> bool:
    """Prueft, ob eine vorhandene IP-/Zeilenliste bereits identisch sortiert vorliegt."""
    if not os.path.exists(output_path):
        return False

    try:
        current: list[str] = []
        with open(output_path, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                s = line.strip()
                if s and not s.startswith(("!", "#")):
                    current.append(s)
        return current == sorted_entries
    except Exception:
        return False


def write_whitelist_file(whitelist: set[str], timestamp: str) -> None:
    """Schreibt die bereinigte Whitelist im Adblock-Format, falls Eintraege vorhanden sind."""
    if not whitelist:
        return

    sorted_wl = sorted(whitelist)
    if existing_domains_match(WHITELIST_OUTPUT_FILE, sorted_wl):
        print(f"⏭️ Whitelist: Keine Aenderungen ({len(sorted_wl)} Domains).")
        return

    try:
        with open(WHITELIST_OUTPUT_FILE, "w", encoding="utf-8") as f:
            f.write("! TechRZN - WHITELIST\n")
            f.write(f"! Stand: {timestamp}\n")
            f.write(f"! Eintraege: {len(sorted_wl)}\n\n")
            for d in sorted_wl:
                f.write(f"||{d}^\n")
        print(f"✅ Whitelist: {len(sorted_wl)} Domains -> {WHITELIST_OUTPUT_FILE}")
    except Exception as e:
        print(f"❌ Fehler beim Schreiben der Whitelist ({WHITELIST_OUTPUT_FILE}): {e}")


def print_summary(stats: list[tuple[str, int, str]]) -> None:
    """Gibt eine tabellarische Zusammenfassung aller verarbeiteten Kategorien aus."""
    if not stats:
        return
    print("\n📊 Kategorie-Zusammenfassung:")
    print(f"{'Kategorie':<18} {'Eintraege':>10}  {'Status'}")
    print("-" * 48)
    for cat_name, count, status in stats:
        print(f"{cat_name:<18} {count:>10}  {status}")
    print("-" * 48)


def print_failed_sources(failed_sources: list[tuple[str, str, str]]) -> None:
    """Listet alle Quellen-URLs auf, bei denen beim Abruf ein Fehler auftrat."""
    if not failed_sources:
        print("\n✅ Keine fehlgeschlagenen Quellen-URLs.")
        return

    print("\n⚠️ Fehlgeschlagene Quellen-URLs:")
    for scope, url, reason in failed_sources:
        print(f"  - [{scope}] {url} -> {reason}")


def main() -> None:
    """Hauptablauf: Laedt Whitelist, verarbeitet Domain- und IP-Kategorien und schreibt Zieldateien."""
    started_at = time.monotonic()
    timestamp = datetime.now(timezone.utc).strftime("%d.%m.%Y %H:%M UTC")
    print(f"🚀 TechRZN Update gestartet: {timestamp}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(IP_OUTPUT_DIR, exist_ok=True)
    os.makedirs(WL_DIR, exist_ok=True)

    failed_sources: list[tuple[str, str, str]] = []
    session = create_session()
    whitelist = load_whitelist(
        LOCAL_WHITELIST,
        session=session,
        remote_urls=REMOTE_WHITELIST_URLS,
        failed_sources=failed_sources,
    )
    print(f"🛡️ Whitelist geladen: {len(whitelist)} Domains")
    write_whitelist_file(whitelist, timestamp)

    seen_domains: set[str] = set()
    cross_category_duplicates = 0
    summary_stats: list[tuple[str, int, str]] = []

    try:
        # 1. Domain-Blocklisten
        for cat_name, src_paths in CATEGORIES.items():
            paths = [src_paths] if isinstance(src_paths, str) else src_paths
            urls: list[str] = []
            read_err: str | None = None

            for sp in paths:
                part_urls, err = read_source_urls(sp)
                if err == "Quelle fehlt":
                    print(f"⚠️ Quelle nicht gefunden: {sp}")
                elif err:
                    read_err = err
                urls.extend(part_urls)

            if not urls:
                status = read_err or "Keine URLs"
                print(f"⚠️ Überspringe {cat_name} ({status.lower()} in {paths})")
                summary_stats.append((cat_name, 0, status))
                continue

            print(f"📦 Verarbeite Kategorie: {cat_name} ({len(urls)} Quellen)")
            category_domains: set[str] = set()
            allow_tld = cat_name == "spam_tlds"

            for url in urls:
                remaining = MAX_ENTRIES_PER_LIST - len(category_domains)
                if remaining <= 0:
                    break
                domains = fetch_source(
                    session,
                    url,
                    whitelist,
                    remaining,
                    cat_name,
                    failed_sources,
                    allow_tld=allow_tld,
                )
                if domains:
                    category_domains.update(domains)

            if category_domains:
                cat_dups = len(category_domains & seen_domains)
                if cat_dups > 0:
                    cross_category_duplicates += cat_dups
                    print(f"🔁 {cat_name}: {cat_dups} Domain(s) bereits in anderen Kategorien vorhanden.")

                if DEDUPLICATE_ACROSS_CATEGORIES:
                    category_domains -= seen_domains

                seen_domains.update(category_domains)

                if not category_domains:
                    print(f"⚠️ {cat_name}: Nach Deduplizierung keine Domains mehr uebrig.")
                    summary_stats.append((cat_name, 0, "Leer nach Deduplizierung"))
                    continue

                output_path = os.path.join(OUTPUT_DIR, f"techrzn_{cat_name}.txt")
                sorted_domains = sorted(category_domains)

                if existing_domains_match(output_path, sorted_domains):
                    print(f"⏭️ {cat_name}: Keine Aenderungen ({len(sorted_domains)} Domains).")
                    summary_stats.append((cat_name, len(sorted_domains), "Unveraendert"))
                    continue

                try:
                    with open(output_path, "w", encoding="utf-8") as f:
                        f.write(f"! TechRZN - {cat_name.upper()}\n")
                        f.write(f"! Stand: {timestamp}\n")
                        f.write(f"! Eintraege: {len(sorted_domains)}\n\n")
                        for d in sorted_domains:
                            f.write(f"||{d}^\n")
                    print(f"✅ {cat_name}: {len(sorted_domains)} Domains -> {output_path}")
                    summary_stats.append((cat_name, len(sorted_domains), "Geschrieben"))
                except Exception as e:
                    print(f"❌ Fehler beim Schreiben von {output_path}: {e}")
                    summary_stats.append((cat_name, len(sorted_domains), "Schreibfehler"))
            else:
                summary_stats.append((cat_name, 0, "Keine Domains"))

        # 2. IP-Firewall-Listen (blocklists/techrzn_ips.txt & blocklists/techrzn_doh_ips.txt)
        for ip_cat, src_path in IP_CATEGORIES.items():
            urls, read_err = read_source_urls(src_path)
            if read_err == "Quelle fehlt":
                print(f"⚠️ Überspringe IP-Liste {ip_cat} ({src_path} fehlt)")
                summary_stats.append((ip_cat, 0, "Quelle fehlt"))
                continue
            if read_err:
                summary_stats.append((ip_cat, 0, read_err))
                continue
            if not urls:
                summary_stats.append((ip_cat, 0, "Keine URLs"))
                continue

            print(f"🧱 Verarbeite IP-Liste: {ip_cat} ({len(urls)} Quellen)")
            ip_entries: set[str] = set()

            for url in urls:
                remaining = MAX_ENTRIES_PER_LIST - len(ip_entries)
                if remaining <= 0:
                    break
                entries = fetch_ip_source(
                    session,
                    url,
                    remaining,
                    ip_cat,
                    failed_sources,
                )
                if entries:
                    ip_entries.update(entries)

            if ip_entries:
                output_path = os.path.join(IP_OUTPUT_DIR, f"techrzn_{ip_cat}.txt")
                sorted_ips = sorted(ip_entries)
                if existing_lines_match(output_path, sorted_ips):
                    print(f"⏭️ {ip_cat}: Keine Aenderungen ({len(sorted_ips)} IPs).")
                    summary_stats.append((ip_cat, len(sorted_ips), "Unveraendert"))
                    continue

                try:
                    with open(output_path, "w", encoding="utf-8") as f:
                        f.write(f"# TechRZN - {ip_cat.upper()}\n")
                        f.write(f"# Stand: {timestamp}\n")
                        f.write(f"# Eintraege: {len(sorted_ips)}\n\n")
                        for ip in sorted_ips:
                            f.write(f"{ip}\n")
                    print(f"✅ {ip_cat}: {len(sorted_ips)} IPs -> {output_path}")
                    summary_stats.append((ip_cat, len(sorted_ips), "Geschrieben"))
                except Exception as e:
                    print(f"❌ Fehler beim Schreiben von {output_path}: {e}")
                    summary_stats.append((ip_cat, len(sorted_ips), "Schreibfehler"))
            else:
                summary_stats.append((ip_cat, 0, "Keine IPs"))
    finally:
        session.close()

    print_summary(summary_stats)
    print_failed_sources(failed_sources)
    elapsed = time.monotonic() - started_at
    print(
        f"🏁 Fertig in {elapsed:.1f}s | "
        f"Einzigartige Domains gesamt: {len(seen_domains)} | "
        f"Kategorie-Ueberschneidungen: {cross_category_duplicates}"
    )


if __name__ == "__main__":
    main()
