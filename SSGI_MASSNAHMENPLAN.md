# Massnahmenplan: SSGI KI-Plattform Ausschreibung

## Zusammenfassung

Dieses Dokument beschreibt die notwendigen Massnahmen, um das bestehende "Claude Verwaltungsassistent"-Projekt für die SSGI KI-Plattform Ausschreibung zu qualifizieren.

**Ausschreibungsfrist:** 3. Dezember 2025, 15:00 Uhr
**Fragefrist:** 10. Oktober 2025, 17:00 Uhr (bereits verstrichen)
**Angebotsgültigkeit:** Bis mindestens 3. Juni 2026

---

## Teil 1: Kritische Lücken (Must-Have)

### 1.1 Private LLM Infrastruktur (Lieferobjekte A, B, C)

**Status:** Nicht vorhanden - KRITISCH
**Aufwand:** Hoch
**Priorität:** 🔴 HÖCHSTE

#### Was benötigt wird:

```
┌─────────────────────────────────────────────────────────────┐
│                    PRIVATE LLM ARCHITEKTUR                  │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐   │
│  │   Schweizer │     │    LLM      │     │   Vector    │   │
│  │ Rechenzentrum│────▶│   Server    │────▶│    Store    │   │
│  │  (On-Prem)  │     │  (GPU-Node) │     │   (FAISS)   │   │
│  └─────────────┘     └─────────────┘     └─────────────┘   │
│         │                   │                   │          │
│         ▼                   ▼                   ▼          │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              API Gateway / Load Balancer            │   │
│  └─────────────────────────────────────────────────────┘   │
│                            │                               │
│         ┌──────────────────┼──────────────────┐           │
│         ▼                  ▼                  ▼           │
│  ┌───────────┐      ┌───────────┐      ┌───────────┐     │
│  │  Kanton   │      │  Kanton   │      │  Kanton   │     │
│  │    AR     │      │   OW/NW   │      │    SH     │     │
│  └───────────┘      └───────────┘      └───────────┘     │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### Empfohlene LLM-Modelle:

| Modell | Grösse | VRAM | Stärken | Empfehlung |
|--------|--------|------|---------|------------|
| **Llama 3.1 70B** | 70B | 140GB | Beste Qualität, mehrsprachig | ⭐ Hauptmodell |
| **Mistral Large 2** | 123B | 256GB | Exzellent für Deutsch | Alternative |
| **Qwen2.5 72B** | 72B | 144GB | Stark bei RAG | Alternative |
| **Llama 3.1 8B** | 8B | 16GB | Schnell, günstig | Für einfache Tasks |

#### Hardware-Anforderungen:

```yaml
Minimalkonfiguration (Proof of Concept):
  GPU: 2x NVIDIA A100 80GB
  RAM: 256GB
  Storage: 2TB NVMe SSD
  Netzwerk: 10 Gbit/s

Produktionskonfiguration:
  GPU: 4x NVIDIA H100 80GB
  RAM: 512GB
  Storage: 8TB NVMe SSD (RAID)
  Netzwerk: 25 Gbit/s
  Redundanz: 2 Nodes (Active-Passive)
```

#### Schweizer Hosting-Partner:

| Anbieter | Standort | GPU-Optionen | Zertifizierungen |
|----------|----------|--------------|------------------|
| **Infomaniak** | Genf | NVIDIA A100 | ISO 27001, FINMA |
| **Green.ch** | Lupfig AG | Custom | ISO 27001 |
| **Swisscom** | Diverse | Azure Stack | ISO 27001, FINMA |
| **SWITCH** | Zürich | HPC Cluster | Akademisch |

#### Implementierungsschritte:

1. **Woche 1-2: Partnerauswahl**
   - [ ] RFQ an Schweizer Hosting-Partner senden
   - [ ] GPU-Verfügbarkeit klären
   - [ ] SLA und Compliance-Dokumente anfordern

2. **Woche 3-4: Infrastruktur-Setup**
   - [ ] Server bestellen/provisionieren
   - [ ] Netzwerk-Anbindung einrichten
   - [ ] Basis-OS und CUDA installieren

3. **Woche 5-6: LLM-Deployment**
   - [ ] vLLM oder TGI (Text Generation Inference) installieren
   - [ ] Llama 3.1 70B deployen
   - [ ] API-Gateway konfigurieren
   - [ ] Load Balancing einrichten

4. **Woche 7-8: Integration**
   - [ ] Bestehende Claude-API durch Private LLM ersetzen
   - [ ] Fallback-Mechanismen implementieren
   - [ ] Performance-Tests durchführen

#### Code-Änderungen erforderlich:

```javascript
// Neue Datei: src/services/privateLlmService.js

