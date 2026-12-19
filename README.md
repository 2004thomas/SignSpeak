@'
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
'@ | Set-Content -Encoding UTF8 README.md