# Autonomes Meeting & Protokoll System - Architektur

## Executive Summary

Ein selbstlernendes, autonomes System zur Verwaltung von Sitzungen (Gemeinderat/MA-Sitzungen) mit:
- Automatischer Intention-Erkennung aus Prompts
- Dynamischer Formular-Generierung
- OneDrive-Dokumenten-Integration
- Sprachaufzeichnung & Transkription
- Kundenspezifische Protokoll-Generierung
- TypeDB 3.x als Graph Knowledge Database
- LFM2_vl als flexibles Vision/Multimodal Model

---

## 1. System-Komponenten

### 1.1 Frontend: Claude-Webapp
**Pfad:** `c:/Users/kae/OneDrive - AALS Software AG/locara/source/repos/Claude-webapp`

**Bestehende Features:**
- ✅ Express.js Server mit Anthropic SDK
- ✅ Chat-Interface (index.html)
- ✅ User Authentication & JWT
- ✅ OneDrive Integration (Microsoft Graph)
- ✅ PDF-Generierung
- ✅ MCP Tool Integration

**Neue Features:**
- 🆕 Dynamisches Formular-System (UI + Backend)
- 🆕 Intent-Erkennung UI
- 🆕 Sprachaufzeichnung (WebRTC/MediaRecorder API)
- 🆕 Protokoll-Vorschau & -Generierung

### 1.2 Backend: Remote-MCP-Server
**Pfad:** `c:/Users/kae/OneDrive - AALS Software AG/locara/source/repos/remote-mcp-server`

**Bestehende Skills:**
- ✅ PowerPoint, Excel, Word, PDF Tools
- ✅ Database Tools (MSSQL, PostgreSQL, Oracle, **TypeDB**)
- ✅ Skill-Routing System

**Neue Skills:**
- 🆕 Meeting Management Skill
- 🆕 Document Retrieval Skill (OneDrive)
- 🆕 Protocol Generation Skill
- 🆕 Speech-to-Text Skill
- 🆕 Intent Recognition Skill

---

## 2. Inferenz-Regel-Engine

### 2.1 Intent-Erkennung Workflow

```
User Prompt
    ↓
Claude Meta-Analyse (mit speziellem System-Prompt)
    ↓
Intent Classification
    ↓
[meeting | document_request | protocol_generation | query | other]
    ↓
Entity Extraction (Datum, Namen, Themen, etc.)
    ↓
Action Decision
    ↓
[show_form | fetch_documents | generate_protocol | answer_question]
```

### 2.2 Implementierung

**File:** `remote-mcp-server/intent-engine.js`

```javascript
const Anthropic = require('@anthropic-ai/sdk');
const { TypeDB } = require('typedb-client');

class IntentEngine {
  constructor(anthropicKey, typedbHost) {
    this.claude = new Anthropic({ apiKey: anthropicKey });
    this.typedb = TypeDB.coreClient(typedbHost);
    this.database = 'meeting_knowledge';
  }

  /**
   * Analysiert User-Prompt und erkennt Intention
   */
  async analyzeIntent(userPrompt, conversationHistory = []) {
    const systemPrompt = `Du bist ein Intent-Classifier für ein Verwaltungssystem.

INTENTS:
- meeting_schedule: User möchte eine Sitzung organisieren
- meeting_query: User fragt nach bestehenden Sitzungen
- document_request: User braucht Dokumente zu einem Thema
- protocol_generate: User möchte Protokoll erstellen
- protocol_query: User fragt nach alten Protokollen
- general_question: Allgemeine Frage

ENTITIES zu extrahieren:
- date: Datum (ISO 8601)
- time: Uhrzeit
- participants: Liste von Namen
- location: Ort
- topics: Sitzungsthemen
- meeting_type: "gemeinderat" oder "ma_sitzung"
- document_topics: Themen für Dokumenten-Suche

OUTPUT Format (JSON):
{
  "intent": "meeting_schedule",
  "confidence": 0.95,
  "entities": {
    "date": "2025-11-15",
    "time": "14:00",
    "meeting_type": "gemeinderat",
    "topics": ["Haushalt 2026", "Bauvorhaben Schulhaus"]
  },
  "action": "show_meeting_form",
  "reasoning": "User möchte eine Gemeinderatssitzung organisieren"
}`;

    const response = await this.claude.messages.create({
      model: 'claude-sonnet-4-5-20250929',
      max_tokens: 2000,
      system: systemPrompt,
      messages: [
        ...conversationHistory,
        { role: 'user', content: userPrompt }
      ]
    });

    const analysisText = response.content[0].text;
    const jsonMatch = analysisText.match(/\{[\s\S]*\}/);

    if (!jsonMatch) {
      return {
        intent: 'general_question',
        confidence: 0.5,
        action: 'answer_directly'
      };
    }

    const analysis = JSON.parse(jsonMatch[0]);

    // Speichere Analyse in TypeDB für Lernen
    await this.storeIntentAnalysis(userPrompt, analysis);

    return analysis;
  }

  /**
   * Speichert Intent-Analyse in TypeDB für Self-Learning
   */
  async storeIntentAnalysis(prompt, analysis) {
    const session = await this.typedb.session(this.database, 'data');
    const transaction = await session.transaction('write');

    try {
      const query = `
        insert
        $analysis isa intent-analysis,
          has prompt "${prompt.replace(/"/g, '\\"')}",
          has detected-intent "${analysis.intent}",
          has confidence ${analysis.confidence},
          has timestamp ${Date.now()},
          has entities-json "${JSON.stringify(analysis.entities).replace(/"/g, '\\"')}";
      `;

      await transaction.query.insert(query);
      await transaction.commit();
    } finally {
      await transaction.close();
      await session.close();
    }
  }

  /**
   * Lernt aus User-Feedback
   */
  async learnFromFeedback(promptId, wasCorrect, correctedIntent = null) {
    // Update confidence scores in TypeDB
    // Implementierung später
  }

  /**
   * Sucht ähnliche vergangene Prompts (für Pattern-Learning)
   */
  async findSimilarPrompts(currentPrompt, limit = 5) {
    // Nutzt Embeddings oder Keyword-Matching
    // Gibt ähnliche Prompts + deren erkannten Intent zurück
  }
}

module.exports = IntentEngine;
```

---

## 3. Dynamisches Formular-System

### 3.1 Workflow

```
Intent erkannt: "meeting_schedule"
    ↓
Form Generator erstellt JSON Schema
    ↓
Frontend rendert dynamisches Formular
    ↓
User füllt Felder aus (mit Pre-filled Entities)
    ↓
Submission → Validation
    ↓
Speicherung in TypeDB
    ↓
Trigger: OneDrive Document Retrieval
```