const axios = require('axios');

class PrivateLlmService {
  constructor() {
    this.baseUrl = process.env.PRIVATE_LLM_URL || 'https://llm.kunde.ch';
    this.apiKey = process.env.PRIVATE_LLM_API_KEY;
  }

  async generateCompletion(prompt, options = {}) {
    const response = await axios.post(`${this.baseUrl}/v1/completions`, {
      model: options.model || 'llama-3.1-70b',
      prompt: prompt,
      max_tokens: options.maxTokens || 2048,
      temperature: options.temperature || 0.7,
      stream: options.stream || false
    }, {
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      }
    });
    return response.data;
  }

  async generateChat(messages, options = {}) {
    const response = await axios.post(`${this.baseUrl}/v1/chat/completions`, {
      model: options.model || 'llama-3.1-70b',
      messages: messages,
      max_tokens: options.maxTokens || 2048,
      temperature: options.temperature || 0.7
    }, {
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      }
    });
    return response.data;
  }

  async generateEmbeddings(texts) {
    const response = await axios.post(`${this.baseUrl}/v1/embeddings`, {
      model: 'bge-m3',  // Multilingual embedding model
      input: texts
    }, {
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      }
    });
    return response.data;
  }
}

module.exports = new PrivateLlmService();
```

---

### 1.2 Interaktive Webseiten-Suche (Lieferobjekt E)

**Status:** Nicht vorhanden
**Aufwand:** Mittel
**Priorität:** 🔴 HOCH

#### Architektur:

```
┌─────────────────────────────────────────────────────────────┐
│              INTERAKTIVE WEBSEITEN-SUCHE                    │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐   │
│  │   Web       │     │   Content   │     │   Vector    │   │
│  │  Crawler    │────▶│  Processor  │────▶│   Index     │   │
│  │ (Scrapy)    │     │  (Parsing)  │     │  (FAISS)    │   │
│  └─────────────┘     └─────────────┘     └─────────────┘   │
│         │                                       │          │
│         ▼                                       ▼          │
│  ┌─────────────┐                        ┌─────────────┐   │
│  │  Scheduler  │                        │   Search    │   │
│  │  (Celery)   │                        │    API      │   │
│  └─────────────┘                        └─────────────┘   │
│                                                │          │
│                                                ▼          │
│                                         ┌─────────────┐   │
│                                         │  Chat UI    │   │
│                                         │  (RAG)      │   │
│                                         └─────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### Ziel-Webseiten der Kantone:

| Kanton | Webseite | Priorität |
|--------|----------|-----------|
| AR | www.ar.ch | Hoch |
| OW | www.ow.ch | Hoch |
| NW | www.nw.ch | Hoch |
| SH | www.sh.ch | Hoch |
| SZ | www.sz.ch | Mittel |
| ZG | www.zg.ch | Mittel |

#### Implementierung:

