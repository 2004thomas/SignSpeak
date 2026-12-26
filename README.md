<!-- @'
# SignSpeak

**An AI-Based Bidirectional Translator for Malayalam Speech and Indian Sign Language (ISL).**

SignSpeak aims to support communication between Malayalam speakers and ISL users through two translation directions:

1. Malayalam speech/text to ISL sign representations.
2. ISL gesture recognition to Malayalam text and speech.

## Technology Stack

- Mobile: React Native, Expo, TypeScript
- Backend: Python, FastAPI
- Database: PostgreSQL, SQLite
- Speech: Malayalam ASR and TTS
- NLP: Malayalam text processing and verified ISL concept mapping
- Computer Vision: MediaPipe, OpenCV
- Machine Learning: PyTorch, LSTM
- Visualisation: Sign videos, with a 3D avatar as a later enhancement

## Project Scope

The initial gesture-recognition prototype focuses on isolated signs.
Continuous ISL sentence translation is a separate, more advanced objective.

Sign mappings must be validated using credible ISL sources and ISL users.

## Repository Structure

- `mobile/` - Mobile application
- `backend/` - API and database services
- `ml/` - Dataset processing, training and evaluation
- `docs/` - Project documentation
- `assets/` - Sign videos, animations and metadata

## Development Status

Sprint 0 - Project foundation and environment setup.
'@ | Set-Content -Encoding UTF8 README.md -->


# SignSpeak
### AI-Powered Bidirectional Malayalam Speech ↔ Indian Sign Language Translation System