### 3.2 Implementierung

**File:** `remote-mcp-server/form-generator.js`

```javascript
class DynamicFormGenerator {
  /**
   * Generiert Formular-Schema basierend auf Intent
   */
  generateFormSchema(intent, extractedEntities = {}) {
    const schemas = {
      meeting_schedule: {
        formId: 'meeting-form',
        title: 'Sitzung organisieren',
        description: 'Bitte vervollständigen Sie die Sitzungsinformationen',
        fields: [
          {
            name: 'meeting_type',
            type: 'select',
            label: 'Sitzungstyp',
            required: true,
            options: [
              { value: 'gemeinderat', label: 'Gemeinderatssitzung' },
              { value: 'ma_sitzung', label: 'Mitarbeiter-Sitzung' },
              { value: 'ausschuss', label: 'Ausschusssitzung' }
            ],
            defaultValue: extractedEntities.meeting_type || ''
          },
          {
            name: 'date',
            type: 'date',
            label: 'Datum',
            required: true,
            defaultValue: extractedEntities.date || ''
          },
          {
            name: 'time',
            type: 'time',
            label: 'Uhrzeit',
            required: true,
            defaultValue: extractedEntities.time || ''
          },
          {
            name: 'location',
            type: 'text',
            label: 'Ort',
            required: true,
            defaultValue: extractedEntities.location || 'Rathaus, Sitzungszimmer 1'
          },
          {
            name: 'participants',
            type: 'multi-select',
            label: 'Teilnehmer',
            required: true,
            options: [], // Wird dynamisch aus DB geladen
            defaultValue: extractedEntities.participants || []
          },
          {
            name: 'topics',
            type: 'dynamic-list',
            label: 'Tagesordnungspunkte',
            required: true,
            fields: [
              { name: 'topic', type: 'text', label: 'Thema' },
              { name: 'description', type: 'textarea', label: 'Beschreibung' },
              { name: 'documents_needed', type: 'checkbox', label: 'Dokumente benötigt' }
            ],
            defaultValue: (extractedEntities.topics || []).map(topic => ({
              topic,
              description: '',
              documents_needed: true
            }))
          },
          {
            name: 'protocol_template',
            type: 'select',
            label: 'Protokoll-Vorlage',
            required: true,
            options: [], // Wird aus DB geladen
            defaultValue: 'standard_gemeinderat'
          }
        ],
        actions: [
          {
            type: 'submit',
            label: 'Sitzung speichern & Dokumente abrufen',
            endpoint: '/api/meetings/create'
          },
          {
            type: 'cancel',
            label: 'Abbrechen'
          }
        ],
        onSubmitSuccess: 'fetch_related_documents'
      },

      protocol_generate: {
        formId: 'protocol-form',
        title: 'Protokoll generieren',
        fields: [
          {
            name: 'meeting_id',
            type: 'select',
            label: 'Sitzung auswählen',
            required: true,
            options: [] // Wird dynamisch geladen
          },
          {
            name: 'audio_file',
            type: 'file',
            label: 'Aufnahme hochladen (optional)',
            accept: 'audio/*',
            required: false
          },
          {
            name: 'manual_notes',
            type: 'textarea',
            label: 'Manuelle Notizen',
            required: false
          }
        ],
        actions: [
          {
            type: 'submit',
            label: 'Protokoll erstellen',
            endpoint: '/api/protocols/generate'
          }
        ]
      }
    };

    return schemas[intent] || null;
  }

  /**
   * Lädt dynamische Optionen (Teilnehmer, Templates)
   */
  async loadDynamicOptions(fieldName, context = {}) {
    switch (fieldName) {
      case 'participants':
        return await this.getParticipantsFromDB(context.meeting_type);
      case 'protocol_template':
        return await this.getProtocolTemplates(context.meeting_type);
      default:
        return [];
    }
  }
}

module.exports = DynamicFormGenerator;
```

**Frontend Integration:** `Claude-webapp/public/dynamic-forms.js`

```javascript
class DynamicFormRenderer {
  constructor(containerId) {
    this.container = document.getElementById(containerId);
  }

  /**
   * Rendert Formular aus Schema
   */
  render(schema) {
    const formHTML = `
      <div class="dynamic-form" id="${schema.formId}">
        <h2>${schema.title}</h2>
        <p class="form-description">${schema.description}</p>
        <form id="${schema.formId}-element">
          ${schema.fields.map(field => this.renderField(field)).join('')}
          <div class="form-actions">
            ${schema.actions.map(action => this.renderAction(action)).join('')}
          </div>
        </form>
      </div>
    `;

    this.container.innerHTML = formHTML;
    this.attachEventListeners(schema);
  }

  renderField(field) {
    switch (field.type) {
      case 'text':
        return `
          <div class="form-field">
            <label for="${field.name}">${field.label}${field.required ? ' *' : ''}</label>
            <input type="text"
                   id="${field.name}"
                   name="${field.name}"
                   value="${field.defaultValue || ''}"
                   ${field.required ? 'required' : ''}>
          </div>
        `;

      case 'select':
        return `
          <div class="form-field">
            <label for="${field.name}">${field.label}${field.required ? ' *' : ''}</label>
            <select id="${field.name}"
                    name="${field.name}"
                    ${field.required ? 'required' : ''}>
              <option value="">Bitte wählen...</option>
              ${field.options.map(opt => `
                <option value="${opt.value}" ${opt.value === field.defaultValue ? 'selected' : ''}>
                  ${opt.label}
                </option>
              `).join('')}
            </select>
          </div>
        `;

      case 'dynamic-list':
        return `
          <div class="form-field dynamic-list">
            <label>${field.label}${field.required ? ' *' : ''}</label>
            <div id="${field.name}-container" class="dynamic-list-container">
              ${(field.defaultValue || [{}]).map((item, idx) =>
                this.renderDynamicListItem(field, item, idx)
              ).join('')}
            </div>
            <button type="button"
                    class="add-item-btn"
                    data-field="${field.name}">
              + Weiteren Punkt hinzufügen
            </button>
          </div>
        `;

      // Weitere Field-Types...
      default:
        return '';
    }
  }

  renderDynamicListItem(field, item, index) {
    return `
      <div class="dynamic-list-item" data-index="${index}">
        ${field.fields.map(subField => `
          <input type="${subField.type || 'text'}"
                 name="${field.name}[${index}][${subField.name}]"
                 placeholder="${subField.label}"
                 value="${item[subField.name] || ''}">
        `).join('')}
        <button type="button" class="remove-item-btn" data-index="${index}">×</button>
      </div>
    `;
  }
}
```

---

## 4. TypeDB 3.x Schema & Integration

### 4.1 Vollständiges Schema

**File:** `remote-mcp-server/typedb/schema.tql`