```python
# Neue Datei: src/crawler/website_crawler.py

import scrapy
from scrapy.crawler import CrawlerProcess
from bs4 import BeautifulSoup
import hashlib
from datetime import datetime

class KantonWebsiteCrawler(scrapy.Spider):
    name = 'kanton_crawler'

    # Konfigurierbare Startseiten
    start_urls = [
        'https://www.ar.ch',
        'https://www.ow.ch',
        'https://www.nw.ch',
        'https://www.sh.ch',
    ]

    # Erlaubte Domains
    allowed_domains = ['ar.ch', 'ow.ch', 'nw.ch', 'sh.ch']

    custom_settings = {
        'ROBOTSTXT_OBEY': True,
        'CONCURRENT_REQUESTS': 4,
        'DOWNLOAD_DELAY': 1,  # Respektvoller Crawl
        'DEPTH_LIMIT': 5,
    }

    def parse(self, response):
        # Nur HTML-Seiten verarbeiten
        if 'text/html' not in response.headers.get('Content-Type', b'').decode():
            return

        # Inhalt extrahieren
        soup = BeautifulSoup(response.text, 'html.parser')

        # Entferne Navigation, Footer, etc.
        for element in soup.find_all(['nav', 'footer', 'header', 'script', 'style']):
            element.decompose()

        # Hauptinhalt extrahieren
        main_content = soup.find('main') or soup.find('article') or soup.find('body')
        text_content = main_content.get_text(separator=' ', strip=True) if main_content else ''

        # Metadaten
        title = soup.find('title')
        title_text = title.get_text(strip=True) if title else ''

        meta_description = soup.find('meta', {'name': 'description'})
        description = meta_description.get('content', '') if meta_description else ''

        # Dokument-Hash für Deduplizierung
        content_hash = hashlib.md5(text_content.encode()).hexdigest()

        yield {
            'url': response.url,
            'title': title_text,
            'description': description,
            'content': text_content,
            'content_hash': content_hash,
            'crawled_at': datetime.utcnow().isoformat(),
            'kanton': self._extract_kanton(response.url),
            'category': self._categorize_page(response.url, text_content),
        }

        # Links folgen
        for link in response.css('a::attr(href)').getall():
            if link and not link.startswith(('#', 'mailto:', 'tel:', 'javascript:')):
                yield response.follow(link, self.parse)

    def _extract_kanton(self, url):
        for domain in self.allowed_domains:
            if domain in url:
                return domain.split('.')[0].upper()
        return 'UNKNOWN'

    def _categorize_page(self, url, content):
        """Kategorisiert Seiten nach Themengebiet"""
        categories = {
            'baurecht': ['bauen', 'baugesuch', 'baubewilligung', 'bauordnung', 'zonenplan'],
            'steuern': ['steuer', 'steuererklärung', 'veranlagung'],
            'einwohner': ['einwohner', 'anmeldung', 'wegzug', 'zuzug'],
            'verkehr': ['verkehr', 'parkieren', 'öv', 'strasse'],
            'bildung': ['schule', 'bildung', 'ausbildung', 'kindergarten'],
            'gesundheit': ['gesundheit', 'spital', 'arzt', 'pflege'],
            'umwelt': ['umwelt', 'entsorgung', 'recycling', 'natur'],
        }

        url_lower = url.lower()
        content_lower = content.lower()[:5000]  # Erste 5000 Zeichen

        for category, keywords in categories.items():
            for keyword in keywords:
                if keyword in url_lower or keyword in content_lower:
                    return category

        return 'allgemein'
```

```python
# Neue Datei: src/search/website_search_service.py

import faiss
import numpy as np
from typing import List, Dict
import json

class WebsiteSearchService:
    def __init__(self, private_llm_service, vector_store_path='./data/website_vectors'):
        self.llm = private_llm_service
        self.vector_store_path = vector_store_path
        self.index = None
        self.documents = []
        self._load_index()

    def _load_index(self):
        """Lädt den FAISS-Index"""
        try:
            self.index = faiss.read_index(f'{self.vector_store_path}/index.faiss')
            with open(f'{self.vector_store_path}/documents.json', 'r') as f:
                self.documents = json.load(f)
        except FileNotFoundError:
            # Neuer Index
            self.index = faiss.IndexFlatIP(1024)  # BGE-M3 Dimension
            self.documents = []

    def add_document(self, doc: Dict):
        """Fügt ein Dokument zum Index hinzu"""
        # Embedding generieren
        embedding = self.llm.generate_embeddings([doc['content']])[0]
        embedding = np.array([embedding]).astype('float32')

        # Normalisieren für Cosine Similarity
        faiss.normalize_L2(embedding)

        # Zum Index hinzufügen
        self.index.add(embedding)
        self.documents.append(doc)

        # Speichern
        self._save_index()

    def search(self, query: str, kanton: str = None, category: str = None, top_k: int = 10) -> List[Dict]:
        """Sucht nach relevanten Webseiten"""
        # Query-Embedding
        query_embedding = self.llm.generate_embeddings([query])[0]
        query_embedding = np.array([query_embedding]).astype('float32')
        faiss.normalize_L2(query_embedding)

        # Suche
        scores, indices = self.index.search(query_embedding, top_k * 3)  # Mehr holen für Filterung

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:
                continue

            doc = self.documents[idx]

            # Filter anwenden
            if kanton and doc.get('kanton') != kanton:
                continue
            if category and doc.get('category') != category:
                continue

            results.append({
                **doc,
                'relevance_score': float(score),
            })

            if len(results) >= top_k:
                break

        return results

    def search_with_answer(self, query: str, **kwargs) -> Dict:
        """Sucht und generiert eine Antwort basierend auf den Ergebnissen"""
        # Relevante Dokumente finden
        docs = self.search(query, **kwargs)

        if not docs:
            return {
                'answer': 'Leider konnte ich keine relevanten Informationen finden.',
                'sources': [],
            }

        # Kontext für LLM aufbauen
        context = "\n\n".join([
            f"Quelle: {doc['title']} ({doc['url']})\n{doc['content'][:2000]}"
            for doc in docs[:5]
        ])

        # Antwort generieren
        prompt = f"""Basierend auf den folgenden Informationen von offiziellen Kantonswebseiten,
beantworte die Frage des Benutzers. Zitiere die Quellen.

KONTEXT:
{context}

FRAGE: {query}

ANTWORT:"""

        response = self.llm.generate_completion(prompt)

        return {
            'answer': response['choices'][0]['text'],
            'sources': [{'title': d['title'], 'url': d['url'], 'score': d['relevance_score']} for d in docs[:5]],
        }

    def _save_index(self):
        """Speichert den Index"""
        import os
        os.makedirs(self.vector_store_path, exist_ok=True)
        faiss.write_index(self.index, f'{self.vector_store_path}/index.faiss')
        with open(f'{self.vector_store_path}/documents.json', 'w') as f:
            json.dump(self.documents, f)
```