> **Project status:** Under Development  
> **Project type:** Final-Year B.Tech Computer Science Engineering Project  
> **Primary goal:** Develop an accessible communication system that facilitates interaction between Malayalam-speaking individuals and Indian Sign Language (ISL) users.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Problem Statement](#2-problem-statement)
3. [Project Objectives](#3-project-objectives)
4. [Scope and Limitations](#4-scope-and-limitations)
5. [System Architecture](#5-system-architecture)
6. [Technology Stack](#6-technology-stack)
7. [Core System Modules](#7-core-system-modules)
8. [AI and Machine Learning Strategy](#8-ai-and-machine-learning-strategy)
9. [ISL Dictionary and Gesture Asset Management](#9-isl-dictionary-and-gesture-asset-management)
10. [Database Architecture](#10-database-architecture)
11. [API Architecture](#11-api-architecture)
12. [Mobile Application Architecture](#12-mobile-application-architecture)
13. [3D Avatar and Animation System](#13-3d-avatar-and-animation-system)
14. [Offline Functionality](#14-offline-functionality)
15. [Dataset Strategy](#15-dataset-strategy)
16. [Security, Privacy and Data Integrity](#16-security-privacy-and-data-integrity)
17. [Testing and Evaluation](#17-testing-and-evaluation)
18. [Development Roadmap](#18-development-roadmap)
19. [Team Responsibilities](#19-team-responsibilities)
20. [Repository Structure](#20-repository-structure)
21. [Development Environment Setup](#21-development-environment-setup)
22. [Development Guidelines](#22-development-guidelines)
23. [Known Challenges and Risks](#23-known-challenges-and-risks)
24. [Future Enhancements](#24-future-enhancements)
25. [References and Resources](#25-references-and-resources)

---

# 1. Project Overview

SignSpeak is an AI-powered mobile application intended to bridge the communication gap between Malayalam-speaking individuals and people who communicate using Indian Sign Language (ISL).

The system is designed around two primary translation directions:

**Direction A: Malayalam Speech → Indian Sign Language**

1. Capture Malayalam speech through the device microphone.
2. Convert speech into Malayalam text using Automatic Speech Recognition (ASR).
3. Process and interpret the recognized text using Malayalam Natural Language Processing (NLP).
4. Identify the appropriate ISL concepts and sign sequences.
5. Retrieve the corresponding verified gesture assets.
6. Display the translated signs through a 3D avatar or sign-video playback.

**Direction B: Indian Sign Language → Malayalam Speech**

1. Capture the user's signing through the device camera.
2. Extract relevant hand and body movement information.
3. Process the extracted information using a trained sign-recognition model.
4. Identify the recognized ISL concept or sequence.
5. Convert the interpreted result into Malayalam text.
6. Generate Malayalam speech using Text-to-Speech (TTS).

The long-term objective is to develop a reliable, accessible and extensible translation platform with support for low-connectivity environments.

### Important linguistic consideration

Indian Sign Language is a natural language with its own linguistic structure. It is not a direct visual representation of spoken Malayalam or English.

Therefore, SignSpeak must not rely on simplistic one-to-one word replacement. Translation should account for ISL grammar, context, sign variations and non-manual features wherever the implementation supports them.

---

# 2. Problem Statement

Communication between Malayalam-speaking individuals and ISL users can be difficult when both parties do not understand each other's communication methods.

Existing translation approaches may have limitations involving:

- Limited regional-language support.
- Insufficient availability of ISL-focused translation systems.
- Dependence on internet connectivity.
- Lack of natural and understandable sign representation.
- Difficulty recognizing continuous signing.
- Limited availability of validated ISL datasets and gesture assets.

SignSpeak aims to address these challenges through a combination of speech processing, natural language processing, computer vision, machine learning and 3D animation.

---

# 3. Project Objectives

The major objectives are:

1. Develop a mobile application for bidirectional Malayalam–ISL communication.
2. Implement Malayalam speech recognition and speech synthesis.
3. Build an extensible ISL concept dictionary.
4. Develop an ISL gesture-recognition model using computer vision and machine learning.
5. Represent selected ISL signs through validated videos and 3D animations.
6. Implement a modular backend for user requests, sign metadata and asset management.
7. Provide offline access to previously downloaded resources wherever technically feasible.
8. Evaluate the system using appropriate linguistic, technical and usability metrics.
9. Design the architecture so that additional signs, datasets, models and languages can be introduced later.

---

# 4. Scope and Limitations

## Initial prototype scope

The initial working prototype will focus on a limited, carefully selected vocabulary.

| Component | Initial scope |
|---|---|
| Spoken language | Malayalam |
| Sign language | Indian Sign Language |
| Mobile platform | Android initially |
| Speech recognition | Malayalam ASR |
| Speech synthesis | Malayalam TTS |
| Sign recognition | Isolated-sign recognition |
| Initial vocabulary | Approximately 20–30 validated signs |
| Gesture representation | Video assets and later 3D animation |
| Backend | FastAPI |
| Database | PostgreSQL |
| Offline storage | SQLite and local asset storage |

The initial vocabulary is a prototype target, not a claim of complete ISL coverage.

## Important limitations

The following should be treated as separate development challenges:

- Isolated-sign recognition is not continuous sign-language translation.
- Recognizing hand landmarks alone may not capture every linguistic feature.
- A recognized sign does not automatically provide a complete sentence translation.
- Malayalam ASR performance may vary with accent, noise and speaking speed.
- Dictionary videos do not automatically constitute a suitable machine-learning dataset.
- 3D animation quality must be evaluated by people familiar with ISL.
- Offline functionality depends on the availability and performance of locally executable models and assets.

---

# 5. System Architecture

## 5.1 High-level architecture

```mermaid
flowchart TB
    U[User]

    subgraph Mobile["React Native Mobile Application"]
        UI[User Interface]
        MIC[Microphone Input]
        CAM[Camera Input]
        PLAYER[Video / 3D Avatar Player]
        CACHE[Local Cache and SQLite]
    end

    subgraph Backend["Python FastAPI Backend"]
        API[REST API]
        NLP[Malayalam NLP]
        DICT[ISL Dictionary Service]
        ASSET[Gesture Asset Service]
        INFERENCE[ML Inference Service]
    end

    subgraph AI["AI Processing"]
        ASR[Malayalam ASR]
        TTS[Malayalam TTS]
        MP[MediaPipe / OpenCV]
        MODEL[PyTorch Sign Recognition Model]
    end

    subgraph Storage["Data and Asset Storage"]
        DB[(PostgreSQL)]
        FILES[Video / GLB Asset Storage]
        DATA[Training Dataset]
    end

    U --> UI
    MIC --> ASR
    ASR --> API
    API --> NLP
    NLP --> DICT
    DICT --> DB
    DICT --> ASSET
    ASSET --> FILES
    FILES --> PLAYER
    PLAYER --> U

    CAM --> MP
    MP --> INFERENCE
    INFERENCE --> MODEL
    MODEL --> API
    API --> NLP
    NLP --> TTS
    TTS --> U

    CACHE <--> API
    CACHE <--> FILES
    DATA --> MODEL
```

This is the intended architecture. Individual modules will be integrated progressively.

## 5.2 Architectural principles

- Keep the mobile application, backend and AI processing modules loosely coupled.
- Separate sign metadata from large binary gesture assets.
- Use versioned APIs and database migrations.
- Keep machine-learning training separate from production inference.
- Support local caching without making the application dependent on a permanent connection.
- Use verified ISL mappings rather than arbitrary word substitutions.
- Keep the system extensible for additional languages and recognition models.

---

# 6. Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Mobile application | React Native | Cross-platform mobile development |
| Mobile framework | Expo | Application development and tooling |
| Language | TypeScript | Mobile application implementation |
| Backend | Python | Server-side application logic |
| API framework | FastAPI | REST API development |
| ORM | SQLAlchemy | Database interaction |
| Database | PostgreSQL | Persistent application data |
| Migrations | Alembic | Database schema versioning |
| Local database | SQLite | Offline metadata and caching |
| Computer vision | OpenCV | Camera and video processing |
| Landmark extraction | MediaPipe | Hand and body landmark extraction |
| ML framework | PyTorch | Sign-recognition model development |
| Speech recognition | IndicConformer or evaluated Malayalam ASR service | Malayalam speech-to-text |
| Speech synthesis | IndicTTS or evaluated Malayalam TTS service | Malayalam text-to-speech |
| 3D modelling | Blender | Avatar creation and animation |
| 3D asset format | GLB / glTF | Portable 3D assets |
| Version control | Git and GitHub | Source-code management |
| Development tools | VS Code, Android Studio | Development and debugging |

Technology choices for speech processing, mobile 3D rendering and on-device inference remain subject to compatibility and performance testing.

---

# 7. Core System Modules

## 7.1 Malayalam Speech Recognition

**Purpose:** Convert Malayalam speech into text.

Expected workflow:

```text
Microphone
    ↓
Audio capture
    ↓
Audio preprocessing
    ↓
Malayalam ASR
    ↓
Malayalam text
```

Potential implementation options:

- IndicConformer-based recognition.
- External Malayalam ASR service.
- Locally executable ASR model, if performance permits.

Selection criteria:

- Malayalam language accuracy.
- Accent robustness.
- Latency.
- Network requirements.
- API cost and licensing.
- Offline deployment feasibility.

## 7.2 Malayalam Natural Language Processing

**Purpose:** Interpret recognized Malayalam text and prepare it for ISL translation.

Responsibilities:

- Text normalization.
- Tokenization.
- Morphological processing.
- Context and concept identification.
- Synonym handling.
- Sentence segmentation.
- Translation-oriented linguistic processing.

Important: Malayalam grammatical particles, tense markers, auxiliaries and other linguistic elements must not be removed indiscriminately.

The NLP module should eventually produce a structured representation suitable for an ISL-aware translation layer.

## 7.3 ISL Dictionary and Translation Engine

**Purpose:** Connect interpreted concepts to appropriate ISL representations.

Responsibilities:

- Store sign concepts and metadata.
- Associate Malayalam expressions with validated ISL concepts.
- Support alternative expressions and contextual mappings.
- Retrieve appropriate sign sequences.
- Identify unavailable or ambiguous mappings.
- Maintain verification and version information.

The translation engine must eventually support sequences rather than assuming every Malayalam word has an independent sign equivalent.

## 7.4 Gesture Asset Management

**Purpose:** Store, retrieve and deliver sign representations.

Supported asset types:

- Reference sign videos.
- 3D avatar animation clips.
- GLB/glTF assets.
- Gesture metadata.
- Annotation and verification information.

Large media files should not be stored directly as database binary fields unless there is a specific reason to do so.

## 7.5 Camera and Hand Tracking

**Purpose:** Extract visual information from ISL signing.

Proposed workflow:

```text
Camera input
    ↓
Frame extraction
    ↓
Image preprocessing
    ↓
MediaPipe landmark extraction
    ↓
Landmark normalization
    ↓
Temporal sequence preparation
    ↓
Sign recognition model
```

Initial candidate feature representation:

- 21 landmarks per hand.
- Three coordinates per landmark.
- Two hands.
- 126 coordinate values per frame.
- Approximately 60 frames per sequence.

This is a starting representation to be tested, not a fixed final requirement.

Further development may incorporate:

- Body pose landmarks.
- Facial expression information.
- Hand orientation.
- Motion information.
- Non-manual linguistic features.

## 7.6 Sign Recognition

The first machine-learning implementation will target isolated-sign recognition.

Proposed initial architecture:

```text
Landmark sequences
        ↓
Normalization
        ↓
Temporal feature extraction
        ↓
LSTM network
        ↓
Classification layer
        ↓
Predicted ISL concept
```

PyTorch will be used for model development.

Alternative architectures such as GRU, CNN-LSTM and transformer-based approaches can be evaluated after obtaining a reliable baseline.

## 7.7 Malayalam Speech Synthesis

**Purpose:** Convert recognized ISL concepts or translated Malayalam text into spoken Malayalam.

Expected workflow:

```text
Recognized ISL concepts
        ↓
ISL-to-Malayalam translation
        ↓
Malayalam text
        ↓
TTS engine
        ↓
Audio output
```

The system must distinguish concept recognition from complete sentence translation. Natural Malayalam output requires an appropriate language-generation and translation layer.

---

# 8. AI and Machine Learning Strategy

## 8.1 Model development approach

The project will develop its own ISL recognition model rather than depend entirely on a paid third-party sign-recognition API.

MediaPipe will be used for landmark extraction, while PyTorch will be used for training and evaluating the recognition model.

The initial objective is a reproducible isolated-sign recognition baseline.

## 8.2 Proposed model-development pipeline

1. Identify a small vocabulary of validated signs.
2. Define consistent recording and annotation guidelines.
3. Collect consent-based samples from multiple signers.
4. Extract hand and other relevant landmarks.
5. Normalize landmark coordinates.
6. Prepare fixed-length or appropriately padded sequences.
7. Split data into training, validation and test sets by signer.
8. Train an initial LSTM model.
9. Evaluate classification performance.
10. Analyze errors and improve the dataset or model.
11. Integrate the model into the backend.
12. Evaluate inference latency and deployment requirements.

## 8.3 Candidate model progression

| Stage | Model | Objective |
|---|---|---|
| 1 | LSTM | Establish baseline |
| 2 | GRU | Compare temporal modelling |
| 3 | CNN-LSTM | Explore spatial and temporal features |
| 4 | Transformer-based model | Investigate more complex sequences |
| 5 | On-device model | Explore mobile deployment |

A more complex architecture is not automatically better. Model selection should be based on evaluation results.

## 8.4 Training considerations

- Avoid placing samples from the same signer in both training and test sets.
- Maintain class balance where feasible.
- Record signer and recording-session metadata.
- Account for differences in speed, orientation and signing style.
- Track precision, recall and F1-score in addition to accuracy.
- Maintain a confusion matrix.
- Measure inference latency.
- Evaluate performance on previously unseen signers.

Because the development laptop has limited resources, GPU-backed cloud environments can be used for computationally intensive training.

---

# 9. ISL Dictionary and Gesture Asset Management

The dictionary is one of the most important components of SignSpeak.

## 9.1 Dictionary design

A sign entry should contain:

| Field | Description |
|---|---|
| Sign ID | Unique identifier |
| Concept | ISL concept or meaning |
| Malayalam text | Associated Malayalam expression |
| English gloss | Reference gloss |
| Category | Concept category |
| Verification status | Whether the entry has been reviewed |
| Metadata | Additional linguistic information |

Future fields may include:

- Alternative expressions.
- Context.
- Grammatical role.
- Signer variation.
- Source and licensing information.
- Non-manual features.
- Related sign sequences.

## 9.2 Gesture asset types

| Asset | Purpose |
|---|---|
| Reference video | Human-performed sign reference |
| ML sample | Recorded data used for recognition |
| GLB animation | Animated 3D representation |
| Annotation | Linguistic and technical description |

These asset types are not interchangeable. A reference video is not automatically a training sample, and a training sample is not automatically a validated animation.

## 9.3 Proposed asset publishing workflow

```mermaid
flowchart TD
    A[New sign proposal]
    B[Create sign metadata]
    C[Collect reference material]
    D[ISL review and validation]
    E[Create video or 3D animation]
    F[Technical validation]
    G[Upload asset]
    H[Register asset metadata]
    I[Publish approved version]
    J[Mobile application downloads asset]

    A --> B --> C --> D --> E --> F --> G --> H --> I --> J
```

Unreviewed user submissions must not automatically become verified dictionary entries.

## 9.4 Versioning

Each asset should have:

- Unique asset identifier.
- Associated sign identifier.
- Asset type.
- File format.
- Version.
- File checksum.
- Storage location.
- Verification status.
- Creation and update timestamps.

This allows mobile clients to identify outdated assets and download updated versions.

---

# 10. Database Architecture

## 10.1 Current implementation

The backend currently uses PostgreSQL with SQLAlchemy and Alembic.

The initial `signs` table is implemented.

Current columns:

| Column | Type | Purpose |
|---|---|---|
| id | Integer | Primary key |
| concept | VARCHAR(150) | Sign concept |
| malayalam_text | VARCHAR(255) | Malayalam expression |
| english_gloss | VARCHAR(150) | English reference gloss |
| video_path | TEXT | Optional reference video location |
| category | VARCHAR(100) | Sign category |
| is_verified | BOOLEAN | Verification status |
| created_at | TIMESTAMPTZ | Creation timestamp |

## 10.2 Proposed future tables

These tables represent the intended data model and are not yet implemented.

### `gesture_assets`

Stores references to videos, GLB files and other gesture assets.

Suggested fields:

- id
- sign_id
- asset_type
- file_path
- file_format
- version
- checksum
- is_verified
- created_at
- updated_at

### `gesture_annotations`

Stores additional linguistic and technical information.

Suggested fields:

- id
- sign_id
- annotation_type
- annotation_data
- source
- reviewer
- created_at

### `gesture_sequences`

Represents a sequence of signs for a translated expression.

Suggested fields:

- id
- name
- description
- language_context
- is_verified
- created_at

### `gesture_sequence_items`

Stores ordered items belonging to a gesture sequence.

Suggested fields:

- id
- sequence_id
- sign_id
- sequence_order
- timing_metadata

Relationships and constraints must be finalized before implementation.

## 10.3 Database management principles

- Alembic is the authoritative schema migration mechanism.
- Every schema change must have a migration.
- Database credentials must remain outside source control.
- Production data must not be casually modified through development scripts.
- Use appropriate foreign keys, indexes and constraints.
- Maintain backups before important schema changes.

---

# 11. API Architecture

The backend exposes REST APIs using FastAPI.

## 11.1 Current API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/api/v1/health` | API health check |
| GET | `/api/v1/health/db` | Database connectivity check |
| POST | `/api/v1/signs` | Create a sign |
| GET | `/api/v1/signs` | Retrieve signs |
| GET | `/api/v1/signs/{sign_id}` | Retrieve a specific sign |
| PUT/PATCH | `/api/v1/signs/{sign_id}` | Update a sign |
| DELETE | `/api/v1/signs/{sign_id}` | Delete a sign |

The exact supported update methods should be checked against the current router implementation.

## 11.2 Planned API groups

| API group | Intended responsibility |
|---|---|
| `/api/v1/speech` | Speech processing |
| `/api/v1/translation` | Translation workflows |
| `/api/v1/signs` | Sign dictionary |
| `/api/v1/gestures` | Gesture asset retrieval |
| `/api/v1/recognition` | Sign recognition |
| `/api/v1/assets` | Asset metadata and downloads |

These are planned API groups, not claims of existing endpoints.

## 11.3 API design guidelines

- Use versioned routes.
- Validate request and response schemas.
- Return meaningful HTTP status codes.
- Handle database sessions through dependencies.
- Keep business logic outside route handlers where appropriate.
- Add authentication and authorization before exposing administrative operations.
- Document endpoints through OpenAPI.
- Write automated tests for success and failure cases.

---

# 12. Mobile Application Architecture

The mobile application will use React Native, Expo and TypeScript.

## 12.1 Main application features

- Home screen.
- Malayalam speech-to-sign interface.
- Sign-to-Malayalam speech interface.
- Microphone access.
- Camera access.
- Translation output.
- Sign video or 3D avatar playback.
- Dictionary browsing.
- Downloaded asset management.
- Offline access to supported features.

## 12.2 Suggested mobile module structure

```text
src/
├── components/
├── screens/
├── navigation/
├── services/
│   ├── api/
│   ├── speech/
│   ├── camera/
│   └── translation/
├── features/
│   ├── speech-to-sign/
│   ├── sign-to-speech/
│   ├── dictionary/
│   └── offline/
├── storage/
├── hooks/
├── types/
├── utils/
└── assets/
```

The final structure may evolve as the mobile application grows.

## 12.3 3D rendering compatibility

Expo Go does not automatically support every native graphics library or rendering integration.

Before committing to a particular 3D rendering solution, validate:

- React Native compatibility.
- Expo compatibility.
- Android support.
- GLB/glTF support.
- Skeletal animation support.
- Performance on lower-end devices.
- Whether an Expo development build is required.

A simple video-based implementation can serve as an early playback solution while the 3D renderer is evaluated.

---

# 13. 3D Avatar and Animation System

## 13.1 Objective

Develop a reusable 3D avatar capable of representing validated ISL signs through animation.

Blender will be used for modelling, rigging and animation.

The assets will be exported in GLB/glTF format.

## 13.2 Avatar requirements

The avatar should support:

- Body movement.
- Shoulder and arm articulation.
- Elbow and wrist movement.
- Hand and finger articulation.
- Appropriate facial controls where required.
- Animation transitions.
- Consistent scale and orientation.

ISL communication may involve more than hand movement. Facial expression and body movement can carry linguistic information and should be considered in the animation design.

## 13.3 Recommended asset strategy

**Long-term approach: One shared avatar with multiple compatible animation clips.**

Advantages:

- Avoids duplicating avatar geometry.
- Reduces repeated asset downloads.
- Makes animation updates easier.
- Supports a scalable sign library.

For an early prototype, separate GLB files containing both avatar and animation may be easier to create. However, this approach duplicates geometry and should not automatically become the final architecture.

## 13.4 Animation workflow

```text
ISL reference
    ↓
Linguistic validation
    ↓
Avatar rigging
    ↓
Gesture animation
    ↓
Blender review
    ↓
GLB export
    ↓
Technical validation
    ↓
Mobile playback testing
```

Every animation must be reviewed for linguistic correctness, not merely visual similarity.

---

# 14. Offline Functionality

Offline support is a major design objective.

The application should retain access to previously downloaded sign metadata and gesture assets when an internet connection is unavailable.

## 14.1 Storage strategy

| Data | Storage |
|---|---|
| Persistent server data | PostgreSQL |
| Local sign metadata | SQLite |
| Downloaded videos | Device filesystem |
| Downloaded GLB assets | Device filesystem |
| Asset version information | SQLite |
| Temporary processing data | Application cache |
| Local ML models | Device filesystem, when supported |

## 14.2 Offline workflow

```text
User requests a sign
        ↓
Check local metadata
        ↓
Check local asset availability
        ↓
Asset available?
   /          \
 Yes           No
  ↓             ↓
Play locally   Check network
                ↓
           Download asset
                ↓
           Validate version
                ↓
           Store locally
                ↓
           Play asset
```

## 14.3 Future offline AI capabilities

Potential improvements:

- On-device sign recognition.
- Locally executable Malayalam ASR.
- Locally executable Malayalam TTS.
- Cached translation mappings.
- Downloadable vocabulary packs.

Possible model deployment technologies include TensorFlow Lite or ONNX Runtime Mobile, depending on model compatibility, performance and React Native integration.

Offline availability must be tested independently for each feature. Cached assets do not automatically make speech recognition or translation available offline.

---

# 15. Dataset Strategy

## 15.1 Dataset sources

The dataset strategy will combine:

1. Investigation of existing publicly available ISL research datasets.
2. Evaluation of ISLRTC dictionary resources.
3. Consent-based recordings collected for SignSpeak.
4. Expert-reviewed annotations.
5. Additional samples from different signers and recording conditions.

## 15.2 Dataset validation

Before using an external dataset, verify:

- Whether it actually contains usable video or landmark samples.
- Whether labels are available.
- Whether annotations are reliable.
- Whether it represents ISL rather than ASL or another sign language.
- Whether its license permits research and model training.
- Whether redistribution is allowed.

A dictionary video collection is not automatically a machine-learning dataset.

## 15.3 Own dataset collection

Each recording should ideally capture:

- Sign identifier.
- Signer identifier.
- Recording session.
- Camera orientation.
- Lighting conditions.
- Recording quality.
- Annotation status.
- Consent and permitted usage.
- Relevant signing variations.

Collect multiple samples for each sign across multiple signers.

## 15.4 Data splitting

Use signer-independent splits wherever possible:

- Training set.
- Validation set.
- Test set.

The test set should include signers not represented in the training set.

This provides a more meaningful evaluation of generalization to new users.

---

# 16. Security, Privacy and Data Integrity

SignSpeak may process microphone and camera data. These are sensitive forms of user-generated content and must be handled carefully.

Guidelines:

- Request microphone and camera permissions only when necessary.
- Clearly communicate why recording is required.
- Obtain informed consent before collecting dataset recordings.
- Do not upload recordings unnecessarily.
- Define retention and deletion policies.
- Protect API credentials and database passwords.
- Use HTTPS in deployed environments.
- Apply authentication and authorization to privileged endpoints.
- Validate uploaded file types and sizes.
- Verify asset checksums.
- Maintain audit information for changes to verified dictionary entries.
- Separate development and production environments.

---

# 17. Testing and Evaluation

Testing must cover the backend, mobile application, AI modules, translations and user experience.

## 17.1 Backend testing

- Unit tests.
- API integration tests.
- Database tests.
- Validation tests.
- Dependency lifecycle tests.
- Migration tests.
- Error-handling tests.

## 17.2 AI evaluation

| Metric | Purpose |
|---|---|
| Accuracy | Overall classification correctness |
| Precision | Reliability of positive predictions |
| Recall | Ability to identify actual signs |
| F1-score | Balance between precision and recall |
| Confusion matrix | Identify commonly confused signs |
| Inference latency | Measure prediction speed |
| Unseen-signer performance | Evaluate generalization |

## 17.3 Speech evaluation

- Word Error Rate (WER).
- Character Error Rate (CER).
- Recognition latency.
- Accent robustness.
- Noise robustness.
- Malayalam speech naturalness.
- User comprehension.

## 17.4 Translation evaluation

- ISL concept correctness.
- Sequence correctness.
- Linguistic appropriateness.
- Context handling.
- Expert review.
- Comprehension testing with ISL users.

## 17.5 3D animation evaluation

- Handshape correctness.
- Movement correctness.
- Orientation correctness.
- Timing and transitions.
- Facial and body expression.
- Comprehensibility to ISL users.

## 17.6 Mobile application evaluation

- Startup time.
- API response time.
- Camera processing performance.
- Animation frame rate.
- Battery usage.
- Memory consumption.
- Offline functionality.
- Device compatibility.

No model accuracy or translation-quality claim should be published until it is supported by measured results and a documented evaluation methodology.

---

# 18. Development Roadmap

The project will be developed in ten major phases. Each phase contains multiple engineering checkpoints, and the sequence may be adjusted based on integration dependencies.

## Phase 1 — Foundation and Architecture

**Objective:** Establish the project structure and development environment.

- [x] Initialize project repository.
- [x] Initialize Expo mobile application.
- [x] Establish FastAPI backend.
- [x] Configure PostgreSQL.
- [x] Configure SQLAlchemy.
- [x] Implement initial sign CRUD APIs.
- [x] Add backend automated tests.
- [x] Configure Alembic.
- [x] Create and verify baseline migration.
- [x] Test migration against a fresh database.
- [ ] Review and finalize database initialization workflow.
- [ ] Establish API and module conventions.

## Phase 2 — ISL Dictionary and Data Architecture

**Objective:** Establish the foundation for sign metadata and gesture assets.

- [ ] Finalize sign metadata schema.
- [ ] Design gesture asset schema.
- [ ] Design annotation and verification workflow.
- [ ] Design gesture sequence representation.
- [ ] Establish asset storage conventions.
- [ ] Define asset versioning.
- [ ] Establish initial ISL vocabulary.
- [ ] Validate initial signs with reliable sources and qualified reviewers.

## Phase 3 — Malayalam Speech Processing

**Objective:** Implement Malayalam speech input and output.

- [ ] Evaluate Malayalam ASR options.
- [ ] Select an initial ASR implementation.
- [ ] Implement microphone audio capture.
- [ ] Integrate speech recognition.
- [ ] Normalize recognized Malayalam text.
- [ ] Evaluate Malayalam NLP libraries.
- [ ] Implement initial text-processing pipeline.
- [ ] Evaluate Malayalam TTS options.
- [ ] Integrate speech synthesis.
- [ ] Measure speech-processing performance.

## Phase 4 — ISL Linguistic Mapping

**Objective:** Establish reliable translation between Malayalam expressions and ISL concepts.

- [ ] Define concept representation.
- [ ] Define Malayalam-to-ISL mapping rules.
- [ ] Define ISL-to-Malayalam mapping rules.
- [ ] Implement contextual mapping.
- [ ] Implement sign sequence generation.
- [ ] Handle ambiguous or unavailable concepts.
- [ ] Validate translation output with ISL reviewers.
- [ ] Document linguistic limitations.

## Phase 5 — 3D Avatar and Gesture Library

**Objective:** Build a reusable visual sign representation system.

- [ ] Select or create a suitable avatar.
- [ ] Complete body and hand rigging.
- [ ] Define animation naming conventions.
- [ ] Create initial gesture animations.
- [ ] Export GLB assets.
- [ ] Validate GLB compatibility.
- [ ] Evaluate mobile rendering options.
- [ ] Implement initial playback.
- [ ] Validate animations with ISL reviewers.

## Phase 6 — Camera and Hand Tracking

**Objective:** Extract signing-related visual information.

- [ ] Implement camera capture.
- [ ] Integrate OpenCV where required.
- [ ] Integrate MediaPipe.
- [ ] Extract hand landmarks.
- [ ] Handle one-hand and two-hand cases.
- [ ] Normalize coordinates.
- [ ] Implement frame sampling.
- [ ] Prepare temporal sequences.
- [ ] Evaluate landmark quality under different conditions.

## Phase 7 — Machine Learning and Sign Recognition

**Objective:** Develop the initial isolated-sign recognition model.

- [ ] Finalize initial vocabulary.
- [ ] Establish recording and annotation guidelines.
- [ ] Collect consent-based samples.
- [ ] Prepare landmark datasets.
- [ ] Implement data preprocessing.
- [ ] Create signer-independent data splits.
- [ ] Train baseline LSTM.
- [ ] Evaluate classification performance.
- [ ] Analyze confusion matrix.
- [ ] Improve model and dataset.
- [ ] Evaluate inference latency.
- [ ] Integrate model inference with backend.

## Phase 8 — Bidirectional Integration

**Objective:** Connect all core modules into working translation workflows.

- [ ] Integrate Malayalam speech-to-text.
- [ ] Integrate Malayalam NLP.
- [ ] Integrate ISL concept mapping.
- [ ] Integrate gesture asset retrieval.
- [ ] Integrate avatar/video playback.
- [ ] Integrate camera and landmark processing.
- [ ] Integrate sign recognition.
- [ ] Integrate ISL-to-Malayalam translation.
- [ ] Integrate Malayalam TTS.
- [ ] Test both translation directions end-to-end.

## Phase 9 — Offline Support and Optimization

**Objective:** Improve accessibility and performance under limited connectivity.

- [ ] Implement SQLite metadata caching.
- [ ] Implement gesture asset downloads.
- [ ] Implement asset version checking.
- [ ] Implement cache integrity verification.
- [ ] Implement offline dictionary access.
- [ ] Evaluate on-device inference.
- [ ] Evaluate offline speech processing.
- [ ] Optimize rendering and memory usage.
- [ ] Test low-connectivity scenarios.

## Phase 10 — Testing, Validation and Deployment

**Objective:** Validate the complete system and prepare a stable release.

- [ ] Complete backend test coverage.
- [ ] Complete mobile integration tests.
- [ ] Evaluate speech recognition.
- [ ] Evaluate sign recognition.
- [ ] Conduct ISL translation review.
- [ ] Conduct usability testing with intended users.
- [ ] Fix critical defects.
- [ ] Conduct performance testing.
- [ ] Prepare deployment configuration.
- [ ] Prepare documentation.
- [ ] Prepare project demonstration.
- [ ] Prepare final evaluation report.

### Roadmap status

The checklist records intended work and known completed foundation tasks. A checked item indicates work completed at the current development stage; it does not imply that the entire phase is finished.

---

# 19. Team Responsibilities

The project team consists of four members.

Suggested responsibility distribution:

| Responsibility | Main focus |
|---|---|
| Integration lead | Architecture, frontend, integration, code review and coordination |
| Backend development | API development, database and asset management |
| AI/ML development | Dataset preparation, landmark extraction and model training |
| Mobile/visual development | Mobile features, 3D assets and application integration |

Responsibilities may overlap depending on team availability and technical requirements.

### Integration policy

- Every feature should have a defined interface.
- Avoid directly modifying another module without coordination.
- Use Git branches for independent work.
- Review changes before merging.
- Test integration after meaningful changes.
- Keep the main branch in a runnable state.

---

# 20. Repository Structure

Proposed long-term repository structure:

```text
SignSpeak/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── database/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── migrations/
│   ├── tests/
│   ├── alembic.ini
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
│
├── mobile/
│   ├── src/
│   │   ├── components/
│   │   ├── screens/
│   │   ├── features/
│   │   ├── navigation/
│   │   ├── services/
│   │   ├── storage/
│   │   ├── hooks/
│   │   └── utils/
│   ├── assets/
│   └── README.md
│
├── ai/
│   ├── datasets/
│   ├── preprocessing/
│   ├── landmark_extraction/
│   ├── training/
│   ├── models/
│   ├── evaluation/
│   └── README.md
│
├── assets/
│   ├── reference_videos/
│   ├── avatar/
│   ├── animations/
│   └── documentation/
│
├── docs/
│   ├── architecture/
│   ├── database/
│   ├── api/
│   ├── dataset/
│   ├── testing/
│   └── decisions/
│
├── .gitignore
└── README.md
```

This is the intended long-term structure. Directories should be introduced when the corresponding modules are ready rather than creating unnecessary empty folders.

---

# 21. Development Environment Setup

## 21.1 Prerequisites

- Git.
- Python 3.11.
- PostgreSQL.
- Node.js and npm.
- Expo tooling.
- Android Studio or a compatible Android device.
- VS Code or another suitable editor.

## 21.2 Backend setup

From the repository root:

```powershell
cd backend
```

Create and activate a virtual environment:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Create a local `.env` file using `.env.example` as a reference.

Configure the required database variables:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=signspeak
DB_USER=signspeak_app
DB_PASSWORD=your_local_password
```

Run database migrations:

```powershell
alembic upgrade head
```

Start the backend:

```powershell
uvicorn app.main:app --reload
```

Backend documentation:

```text
http://127.0.0.1:8000/docs
```

Health endpoints:

```text
http://127.0.0.1:8000/api/v1/health
http://127.0.0.1:8000/api/v1/health/db
```

Run tests:

```powershell
python -m pytest -v
```

Check migration consistency:

```powershell
alembic check
```

## 21.3 Mobile setup

From the repository root:

```powershell
cd mobile
```

Install dependencies:

```powershell
npm install
```

Start Expo:

```powershell
npx expo start
```

Use an Android device or emulator for testing.

Native modules requiring additional platform support may require an Expo development build rather than Expo Go.

## 21.4 Environment security

Never commit:

- `.env` files.
- Database passwords.
- API keys.
- Private credentials.
- User recordings without appropriate authorization.
- Private datasets.

Only commit example configuration files with placeholder values.

---

# 22. Development Guidelines

## 22.1 Git workflow

Use meaningful commit messages:

```text
feat(backend): add gesture asset API
fix(mobile): resolve camera permission issue
test(backend): add gesture metadata tests
docs: update architecture documentation
refactor(ai): improve landmark preprocessing
```

Suggested workflow:

```text
main
 ├── feature/backend-...
 ├── feature/mobile-...
 ├── feature/ai-...
 └── fix/...
```

Merge reviewed and tested changes into `main`.

## 22.2 Code quality

- Keep modules focused.
- Avoid duplicated business logic.
- Use type hints in Python.
- Use TypeScript types for application data.
- Validate external input.
- Add tests for new functionality.
- Use environment-based configuration.
- Document non-obvious architectural decisions.
- Keep dependencies controlled and updated deliberately.

## 22.3 Development checkpoints

Each engineering task should document:

1. Objective.
2. Current implementation state.
3. Files affected.
4. Design decisions.
5. Implementation.
6. Testing procedure.
7. Expected output.
8. Known limitations.
9. Git commit, where applicable.

## 22.4 Architectural decision records

Important decisions should be recorded under:

```text
docs/decisions/
```

Examples:

- Why FastAPI was selected.
- Why PostgreSQL is used.
- Why MediaPipe landmarks are used.
- Why isolated-sign recognition is the initial ML target.
- Why a shared avatar is preferred.
- Why certain offline capabilities are deferred.

---

# 23. Known Challenges and Risks

| Challenge | Potential impact | Mitigation |
|---|---|---|
| Limited ISL datasets | Poor model generalization | Collect consent-based multi-signer samples |
| ISL linguistic complexity | Incorrect translation | Expert review and sequence-based translation |
| Malayalam ASR limitations | Incorrect input text | Evaluate multiple engines and accents |
| Signer variation | Reduced recognition accuracy | Diverse dataset and signer-independent testing |
| Facial/body features | Incomplete sign interpretation | Expand beyond hand landmarks |
| 3D animation complexity | Incorrect sign representation | Validate animations with ISL users |
| Limited device resources | Slow processing | Optimize models and use cloud training |
| Network dependency | Reduced accessibility | Local caching and offline processing |
| Asset compatibility | Playback failures | Validate GLB and renderer compatibility |
| Data privacy | Unauthorized recording use | Consent, access control and retention policies |

---

# 24. Future Enhancements

After the initial prototype is validated, potential improvements include:

- Continuous ISL sentence recognition.
- More advanced ISL grammar modelling.
- Facial expression and non-manual feature recognition.
- Improved two-way contextual translation.
- Larger validated ISL vocabulary.
- More natural 3D avatar animations.
- On-device AI inference.
- Fully offline speech processing where feasible.
- Multiple Indian regional-language support.
- User-specific accessibility settings.
- Improved low-end device performance.
- Cloud synchronization of approved dictionary updates.
- Additional sign-language support, subject to separate linguistic and dataset validation.

These are future possibilities, not current feature claims.

---

# 25. References and Resources

The following resources should be investigated and used with appropriate licensing and attribution.

| Resource | Relevance |
|---|---|
| [Indian Sign Language Research and Training Centre (ISLRTC)](https://islrtc.nic.in/) | ISL reference material and institutional resources |
| [MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/guide) | Landmark extraction and computer vision |
| [OpenCV](https://opencv.org/) | Image and video processing |
| [PyTorch](https://pytorch.org/) | Machine-learning development |
| [FastAPI](https://fastapi.tiangolo.com/) | Backend API framework |
| [SQLAlchemy](https://www.sqlalchemy.org/) | Database ORM |
| [Alembic](https://alembic.sqlalchemy.org/) | Database migrations |
| [PostgreSQL](https://www.postgresql.org/) | Relational database |
| [React Native](https://reactnative.dev/) | Mobile application development |
| [Expo](https://docs.expo.dev/) | React Native development platform |
| [Blender](https://www.blender.org/) | 3D modelling and animation |
| [Khronos glTF](https://www.khronos.org/gltf/) | GLB/glTF asset format |
| [AI4Bharat](https://ai4bharat.iitm.ac.in/) | Indian-language AI research and resources |

External datasets, models, dictionaries and media must be checked for licensing, permitted usage and suitability before integration.

---

# Project Development Status

**Current baseline — 26 December 2026**

The following describes the verified development foundation at the time this document was prepared.

| Component | Status |
|---|---|
| Git repository and main branch | Implemented |
| Expo mobile project | Initialized |
| FastAPI backend | Implemented |
| PostgreSQL connection | Implemented |
| SQLAlchemy integration | Implemented |
| Sign CRUD APIs | Implemented |
| Backend automated tests | Implemented |
| Alembic configuration | Implemented |
| Baseline database migration | Implemented and tested against a fresh database |
| Database health endpoint | Implemented |
| Malayalam ASR/TTS | Planned |
| Malayalam NLP | Planned |
| ISL translation engine | Planned |
| Gesture asset management | Planned |
| MediaPipe integration | Planned |
| ISL recognition model | Planned |
| Blender avatar and animations | Planned |
| Offline support | Planned |
| End-to-end translation | Planned |

**Important:** This status table should be updated as implementation progresses. Do not mark a module as complete until its implementation and relevant tests have been verified.

---

## Project Philosophy

SignSpeak is being developed with the following principles:

1. **Linguistic correctness over superficial translation:** ISL must be treated as a language, not a collection of hand gestures.
2. **Validation over assumptions:** AI predictions and animations must be evaluated rather than presented as automatically correct.
3. **Modular engineering:** Speech processing, translation, recognition, storage and presentation should remain independently maintainable.
4. **Accessibility first:** The system should account for real users, practical limitations and low-connectivity environments.
5. **Responsible data collection:** Dataset quality, consent, privacy and licensing are essential.
6. **Incremental development:** Each module should be implemented, tested and integrated before moving to more complex functionality.

---

**SignSpeak — Building a bridge between Malayalam speech and Indian Sign Language.**

*This document is the central technical blueprint for the project. Update it whenever the architecture, implementation status, API contracts, database schema or development roadmap changes.*