```typeql
define

# ===== ENTITIES =====

meeting sub entity,
  owns meeting-id @key,
  owns meeting-date,
  owns meeting-time,
  owns meeting-location,
  owns meeting-type,
  owns status,  # scheduled, in_progress, completed
  owns created-at,
  owns updated-at,
  plays meeting-participation:meeting,
  plays meeting-agenda:meeting,
  plays meeting-protocol:meeting,
  plays document-link:meeting;

person sub entity,
  owns person-id @key,
  owns name,
  owns email,
  owns phone,
  owns role,  # gemeinderat, mitarbeiter, buergermeister
  plays meeting-participation:participant;

agenda-item sub entity,
  owns item-id @key,
  owns topic,
  owns description,
  owns priority,
  owns duration-minutes,
  owns order-index,
  plays meeting-agenda:item,
  plays agenda-document-link:agenda,
  plays discussion:topic;

document sub entity,
  owns doc-id @key,
  owns onedrive-path,
  owns onedrive-id,
  owns filename,
  owns doc-type,  # pdf, docx, xlsx, pptx
  owns file-size,
  owns version,
  owns uploaded-at,
  plays agenda-document-link:document,
  plays document-version:current,
  plays document-version:previous;

protocol sub entity,
  owns protocol-id @key,
  owns content-markdown,
  owns content-html,
  owns content-pdf-path,
  owns template-id,
  owns created-at,
  owns created-by,
  owns approved,
  owns approved-by,
  owns approved-at,
  plays meeting-protocol:protocol;

protocol-template sub entity,
  owns template-id @key,
  owns template-name,
  owns template-content,  # Handlebars/Mustache template
  owns meeting-type,
  owns is-default;

audio-recording sub entity,
  owns recording-id @key,
  owns file-path,
  owns duration-seconds,
  owns recorded-at,
  owns transcription-status,  # pending, processing, completed, failed
  plays recording-link:recording;

transcription sub entity,
  owns transcription-id @key,
  owns full-text,
  owns segments-json,  # Array von {start, end, speaker, text}
  owns language,
  owns created-at,
  plays recording-link:transcription;

intent-analysis sub entity,
  owns analysis-id @key,
  owns prompt,
  owns detected-intent,
  owns confidence,
  owns entities-json,
  owns timestamp,
  owns user-feedback,  # correct, incorrect, partially_correct
  owns corrected-intent;

# ===== RELATIONS =====

meeting-participation sub relation,
  relates meeting,
  relates participant,
  owns attendance-status,  # confirmed, declined, maybe
  owns role-in-meeting;  # organizer, participant, observer

meeting-agenda sub relation,
  relates meeting,
  relates item;

agenda-document-link sub relation,
  relates agenda,
  relates document;

document-link sub relation,
  relates meeting,
  relates document;

meeting-protocol sub relation,
  relates meeting,
  relates protocol;

recording-link sub relation,
  relates meeting,
  relates recording,
  relates transcription;

document-version sub relation,
  relates current,
  relates previous,
  owns version-number,
  owns changed-at,
  owns change-description;

discussion sub relation,
  relates topic,
  relates participant,
  owns statement-text,
  owns timestamp-in-recording,
  owns sentiment;  # positive, neutral, negative

# ===== ATTRIBUTES =====

meeting-id sub attribute, value string;
meeting-date sub attribute, value datetime;
meeting-time sub attribute, value string;
meeting-location sub attribute, value string;
meeting-type sub attribute, value string;
status sub attribute, value string;

person-id sub attribute, value string;
name sub attribute, value string;
email sub attribute, value string;
phone sub attribute, value string;
role sub attribute, value string;

item-id sub attribute, value string;
topic sub attribute, value string;
description sub attribute, value string;
priority sub attribute, value long;
duration-minutes sub attribute, value long;
order-index sub attribute, value long;

doc-id sub attribute, value string;
onedrive-path sub attribute, value string;
onedrive-id sub attribute, value string;
filename sub attribute, value string;
doc-type sub attribute, value string;
file-size sub attribute, value long;
version sub attribute, value string;
version-number sub attribute, value long;

protocol-id sub attribute, value string;
content-markdown sub attribute, value string;
content-html sub attribute, value string;
content-pdf-path sub attribute, value string;
template-id sub attribute, value string;
template-name sub attribute, value string;
template-content sub attribute, value string;

recording-id sub attribute, value string;
file-path sub attribute, value string;
duration-seconds sub attribute, value long;
transcription-status sub attribute, value string;

transcription-id sub attribute, value string;
full-text sub attribute, value string;
segments-json sub attribute, value string;
language sub attribute, value string;

analysis-id sub attribute, value string;
prompt sub attribute, value string;
detected-intent sub attribute, value string;
confidence sub attribute, value double;
entities-json sub attribute, value string;
user-feedback sub attribute, value string;
corrected-intent sub attribute, value string;

created-at sub attribute, value datetime;
updated-at sub attribute, value datetime;
uploaded-at sub attribute, value datetime;
recorded-at sub attribute, value datetime;
changed-at sub attribute, value datetime;
timestamp sub attribute, value long;
approved sub attribute, value boolean;
approved-by sub attribute, value string;
approved-at sub attribute, value datetime;
created-by sub attribute, value string;
is-default sub attribute, value boolean;

attendance-status sub attribute, value string;
role-in-meeting sub attribute, value string;
statement-text sub attribute, value string;
timestamp-in-recording sub attribute, value double;
sentiment sub attribute, value string;
change-description sub attribute, value string;

# ===== RULES (Inferenz-Regeln) =====

# Regel: Wenn alle Teilnehmer confirmed haben, setze Meeting-Status auf "ready"
rule meeting-ready-when-all-confirmed:
  when {
    $m isa meeting, has status "scheduled";
    $mp1(meeting: $m, participant: $p1) isa meeting-participation, has attendance-status "confirmed";
    not {
      $mp2(meeting: $m, participant: $p2) isa meeting-participation, has attendance-status $status;
      $status != "confirmed";
    };
  } then {
    $m has status "ready";
  };

# Regel: Hohe Priorität bei Agenda-Items → Dokumente müssen vorhanden sein
rule high-priority-requires-documents:
  when {
    $ai isa agenda-item, has priority $p;
    $p > 8;
    $ma(meeting: $m, item: $ai) isa meeting-agenda;
    not {
      $adl(agenda: $ai, document: $doc) isa agenda-document-link;
    };
  } then {
    # Trigger: Warnung an Organizer
    # (in Praxis: Event in Notification-System)
  };
```

### 4.2 TypeDB Integration

**File:** `remote-mcp-server/typedb-connector.js`