---

### 1.3 KI-unterstützte baurechtliche Beratung (Lieferobjekt F)

**Status:** Nicht vorhanden
**Aufwand:** Hoch
**Priorität:** 🔴 HOCH

#### Architektur:

```
┌─────────────────────────────────────────────────────────────┐
│           BAURECHTLICHE BERATUNG - RAG SYSTEM               │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │                 WISSENSQUELLEN                       │   │
│  ├─────────────────────────────────────────────────────┤   │
│  │  • Kantonale Baugesetze (PBG)                       │   │
│  │  • Bauverordnungen (BauV)                           │   │
│  │  • Zonenpläne & Baureglement                        │   │
│  │  • Bundesgesetze (RPG, USG, NHG)                    │   │
│  │  • Gerichtsentscheide (BGE, VGE)                    │   │
│  │  • Merkblätter & Wegleitungen                       │   │
│  └─────────────────────────────────────────────────────┘   │
│                            │                               │
│                            ▼                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              DOKUMENTEN-PIPELINE                     │   │
│  ├─────────────────────────────────────────────────────┤   │
│  │  1. PDF-Extraktion (PyMuPDF)                        │   │
│  │  2. Strukturerkennung (Artikel, Absätze)            │   │
│  │  3. Chunking (semantisch)                           │   │
│  │  4. Embedding (BGE-M3)                              │   │
│  │  5. Graph-Erstellung (TypeDB)                       │   │
│  └─────────────────────────────────────────────────────┘   │
│                            │                               │
│                            ▼                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │                  RAG ENGINE                          │   │
│  ├─────────────────────────────────────────────────────┤   │
│  │  • Hybrid Search (Vektor + Keyword)                 │   │
│  │  • Graph Traversal (Verweise zwischen Gesetzen)     │   │
│  │  • Re-Ranking (Cross-Encoder)                       │   │
│  │  • Citation Tracking                                │   │
│  └─────────────────────────────────────────────────────┘   │
│                            │                               │
│                            ▼                               │
│  ┌─────────────────────────────────────────────────────┐   │
│  │               ANTWORT-GENERIERUNG                   │   │
│  ├─────────────────────────────────────────────────────┤   │
│  │  • Strukturierte Antwort mit Rechtsgrundlagen       │   │
│  │  • Disclaimer (keine Rechtsberatung)                │   │
│  │  • Verweise auf Originalquellen                     │   │
│  │  • Kantonsspezifische Hinweise                      │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

#### Rechtliche Quellen pro Kanton:

| Kanton | Baugesetz | Bauverordnung | Zonenplan |
|--------|-----------|---------------|-----------|
| AR | PBG AR | BauV AR | Gemeindespezifisch |
| OW | BauG OW | BauV OW | Gemeindespezifisch |
| NW | PBG NW | BauV NW | Gemeindespezifisch |
| SH | BauG SH | BauV SH | Gemeindespezifisch |
| ZG | PBG ZG | V zum PBG | Gemeindespezifisch |

#### TypeDB Schema für Baurecht:

```typeql
# Neue Datei: schema/baurecht_schema.tql

define

# Entitäten
gesetz sub entity,
    owns gesetz_id,
    owns titel,
    owns kanton,
    owns gueltig_ab,
    owns gueltig_bis,
    plays enthaelt:container,
    plays verweist_auf:quelle;

artikel sub entity,
    owns artikel_id,
    owns nummer,
    owns titel,
    owns text,
    owns embedding,
    plays enthaelt:inhalt,
    plays verweist_auf:quelle,
    plays verweist_auf:ziel;

absatz sub entity,
    owns absatz_id,
    owns nummer,
    owns text,
    owns embedding,
    plays gehoert_zu:teil,
    plays gehoert_zu:ganzes;

# Beziehungen
enthaelt sub relation,
    relates container,
    relates inhalt;

verweist_auf sub relation,
    relates quelle,
    relates ziel;

gehoert_zu sub relation,
    relates teil,
    relates ganzes;

# Attribute
gesetz_id sub attribute, value string;
artikel_id sub attribute, value string;
absatz_id sub attribute, value string;
titel sub attribute, value string;
nummer sub attribute, value string;
text sub attribute, value string;
kanton sub attribute, value string;
gueltig_ab sub attribute, value datetime;
gueltig_bis sub attribute, value datetime;
embedding sub attribute, value string;  # JSON-encoded vector
```

#### Implementierung:

```python
# Neue Datei: src/services/baurecht_service.py

from typing import List, Dict, Optional
import re
from dataclasses import dataclass

@dataclass
class BaurechtAnfrage:
    frage: str
    kanton: str
    gemeinde: Optional[str] = None
    bauvorhaben_typ: Optional[str] = None  # Neubau, Umbau, Anbau, etc.

@dataclass
class BaurechtAntwort:
    antwort: str
    rechtsgrundlagen: List[Dict]
    disclaimer: str
    weiterführende_infos: List[str]

class BaurechtService:
    DISCLAIMER = """
    ⚠️ WICHTIGER HINWEIS: Diese Auskunft stellt keine Rechtsberatung dar und ersetzt
    nicht die Konsultation der zuständigen Baubehörde. Die Angaben erfolgen ohne Gewähr.
    Für verbindliche Auskünfte wenden Sie sich bitte an das Bauamt Ihrer Gemeinde.
    """

    def __init__(self, private_llm, typedb_client, vector_store):
        self.llm = private_llm
        self.db = typedb_client
        self.vectors = vector_store

    async def beantworte_anfrage(self, anfrage: BaurechtAnfrage) -> BaurechtAntwort:
        """Beantwortet eine baurechtliche Anfrage"""

        # 1. Relevante Rechtsgrundlagen finden
        rechtsgrundlagen = await self._finde_rechtsgrundlagen(anfrage)

        # 2. Kontext aufbauen
        kontext = self._baue_kontext(rechtsgrundlagen)

        # 3. Antwort generieren
        antwort = await self._generiere_antwort(anfrage, kontext, rechtsgrundlagen)

        # 4. Weiterführende Infos
        weiter = self._finde_weiterfuehrende_infos(anfrage.kanton, rechtsgrundlagen)

        return BaurechtAntwort(
            antwort=antwort,
            rechtsgrundlagen=rechtsgrundlagen,
            disclaimer=self.DISCLAIMER,
            weiterführende_infos=weiter
        )

    async def _finde_rechtsgrundlagen(self, anfrage: BaurechtAnfrage) -> List[Dict]:
        """Findet relevante Rechtsgrundlagen mittels Hybrid Search"""

        # Vektor-Suche
        vektor_ergebnisse = await self.vectors.search(
            query=anfrage.frage,
            filter={'kanton': anfrage.kanton},
            top_k=20
        )

        # Graph-Suche (TypeDB) - findet verknüpfte Artikel
        graph_ergebnisse = await self._graph_suche(anfrage)

        # Kombinieren und Re-Ranken
        alle_ergebnisse = self._kombiniere_ergebnisse(vektor_ergebnisse, graph_ergebnisse)

        # Cross-Encoder Re-Ranking
        reranked = await self._rerank(anfrage.frage, alle_ergebnisse)

        return reranked[:10]

    async def _graph_suche(self, anfrage: BaurechtAnfrage) -> List[Dict]:
        """Sucht in TypeDB nach relevanten Artikeln und deren Verweisen"""

        query = f"""
        match
            $g isa gesetz, has kanton "{anfrage.kanton}";
            $a isa artikel;
            (container: $g, inhalt: $a);
            $a has text $text;
            $a has nummer $num;
            $a has titel $titel;
        get $a, $text, $num, $titel;
        """

        results = await self.db.query(query)
        return [self._parse_artikel(r) for r in results]

    async def _generiere_antwort(self, anfrage: BaurechtAnfrage, kontext: str,
                                  rechtsgrundlagen: List[Dict]) -> str:
        """Generiert eine strukturierte Antwort"""

        zitate = "\n".join([
            f"- {rg['gesetz']} {rg['artikel']}: {rg['text'][:200]}..."
            for rg in rechtsgrundlagen[:5]
        ])

        prompt = f"""Du bist ein Assistent für baurechtliche Auskünfte im Kanton {anfrage.kanton}.
Beantworte die folgende Frage basierend auf den gegebenen Rechtsgrundlagen.

WICHTIG:
- Zitiere immer die relevanten Gesetzesartikel
- Weise auf kantonale Besonderheiten hin
- Bei Unsicherheit: Empfehle Rücksprache mit dem Bauamt
- Antworte auf Deutsch, klar und verständlich

RECHTSGRUNDLAGEN:
{kontext}

FRAGE: {anfrage.frage}

{f"BAUVORHABEN-TYP: {anfrage.bauvorhaben_typ}" if anfrage.bauvorhaben_typ else ""}
{f"GEMEINDE: {anfrage.gemeinde}" if anfrage.gemeinde else ""}

Strukturiere deine Antwort wie folgt:
1. Kurze Zusammenfassung
2. Relevante Bestimmungen mit Zitaten
3. Praktische Hinweise
4. Empfohlene nächste Schritte

ANTWORT:"""

        response = await self.llm.generate_chat([
            {"role": "system", "content": "Du bist ein Experte für Schweizer Baurecht."},
            {"role": "user", "content": prompt}
        ])

        return response['choices'][0]['message']['content']

    def _finde_weiterfuehrende_infos(self, kanton: str, rechtsgrundlagen: List[Dict]) -> List[str]:
        """Findet Links zu weiterführenden Informationen"""

        kanton_links = {
            'AR': [
                'https://www.ar.ch/verwaltung/departement-bau-und-volkswirtschaft/amt-fuer-raum-und-wald/',
                'https://www.ar.ch/themen/bauen-und-planen/',
            ],
            'OW': [
                'https://www.ow.ch/de/verwaltung/staatskanzlei/rechtsdienst/',
            ],
            'NW': [
                'https://www.nw.ch/baubewilligungen',
            ],
            'SH': [
                'https://sh.ch/CMS/Webseite/Kanton-Schaffhausen/Beh-rde/Verwaltung/Baudepartement-3854-DE.html',
            ],
        }

        return kanton_links.get(kanton, [])