```javascript
const { TypeDB } = require('typedb-client');
const { v4: uuidv4 } = require('uuid');

class TypeDBConnector {
  constructor(host = 'localhost:1729') {
    this.client = TypeDB.coreClient(host);
    this.database = 'meeting_knowledge';
  }

  async initialize() {
    // Erstelle Datenbank falls nicht vorhanden
    const databases = await this.client.databases.all();
    const exists = databases.some(db => db.name === this.database);

    if (!exists) {
      await this.client.databases.create(this.database);
      console.log(`✅ Datenbank '${this.database}' erstellt`);

      // Schema laden
      await this.loadSchema();
    }
  }

  async loadSchema() {
    const session = await this.client.session(this.database, 'schema');
    const transaction = await session.transaction('write');

    try {
      const schemaPath = path.join(__dirname, 'typedb', 'schema.tql');
      const schema = await fs.readFile(schemaPath, 'utf-8');
      await transaction.query.define(schema);
      await transaction.commit();
      console.log('✅ Schema geladen');
    } finally {
      await transaction.close();
      await session.close();
    }
  }

  /**
   * Speichert Meeting in TypeDB
   */
  async createMeeting(meetingData) {
    const session = await this.client.session(this.database, 'data');
    const transaction = await session.transaction('write');

    try {
      const meetingId = uuidv4();

      // Meeting einfügen
      let query = `
        insert
        $m isa meeting,
          has meeting-id "${meetingId}",
          has meeting-date ${meetingData.date},
          has meeting-time "${meetingData.time}",
          has meeting-location "${meetingData.location}",
          has meeting-type "${meetingData.meeting_type}",
          has status "scheduled",
          has created-at ${new Date().toISOString()};
      `;

      // Teilnehmer hinzufügen
      for (const participantId of meetingData.participants) {
        query += `
        match
          $m isa meeting, has meeting-id "${meetingId}";
          $p isa person, has person-id "${participantId}";
        insert
          (meeting: $m, participant: $p) isa meeting-participation,
            has attendance-status "pending";
        `;
      }

      // Agenda Items
      for (let i = 0; i < meetingData.topics.length; i++) {
        const topic = meetingData.topics[i];
        const itemId = uuidv4();

        query += `
        match
          $m isa meeting, has meeting-id "${meetingId}";
        insert
          $ai isa agenda-item,
            has item-id "${itemId}",
            has topic "${topic.topic}",
            has description "${topic.description || ''}",
            has order-index ${i},
            has priority ${topic.priority || 5};
          (meeting: $m, item: $ai) isa meeting-agenda;
        `;
      }

      await transaction.query.insert(query);
      await transaction.commit();

      return { meetingId, success: true };
    } catch (error) {
      console.error('Fehler beim Speichern:', error);
      return { success: false, error: error.message };
    } finally {
      await transaction.close();
      await session.close();
    }
  }

  /**
   * Ruft Meeting-Details ab (inkl. Agenda, Teilnehmer)
   */
  async getMeetingDetails(meetingId) {
    const session = await this.client.session(this.database, 'data');
    const transaction = await session.transaction('read');

    try {
      // Meeting-Basis-Daten
      const meetingQuery = `
        match
        $m isa meeting, has meeting-id "${meetingId}",
          has meeting-date $date,
          has meeting-time $time,
          has meeting-location $loc,
          has meeting-type $type,
          has status $status;
        get $m, $date, $time, $loc, $type, $status;
      `;

      const meetingResult = await transaction.query.match(meetingQuery);
      const meetingConcepts = await meetingResult.collect();

      if (meetingConcepts.length === 0) {
        return null;
      }

      const meeting = {
        id: meetingId,
        date: meetingConcepts[0].get('date').value,
        time: meetingConcepts[0].get('time').value,
        location: meetingConcepts[0].get('loc').value,
        type: meetingConcepts[0].get('type').value,
        status: meetingConcepts[0].get('status').value,
        participants: [],
        agenda: []
      };

      // Teilnehmer
      const participantsQuery = `
        match
        $m isa meeting, has meeting-id "${meetingId}";
        $mp(meeting: $m, participant: $p) isa meeting-participation,
          has attendance-status $astatus;
        $p has name $name, has email $email;
        get $name, $email, $astatus;
      `;

      const participantsResult = await transaction.query.match(participantsQuery);
      const participantsConcepts = await participantsResult.collect();

      for (const concept of participantsConcepts) {
        meeting.participants.push({
          name: concept.get('name').value,
          email: concept.get('email').value,
          status: concept.get('astatus').value
        });
      }

      // Agenda Items
      const agendaQuery = `
        match
        $m isa meeting, has meeting-id "${meetingId}";
        $ma(meeting: $m, item: $ai) isa meeting-agenda;
        $ai has topic $topic,
           has description $desc,
           has order-index $order;
        get $topic, $desc, $order;
      `;

      const agendaResult = await transaction.query.match(agendaQuery);
      const agendaConcepts = await agendaResult.collect();

      for (const concept of agendaConcepts) {
        meeting.agenda.push({
          topic: concept.get('topic').value,
          description: concept.get('desc').value,
          order: concept.get('order').value
        });
      }

      meeting.agenda.sort((a, b) => a.order - b.order);

      return meeting;
    } finally {
      await transaction.close();
      await session.close();
    }
  }
}

module.exports = TypeDBConnector;
```

---

## 5. OneDrive Dokumenten-Retrieval

### 5.1 Workflow

```
Agenda-Item erstellt → Topic erkannt
    ↓
OneDrive Search mit Microsoft Graph API
    ↓
Keywords: Topic-Name + Meeting-Type
    ↓
Finde relevante Dokumente (PDF, DOCX, XLSX)
    ↓
Speichere Links in TypeDB (agenda-document-link)
    ↓
Zeige Dokumente in UI an
```

### 5.2 Implementierung

**File:** `remote-mcp-server/onedrive-retrieval.js`