```

---

## Teil 2: Anpassungen bestehender Komponenten

### 2.1 Transkription erweitern (Lieferobjekt G)

**Status:** Vorhanden, aber Cloud-abhängig
**Ziel:** Lokale Whisper-Option hinzufügen

```python
# Erweiterte Datei: src/services/transcription_service.py

import whisper
import torch
from typing import Optional, Dict, List
from dataclasses import dataclass
from enum import Enum

class TranscriptionBackend(Enum):
    AZURE = "azure"
    WHISPER_LOCAL = "whisper_local"
    WHISPER_API = "whisper_api"

@dataclass
class TranscriptionConfig:
    backend: TranscriptionBackend = TranscriptionBackend.WHISPER_LOCAL
    model_size: str = "large-v3"  # tiny, base, small, medium, large, large-v3
    language: str = "de"
    enable_diarization: bool = True
    enable_timestamps: bool = True

class TranscriptionService:
    def __init__(self, config: TranscriptionConfig):
        self.config = config
        self._model = None

        if config.backend == TranscriptionBackend.WHISPER_LOCAL:
            self._load_whisper_model()

    def _load_whisper_model(self):
        """Lädt das Whisper-Modell lokal"""
        device = "cuda" if torch.cuda.is_available() else "cpu"
        self._model = whisper.load_model(self.config.model_size, device=device)
        print(f"Whisper {self.config.model_size} geladen auf {device}")

    async def transcribe(self, audio_path: str) -> Dict:
        """Transkribiert eine Audiodatei"""

        if self.config.backend == TranscriptionBackend.WHISPER_LOCAL:
            return await self._transcribe_whisper_local(audio_path)
        elif self.config.backend == TranscriptionBackend.AZURE:
            return await self._transcribe_azure(audio_path)
        else:
            raise ValueError(f"Unbekanntes Backend: {self.config.backend}")

    async def _transcribe_whisper_local(self, audio_path: str) -> Dict:
        """Lokale Whisper-Transkription"""

        result = self._model.transcribe(
            audio_path,
            language=self.config.language,
            task="transcribe",
            verbose=False,
            word_timestamps=self.config.enable_timestamps,
        )

        # Formatierung wie Azure-Output für Kompatibilität
        segments = []
        for seg in result['segments']:
            segments.append({
                'start': seg['start'],
                'end': seg['end'],
                'text': seg['text'].strip(),
                'confidence': seg.get('no_speech_prob', 0),
                'words': seg.get('words', [])
            })

        return {
            'fullText': result['text'],
            'segments': segments,
            'language': result['language'],
            'duration': segments[-1]['end'] if segments else 0,
        }

    async def _transcribe_azure(self, audio_path: str) -> Dict:
        """Azure Speech Services (bestehende Implementierung)"""
        # ... bestehender Code ...
        pass
```

---

### 2.2 Multi-Tenant Architektur

**Status:** Single-Tenant
**Ziel:** Multi-Tenant für mehrere Kantone

```javascript
// Neue Datei: src/middleware/tenantMiddleware.js

const tenantConfigs = {
  'ar': {
    name: 'Kanton Appenzell Ausserrhoden',
    typedb_database: 'kanton_ar',
    vector_index: 'ar_vectors',
    llm_config: { temperature: 0.7 },
  },
  'ow': {
    name: 'Kanton Obwalden',
    typedb_database: 'kanton_ow',
    vector_index: 'ow_vectors',
    llm_config: { temperature: 0.7 },
  },
  'nw': {
    name: 'Kanton Nidwalden',
    typedb_database: 'kanton_nw',
    vector_index: 'nw_vectors',
    llm_config: { temperature: 0.7 },
  },
  'sh': {
    name: 'Kanton Schaffhausen',
    typedb_database: 'kanton_sh',
    vector_index: 'sh_vectors',
    llm_config: { temperature: 0.7 },
  },
};

function tenantMiddleware(req, res, next) {
  // Tenant aus Header, Subdomain oder Query extrahieren
  const tenantId =
    req.headers['x-tenant-id'] ||
    req.query.tenant ||
    extractFromSubdomain(req.hostname);

  if (!tenantId || !tenantConfigs[tenantId]) {
    return res.status(400).json({ error: 'Ungültiger oder fehlender Tenant' });
  }

  // Tenant-Kontext an Request anhängen
  req.tenant = {
    id: tenantId,
    ...tenantConfigs[tenantId],
  };

  next();
}

function extractFromSubdomain(hostname) {
  // ar.ki-plattform.ch -> ar
  const parts = hostname.split('.');
  if (parts.length >= 3) {
    return parts[0];
  }
  return null;
}

module.exports = { tenantMiddleware, tenantConfigs };
```

---

## Teil 3: Dokumentation und Nachweise

### 3.1 Erforderliche Nachweise für Eignungskriterien

| Kriterium | Nachweis | Status | Aktion |
|-----------|----------|--------|--------|
| EK01: Wirtschaftliche Leistungsfähigkeit | Handelsregisterauszug, Jahresabschlüsse | ❌ | Beschaffen |
| EK02: Technische Leistungsfähigkeit | Zertifikate, Mitarbeiterprofile | ❌ | Erstellen |
| EK03: Referenzprojekte | Mind. 2 vergleichbare Projekte | ⚠️ | Sammeln |
| EK04: Projektorganisation | Organigramm, CVs Schlüsselpersonen | ❌ | Erstellen |
| EK05: Qualitätssicherung | QS-Konzept, Testpläne | ❌ | Erstellen |
| EK06: Datenschutz | DSGVO-Konzept, DSV | ⚠️ | Erweitern |
| EK07: Betriebssicherheit | SLA, Notfallkonzept | ❌ | Erstellen |
| EK08: Schweizer Hosting | Nachweis Rechenzentrum | ❌ | Partner finden |
| EK09: AGB akzeptieren | Unterschrift | ⏳ | Bei Einreichung |

### 3.2 Zeitplan

```
┌─────────────────────────────────────────────────────────────┐
│                    ZEITPLAN BIS DEADLINE                    │
│                  (3. Dezember 2025, 15:00)                  │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  HEUTE (2. Dez) ────────────────────────────────────────▶   │
│                                                             │
│  ⚠️ ACHTUNG: Nur noch ~1 Tag bis Deadline!                  │
│                                                             │
│  Realistische Optionen:                                     │
│                                                             │
│  Option A: Nicht einreichen (empfohlen)                    │
│  - Projekt ist nicht bereit                                │
│  - Risiko des Ausschlusses wegen fehlender Eignungskriterien│
│                                                             │
│  Option B: Teilnahme an zukünftiger Ausschreibung          │
│  - 3-6 Monate Entwicklungszeit einplanen                   │
│  - Private LLM-Partner finden                              │
│  - Referenzprojekte aufbauen                               │
│                                                             │
│  Option C: Partnerschaft suchen                            │
│  - Mit etabliertem Anbieter kooperieren                    │
│  - Ihr System als Komponente einbringen                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Teil 4: Kostenabschätzung

### 4.1 Entwicklungskosten