```javascript
const { Client } = require('@microsoft/microsoft-graph-client');
require('isomorphic-fetch');

class OneDriveRetrieval {
  constructor(accessToken) {
    this.client = Client.init({
      authProvider: (done) => {
        done(null, accessToken);
      }
    });
  }

  /**
   * Sucht Dokumente basierend auf Agenda-Item Topic
   */
  async searchDocumentsForTopic(topic, meetingType) {
    try {
      // Suche in OneDrive
      const searchQuery = `${topic} ${meetingType}`;
      const searchResult = await this.client
        .api('/me/drive/root/search(q=\'' + searchQuery + '\')')
        .get();

      const documents = searchResult.value
        .filter(item => !item.folder) // Nur Dateien
        .filter(item => {
          const ext = item.name.split('.').pop().toLowerCase();
          return ['pdf', 'docx', 'xlsx', 'pptx'].includes(ext);
        })
        .map(item => ({
          id: item.id,
          name: item.name,
          path: item.parentReference.path + '/' + item.name,
          webUrl: item.webUrl,
          size: item.size,
          type: item.name.split('.').pop().toLowerCase(),
          lastModified: item.lastModifiedDateTime
        }));

      return documents;
    } catch (error) {
      console.error('OneDrive Suche fehlgeschlagen:', error);
      return [];
    }
  }

  /**
   * Lädt Dokument herunter (für Verarbeitung)
   */
  async downloadDocument(documentId) {
    try {
      const downloadUrl = await this.client
        .api(`/me/drive/items/${documentId}`)
        .select('@microsoft.graph.downloadUrl')
        .get();

      const response = await fetch(downloadUrl['@microsoft.graph.downloadUrl']);
      const buffer = await response.buffer();

      return buffer;
    } catch (error) {
      console.error('Download fehlgeschlagen:', error);
      return null;
    }
  }

  /**
   * Erstellt Freigabe-Link für Dokument
   */
  async createSharingLink(documentId) {
    try {
      const permission = await this.client
        .api(`/me/drive/items/${documentId}/createLink`)
        .post({
          type: 'view',
          scope: 'organization'
        });

      return permission.link.webUrl;
    } catch (error) {
      console.error('Sharing Link fehlgeschlagen:', error);
      return null;
    }
  }
}

module.exports = OneDriveRetrieval;
```

**Integration in MCP Skill:**

```javascript
// remote-mcp-server/skills/document-retrieval-skill.js

async function handleDocumentRetrieval(agendaItemId, topic, meetingType) {
  const onedrive = new OneDriveRetrieval(accessToken);
  const documents = await onedrive.searchDocumentsForTopic(topic, meetingType);

  const typedb = new TypeDBConnector();

  for (const doc of documents) {
    await typedb.linkDocumentToAgenda(agendaItemId, doc);
  }

  return {
    success: true,
    documentsFound: documents.length,
    documents
  };
}
```

---

## 6. Speech-to-Text & Transkription

### 6.1 Technologie-Optionen

**Option A: OpenAI Whisper (lokal oder API)**
- Pro: Sehr gute Qualität, Deutsch-Support
- Con: API-Kosten

**Option B: Azure Speech Services**
- Pro: Microsoft-Integration, Echtzeit möglich
- Con: Kosten

**Option C: Whisper.cpp (lokal)**
- Pro: Keine API-Kosten, Privacy
- Con: Server-Ressourcen

**Empfehlung:** **Azure Speech Services** (bereits Microsoft-Stack)

### 6.2 Implementierung

**File:** `remote-mcp-server/speech-to-text.js`

```javascript
const sdk = require('microsoft-cognitiveservices-speech-sdk');
const fs = require('fs');

class SpeechToText {
  constructor(subscriptionKey, region) {
    this.subscriptionKey = subscriptionKey;
    this.region = region;
  }

  /**
   * Transkribiert Audio-Datei
   */
  async transcribeAudio(audioFilePath, language = 'de-DE') {
    return new Promise((resolve, reject) => {
      const audioConfig = sdk.AudioConfig.fromWavFileInput(
        fs.readFileSync(audioFilePath)
      );

      const speechConfig = sdk.SpeechConfig.fromSubscription(
        this.subscriptionKey,
        this.region
      );
      speechConfig.speechRecognitionLanguage = language;

      const recognizer = new sdk.SpeechRecognizer(speechConfig, audioConfig);

      const segments = [];
      let fullText = '';

      recognizer.recognized = (s, e) => {
        if (e.result.reason === sdk.ResultReason.RecognizedSpeech) {
          const segment = {
            text: e.result.text,
            offset: e.result.offset / 10000000, // in Sekunden
            duration: e.result.duration / 10000000
          };

          segments.push(segment);
          fullText += e.result.text + ' ';
        }
      };

      recognizer.sessionStopped = () => {
        recognizer.stopContinuousRecognitionAsync();
        resolve({
          fullText: fullText.trim(),
          segments,
          language
        });
      };

      recognizer.canceled = (s, e) => {
        recognizer.stopContinuousRecognitionAsync();
        reject(new Error(e.errorDetails));
      };

      recognizer.startContinuousRecognitionAsync();
    });
  }

  /**
   * Speaker Diarization (wer hat was gesagt)
   */
  async transcribeWithSpeakers(audioFilePath) {
    // Azure Speaker Recognition API
    // Identifiziert verschiedene Sprecher
    // Gibt zurück: { speaker: 'Speaker1', text: '...', timestamp: ... }
  }
}

module.exports = SpeechToText;
```

**Frontend: Audio-Aufnahme**

```javascript
// Claude-webapp/public/audio-recorder.js

class MeetingRecorder {
  constructor() {
    this.mediaRecorder = null;
    this.audioChunks = [];
  }

  async startRecording() {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    this.mediaRecorder = new MediaRecorder(stream);

    this.mediaRecorder.ondataavailable = (event) => {
      this.audioChunks.push(event.data);
    };

    this.mediaRecorder.start();
    console.log('🎙️ Aufnahme gestartet');
  }

  async stopRecording() {
    return new Promise((resolve) => {
      this.mediaRecorder.onstop = () => {
        const audioBlob = new Blob(this.audioChunks, { type: 'audio/webm' });
        this.audioChunks = [];
        resolve(audioBlob);
      };

      this.mediaRecorder.stop();
      console.log('⏹️ Aufnahme beendet');
    });
  }

  async uploadRecording(blob, meetingId) {
    const formData = new FormData();
    formData.append('audio', blob, `meeting-${meetingId}.webm`);
    formData.append('meetingId', meetingId);

    const response = await fetch('/api/meetings/upload-recording', {
      method: 'POST',
      body: formData,
      headers: {
        'Authorization': `Bearer ${localStorage.getItem('token')}`
      }
    });

    return response.json();
  }
}
```

---

## 7. Protokoll-Generierung

### 7.1 Template-System

**Handlebars-Template Beispiel:**

```handlebars
{{! protocol-template-gemeinderat.hbs }}

# Protokoll Gemeinderatssitzung

**Datum:** {{formatDate meeting.date}}
**Uhrzeit:** {{meeting.time}}
**Ort:** {{meeting.location}}

## Teilnehmer

{{#each participants}}
- {{name}} ({{role}}){{#if attendance.status}} - {{attendance.status}}{{/if}}
{{/each}}

## Tagesordnung

{{#each agenda}}
### {{order}}. {{topic}}

{{#if description}}
{{description}}
{{/if}}

{{#if documents}}
**Relevante Dokumente:**
{{#each documents}}
- [{{name}}]({{webUrl}})
{{/each}}
{{/if}}

{{#if discussion}}
**Diskussion:**

{{#each discussion}}
- **{{speaker}}**: {{statement}}
{{/each}}
{{/if}}

{{#if decision}}
**Beschluss:**
{{decision}}
{{/if}}

---

{{/each}}

## Unterschriften

Protokollführer: _______________________

Vorsitzender: _______________________

Datum: {{today}}
```

### 7.2 Implementierung

**File:** `remote-mcp-server/protocol-generator.js`

```javascript
const Handlebars = require('handlebars');
const PDFDocument = require('pdfkit');
const fs = require('fs');
const path = require('path');

class ProtocolGenerator {
  constructor(typedbConnector) {
    this.typedb = typedbConnector;
    this.registerHelpers();
  }

  registerHelpers() {
    Handlebars.registerHelper('formatDate', (date) => {
      return new Date(date).toLocaleDateString('de-DE', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      });
    });

    Handlebars.registerHelper('today', () => {
      return new Date().toLocaleDateString('de-DE');
    });
  }

  /**
   * Generiert Protokoll aus Meeting-Daten
   */
  async generateProtocol(meetingId, transcription = null) {
    // 1. Meeting-Daten aus TypeDB holen
    const meetingData = await this.typedb.getMeetingDetails(meetingId);

    if (!meetingData) {
      throw new Error(`Meeting ${meetingId} nicht gefunden`);
    }

    // 2. Transkription analysieren (falls vorhanden)
    let discussions = [];
    if (transcription) {
      discussions = await this.analyzeTranscription(
        transcription,
        meetingData.agenda
      );
    }

    // 3. Template laden
    const template = await this.loadTemplate(meetingData.type);

    // 4. Daten zusammenstellen
    const templateData = {
      meeting: meetingData,
      participants: meetingData.participants,
      agenda: meetingData.agenda.map((item, idx) => ({
        ...item,
        order: idx + 1,
        discussion: discussions.filter(d => d.topicId === item.id)
      }))
    };

    // 5. Markdown generieren
    const markdown = template(templateData);

    // 6. PDF generieren
    const pdfPath = await this.generatePDF(markdown, meetingId);

    // 7. In TypeDB speichern
    await this.typedb.saveProtocol({
      meetingId,
      contentMarkdown: markdown,
      pdfPath,
      createdBy: 'system',
      approved: false
    });

    return {
      markdown,
      pdfPath,
      preview: markdown.substring(0, 500) + '...'
    };
  }

  /**
   * Lädt Template aus DB oder Dateisystem
   */
  async loadTemplate(meetingType) {
    // Aus TypeDB laden
    const templateRecord = await this.typedb.getProtocolTemplate(meetingType);

    if (templateRecord) {
      return Handlebars.compile(templateRecord.content);
    }

    // Fallback: Dateisystem
    const templatePath = path.join(__dirname, 'templates', `${meetingType}.hbs`);
    const templateString = fs.readFileSync(templatePath, 'utf-8');
    return Handlebars.compile(templateString);
  }

  /**
   * Analysiert Transkription mit Claude
   */
  async analyzeTranscription(transcription, agenda) {
    const Anthropic = require('@anthropic-ai/sdk');
    const claude = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });

    const prompt = `Analysiere folgende Sitzungstranskription und extrahiere:
1. Welcher Sprecher zu welchem Tagesordnungspunkt gesprochen hat
2. Kernaussagen pro Sprecher
3. Beschlüsse die gefasst wurden

Tagesordnung:
${agenda.map((item, i) => `${i + 1}. ${item.topic}`).join('\n')}

Transkription:
${transcription.fullText}

OUTPUT als JSON:
{
  "discussions": [
    {
      "topicId": "uuid",
      "speaker": "Name",
      "statement": "Zusammenfassung",
      "timestamp": 123.45
    }
  ],
  "decisions": [
    {
      "topicId": "uuid",
      "decision": "Beschlusstext",
      "votingResult": "einstimmig/mehrheitlich/abgelehnt"
    }
  ]
}`;

    const response = await claude.messages.create({
      model: 'claude-sonnet-4-5-20250929',
      max_tokens: 4096,
      messages: [{ role: 'user', content: prompt }]
    });

    const analysisText = response.content[0].text;
    const jsonMatch = analysisText.match(/\{[\s\S]*\}/);

    return JSON.parse(jsonMatch[0]);
  }

  /**
   * Generiert PDF aus Markdown
   */
  async generatePDF(markdown, meetingId) {
    const outputPath = path.join(__dirname, 'protocols', `${meetingId}.pdf`);

    // Markdown → HTML → PDF (via pdfkit oder puppeteer)
    const doc = new PDFDocument();
    const stream = fs.createWriteStream(outputPath);
    doc.pipe(stream);

    // Einfache Markdown-Rendering
    const lines = markdown.split('\n');
    for (const line of lines) {
      if (line.startsWith('# ')) {
        doc.fontSize(20).text(line.substring(2));
      } else if (line.startsWith('## ')) {
        doc.fontSize(16).text(line.substring(3));
      } else {
        doc.fontSize(12).text(line);
      }
    }

    doc.end();

    return new Promise((resolve) => {
      stream.on('finish', () => resolve(outputPath));
    });
  }
}

module.exports = ProtocolGenerator;
```

---

## 8. LFM2_vl Integration für Graph Knowledge

### 8.1 Was ist LFM2_vl?

**LFM2_vl** = Large Foundation Model 2 - Vision/Language

Nutzen:
- Multimodale Analyse (Text + Bilder aus Dokumenten)
- Embeddings für Semantic Search
- Knowledge Graph Enrichment

### 8.2 Integration

```javascript
// remote-mcp-server/lfm2-integration.js

class LFM2VisionLanguage {
  constructor(apiEndpoint, apiKey) {
    this.endpoint = apiEndpoint;
    this.apiKey = apiKey;
  }

  /**
   * Erzeugt Embeddings für Semantic Search
   */
  async generateEmbeddings(text) {
    const response = await fetch(`${this.endpoint}/embeddings`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        input: text,
        model: 'lfm2-vl'
      })
    });

    const data = await response.json();
    return data.embedding; // Array von floats
  }

  /**
   * Analysiert Dokument (Text + Bilder)
   */
  async analyzeDocument(documentPath) {
    // Dokument hochladen und analysieren
    // Erkennt: Tabellen, Grafiken, Text, Struktur
  }

  /**
   * Knowledge Graph Enrichment
   */
  async enrichKnowledgeGraph(meetingId) {
    // 1. Hole Meeting-Daten aus TypeDB
    // 2. Erzeuge Embeddings für alle Texte
    // 3. Finde semantische Verbindungen
    // 4. Speichere neue Relationen in TypeDB
  }
}
```