| Komponente | Aufwand (PT) | Kosten (CHF) |
|------------|--------------|--------------|
| Private LLM Setup | 30 | 45'000 |
| Webseiten-Crawler | 15 | 22'500 |
| Baurecht-RAG | 40 | 60'000 |
| Multi-Tenant | 20 | 30'000 |
| Integration & Test | 25 | 37'500 |
| Dokumentation | 10 | 15'000 |
| **TOTAL Entwicklung** | **140 PT** | **210'000** |

### 4.2 Infrastrukturkosten (monatlich)

| Komponente | Kosten/Monat (CHF) |
|------------|-------------------|
| GPU-Server (2x A100) | 8'000 - 12'000 |
| Hosting & Netzwerk | 1'000 - 2'000 |
| Lizenzen (TypeDB, etc.) | 500 - 1'500 |
| Monitoring & Support | 1'000 - 2'000 |
| **TOTAL Betrieb** | **10'500 - 17'500** |

### 4.3 Angebotspreis-Empfehlung

Basierend auf den Ausschreibungsunterlagen und Marktvergleich:

| Lieferobjekt | Empfohlener Preis (CHF) |
|--------------|------------------------|
| A: Aufbau Private LLM | 150'000 - 250'000 |
| B: Betrieb 1. Jahr | 120'000 - 180'000 |
| C: Verlängerung/Jahr | 100'000 - 150'000 |
| D: KI-Plattform | 80'000 - 120'000 |
| E: Webseiten-Suche | 60'000 - 90'000 |
| F: Baurecht-Beratung | 100'000 - 150'000 |
| G: Transkription | 40'000 - 60'000 |
| H: Ausbau | Nach Aufwand |

---

## Teil 5: Empfehlung

### Sofortige Entscheidung erforderlich

Angesichts der Deadline (3. Dezember 2025, 15:00 Uhr) und des aktuellen Projektstands empfehle ich:

### ❌ NICHT EINREICHEN

**Begründung:**
1. **Private LLM fehlt komplett** - K.O.-Kriterium
2. **Webseiten-Suche nicht implementiert** - Lieferobjekt E nicht erfüllbar
3. **Baurecht-Modul nicht vorhanden** - Lieferobjekt F nicht erfüllbar
4. **Keine Zeit mehr** für substantielle Entwicklung
5. **Risiko:** Ausschluss würde Reputation beschädigen

### ✅ ALTERNATIVE: Vorbereitung für nächste Ausschreibung

1. **Partnersuche** (sofort starten)
   - Schweizer GPU-Hosting-Partner
   - Evtl. Konsortium mit etabliertem Anbieter

2. **Entwicklung** (3-6 Monate)
   - Private LLM integrieren
   - Webseiten-Crawler bauen
   - Baurecht-RAG entwickeln

3. **Referenzen aufbauen**
   - Pilotprojekt mit einer Gemeinde
   - Transkriptions-Modul separat anbieten

4. **Nächste Ausschreibung**
   - SSGI wird vermutlich weitere Ausschreibungen machen
   - Andere Kantone haben ähnliche Bedürfnisse

---

## Anhang: Checkliste für zukünftige Bewerbung

### Eignungskriterien-Checkliste

- [ ] Handelsregisterauszug (aktuell)
- [ ] Jahresabschlüsse (letzte 2-3 Jahre)
- [ ] Betreibungsauszug
- [ ] Referenzprojekte (min. 2, öffentliche Verwaltung)
- [ ] CVs Schlüsselpersonen
- [ ] ISO 27001 Zertifikat (oder Äquivalent)
- [ ] Datenschutzkonzept (DSGVO/DSG)
- [ ] Nachweis Schweizer Hosting
- [ ] Unterschriebene AGB-Akzeptanz

### Technische Checkliste

- [ ] Private LLM lauffähig
- [ ] Webseiten-Crawler getestet
- [ ] Baurecht-RAG mit Testdaten
- [ ] Multi-Tenant funktional
- [ ] Transkription (lokal + Cloud)
- [ ] API-Dokumentation
- [ ] Sicherheitsaudit bestanden
- [ ] Performance-Tests dokumentiert

### Offerten-Dokumente

- [ ] Managementübersicht (max. 3 Seiten)
- [ ] Deklarationsblatt ausgefüllt
- [ ] Eignungskriterien beantwortet
- [ ] Zuschlagskriterien beantwortet
- [ ] Wirtschaftliche Kriterien (Preistabelle)
- [ ] Honorarsätze
- [ ] Risikobewertung
- [ ] Referenzliste
- [ ] Lösungskonzept
- [ ] Projektvertragsentwurf
- [ ] Qualifizierte digitale Signatur