**Use Case: Dokument-Suche mit Semantik**

```javascript
async function semanticDocumentSearch(query, typedbConnector, lfm2) {
  // 1. Query Embedding erstellen
  const queryEmbedding = await lfm2.generateEmbeddings(query);

  // 2. Alle Dokumente aus TypeDB holen
  const documents = await typedbConnector.getAllDocuments();

  // 3. Für jedes Dokument: Embedding vergleichen (Cosine Similarity)
  const results = documents.map(doc => ({
    ...doc,
    similarity: cosineSimilarity(queryEmbedding, doc.embedding)
  }));

  // 4. Nach Similarity sortieren
  results.sort((a, b) => b.similarity - a.similarity);

  return results.slice(0, 10); // Top 10
}
```

---

## 9. Vollständiger Workflow: Sitzung organisieren

### 9.1 User-Journey

```
USER: "Ich muss eine Gemeinderatssitzung für nächsten Dienstag organisieren.
       Themen sind Haushalt 2026 und Schulhaus-Sanierung."

    ↓

SYSTEM (Intent-Engine):
- Intent: meeting_schedule
- Entities: {
    date: "2025-11-11",
    meeting_type: "gemeinderat",
    topics: ["Haushalt 2026", "Schulhaus-Sanierung"]
  }

    ↓

SYSTEM (Form Generator):
- Generiert Formular mit pre-filled Daten
- Zeigt in Claude-Webapp UI

    ↓

USER füllt restliche Felder aus:
- Uhrzeit: 18:00
- Teilnehmer: [auswählen aus DB]

    ↓

USER klickt "Speichern"

    ↓

SYSTEM:
1. Speichert Meeting in TypeDB
2. Sucht Dokumente auf OneDrive für beide Topics
3. Verlinkt Dokumente mit Agenda-Items in TypeDB
4. Sendet Einladungen an Teilnehmer (optional)

    ↓

RESPONSE an User:
"✅ Sitzung erstellt: GR-2025-11-11
 👥 5 Teilnehmer eingeladen
 📄 12 relevante Dokumente gefunden:
    - Haushaltsplan_2025.xlsx
    - Schulhaus_Baugutachten.pdf
    - ...

 Möchten Sie die Einladungen jetzt versenden?"
```

### 9.2 Während der Sitzung

```
USER startet Aufnahme in Claude-Webapp

    ↓

Audio-Stream → Server → Temporäre Datei

    ↓

USER beendet Aufnahme

    ↓

SYSTEM:
1. Transkribiert Audio (Azure Speech Services)
2. Analysiert Transkription mit Claude
3. Extrahiert Diskussionen pro Agenda-Item
4. Speichert in TypeDB

    ↓

USER: "Erstelle das Protokoll"

    ↓

SYSTEM:
1. Intent: protocol_generate
2. Lädt Meeting-Daten + Transkription
3. Lädt Template für "gemeinderat"
4. Generiert Markdown + PDF
5. Speichert in TypeDB + OneDrive

    ↓

RESPONSE:
"✅ Protokoll erstellt: GR-2025-11-11-Protokoll.pdf

 [PDF Download] [Markdown anzeigen] [Bearbeiten]

 Soll ich das Protokoll an alle Teilnehmer senden?"
```

---

## 10. Self-Learning Mechanismus

### 10.1 Lern-Zyklus

```
User-Prompt
    ↓
Intent-Erkennung (mit Confidence)
    ↓
System-Aktion
    ↓
User-Feedback (implizit oder explizit)
    ↓
Speicherung in TypeDB (intent-analysis Entity)
    ↓
Pattern-Erkennung über Zeit
    ↓
Update von Intent-Regeln
```

### 10.2 Implementierung

```javascript
// remote-mcp-server/learning-engine.js

class LearningEngine {
  constructor(typedbConnector, lfm2) {
    this.typedb = typedbConnector;
    this.lfm2 = lfm2;
  }

  /**
   * Feedback-Loop: War Intent-Erkennung korrekt?
   */
  async recordFeedback(analysisId, wasCorrect, correctedIntent = null) {
    await this.typedb.updateIntentAnalysis(analysisId, {
      userFeedback: wasCorrect ? 'correct' : 'incorrect',
      correctedIntent
    });

    // Wenn inkorrekt: Re-Train Pattern
    if (!wasCorrect && correctedIntent) {
      await this.updateIntentPatterns(analysisId, correctedIntent);
    }
  }

  /**
   * Analysiert vergangene Intent-Analysen für Pattern
   */
  async learnPatterns() {
    // Hole alle Intent-Analysen aus letzten 30 Tagen
    const analyses = await this.typedb.getRecentIntentAnalyses(30);

    // Gruppiere nach Intent
    const byIntent = {};
    for (const analysis of analyses) {
      if (!byIntent[analysis.detectedIntent]) {
        byIntent[analysis.detectedIntent] = [];
      }
      byIntent[analysis.detectedIntent].push(analysis.prompt);
    }

    // Für jeden Intent: Finde gemeinsame Keywords/Patterns
    const patterns = {};
    for (const [intent, prompts] of Object.entries(byIntent)) {
      patterns[intent] = await this.extractCommonPatterns(prompts);
    }

    // Speichere als "Learned Rules"
    await this.typedb.saveLearnedPatterns(patterns);

    return patterns;
  }

  /**
   * Extrahiert gemeinsame Patterns aus Prompts
   */
  async extractCommonPatterns(prompts) {
    // Nutze NLP oder Claude selbst
    const Anthropic = require('@anthropic-ai/sdk');
    const claude = new Anthropic({ apiKey: process.env.ANTHROPIC_API_KEY });

    const response = await claude.messages.create({
      model: 'claude-sonnet-4-5-20250929',
      max_tokens: 1000,
      messages: [{
        role: 'user',
        content: `Analysiere folgende Prompts und extrahiere gemeinsame Patterns (Keywords, Phrasen, Struktur):

${prompts.join('\n\n')}

OUTPUT als JSON:
{
  "keywords": ["wort1", "wort2"],
  "phrases": ["phrase 1", "phrase 2"],
  "structure_patterns": ["beschreibung"]
}`
      }]
    });

    const text = response.content[0].text;
    const jsonMatch = text.match(/\{[\s\S]*\}/);
    return JSON.parse(jsonMatch[0]);
  }
}
```

---

## 11. API Endpoints (Übersicht)

### Claude-Webapp Endpoints

```
POST /api/chat
  - Hauptendpoint für Chat-Nachrichten
  - Nutzt Intent-Engine zur Analyse

POST /api/meetings/create
  - Erstellt Meeting in TypeDB
  - Params: { date, time, location, meeting_type, participants[], topics[] }

GET /api/meetings/:id
  - Ruft Meeting-Details ab

POST /api/meetings/upload-recording
  - Upload von Audio-Aufnahme
  - Trigger: Speech-to-Text

POST /api/protocols/generate
  - Generiert Protokoll für Meeting
  - Params: { meetingId, transcriptionId? }

GET /api/protocols/:id
  - Ruft Protokoll ab (Markdown + PDF)

POST /api/forms/dynamic
  - Generiert dynamisches Formular
  - Params: { intent, entities }

GET /api/documents/search
  - OneDrive Dokumenten-Suche
  - Params: { query, meetingType }

POST /api/learning/feedback
  - Feedback für Intent-Erkennung
  - Params: { analysisId, wasCorrect, correctedIntent }
```

### Remote-MCP-Server Skills

```
meeting_management
  - create_meeting
  - get_meeting_details
  - update_meeting
  - list_meetings

document_retrieval
  - search_onedrive_documents
  - link_document_to_agenda
  - get_document_content

protocol_generation
  - generate_protocol
  - get_protocol_templates
  - create_custom_template

speech_to_text
  - transcribe_audio
  - transcribe_with_speakers

intent_recognition
  - analyze_intent
  - get_intent_patterns
  - update_patterns
```

---

## 12. Deployment & Infrastruktur

### 12.1 Server-Komponenten

```
┌─────────────────────────────────────────────────────┐
│  DigitalOcean App Platform                          │
│                                                      │
│  ┌────────────────┐  ┌──────────────────────────┐  │
│  │ Claude-Webapp  │  │ Remote-MCP-Server        │  │
│  │ (Port 3000)    │  │ (Port 8080)              │  │
│  │                │  │                          │  │
│  │ - Express      │  │ - Skill Router           │  │
│  │ - Anthropic SDK│  │ - TypeDB Client          │  │
│  │ - Auth/JWT     │  │ - OneDrive Integration   │  │
│  └────────────────┘  └──────────────────────────┘  │
│         │                       │                    │
│         └───────────┬───────────┘                    │
│                     │                                │
└─────────────────────┼────────────────────────────────┘
                      │
         ┌────────────┴────────────┐
         │                         │
    ┌────▼────┐            ┌──────▼──────┐
    │ TypeDB  │            │   Azure     │
    │ 3.x     │            │ Speech API  │
    │         │            └─────────────┘
    └─────────┘
         │
    ┌────▼─────────┐
    │   OneDrive   │
    │ (Documents)  │
    └──────────────┘
```

### 12.2 TypeDB Setup

```bash
# TypeDB 3.x Installation (Server)
wget https://repo.vaticle.com/repository/maven/com/vaticle/typedb/typedb-server/3.0.0/typedb-server-3.0.0.tar.gz
tar -xzf typedb-server-3.0.0.tar.gz
cd typedb-server-3.0.0
./typedb server

# Datenbank erstellen
./typedb console
> database create meeting_knowledge
> database list
```

**Docker Setup:**

```yaml
# docker-compose.yml
version: '3.8'

services:
  typedb:
    image: vaticle/typedb:3.0.0
    ports:
      - "1729:1729"
    volumes:
      - typedb-data:/opt/typedb/server/data

  claude-webapp:
    build: ./Claude-webapp
    ports:
      - "3000:3000"
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - TYPEDB_HOST=typedb:1729
      - AZURE_SPEECH_KEY=${AZURE_SPEECH_KEY}
    depends_on:
      - typedb

  remote-mcp-server:
    build: ./remote-mcp-server
    ports:
      - "8080:8080"
    environment:
      - TYPEDB_HOST=typedb:1729
      - AZURE_CLIENT_ID=${AZURE_CLIENT_ID}
      - AZURE_CLIENT_SECRET=${AZURE_CLIENT_SECRET}
    depends_on:
      - typedb

volumes:
  typedb-data:
```

---

## 13. Nächste Schritte (Implementierungs-Reihenfolge)

### Phase 1: Foundation (Woche 1-2)
1. ✅ TypeDB 3.x Setup & Schema
2. ✅ Intent-Engine Grundimplementierung
3. ✅ Form Generator (Backend + Frontend)
4. ✅ Meeting CRUD in TypeDB

### Phase 2: Integrations (Woche 3-4)
5. ✅ OneDrive Document Retrieval
6. ✅ Speech-to-Text Integration (Azure)
7. ✅ Protocol Generator (Templates + PDF)

### Phase 3: Intelligence (Woche 5-6)
8. ✅ LFM2_vl Integration (Embeddings)
9. ✅ Learning Engine (Feedback Loop)
10. ✅ Semantic Search

### Phase 4: Polish (Woche 7-8)
11. ✅ UI/UX Verbesserungen
12. ✅ Testing & Debugging
13. ✅ Deployment & Monitoring

---

## 14. Offene Fragen & Entscheidungen

### Technologie-Entscheidungen:

1. **LFM2_vl Zugang**: Wie/Wo hosten? API oder selbst-hosted?
   - → Bitte Details zu LFM2_vl bereitstellen

2. **Azure Speech Services**: Subscription Key verfügbar?
   - → Falls nicht: Alternative Whisper API

3. **TypeDB Hosting**: Lokal oder Cloud?
   - → Empfehlung: DigitalOcean Droplet (separat) oder als Docker Container

4. **Protokoll-Templates**:
   - Welche Meeting-Typen gibt es genau?
   - Gibt es existierende Vorlagen?

### Business-Logik:

5. **Versionierung**: Wie sollen Protokolle versioniert werden?
   - Auto-Versioning bei jeder Änderung?
   - Manual Approval-Flow?

6. **Berechtigungen**: Wer darf was?
   - Rollen: Admin, Organizer, Participant, Observer?

7. **Notifications**:
   - E-Mail bei Sitzungs-Einladung?
   - E-Mail bei Protokoll-Freigabe?

---

## Zusammenfassung

Dieses System kombiniert:

- 🧠 **Autonome Intent-Erkennung** (Claude als Meta-Analyzer)
- 📝 **Dynamische Formulare** (JSON-Schema-basiert)
- 🗄️ **TypeDB 3.x** als Graph Knowledge Database
- 📁 **OneDrive Integration** für Dokumente
- 🎙️ **Speech-to-Text** für Sitzungsaufzeichnungen
- 📄 **Template-basierte Protokoll-Generierung**
- 🔄 **Self-Learning** durch Feedback-Loops
- 🖼️ **LFM2_vl** für multimodale Analyse

**Nächster Schritt:** Welche Phase soll ich zuerst implementieren?
Oder haben Sie noch Fragen zur Architektur?
