# English Map Bot 🤖 🗺️

A sophisticated, live Telegram bot designed to provide a comprehensive roadmap for English language learners. This project integrates modern AI tools with structured learning paths to help users master vocabulary and grammar.

## 🚀 Live Demo
Find the bot on Telegram: [@EnglishMapBot](https://t.me/Englishmapbot)

## 🛠 Features & Capabilities
The bot provides an interactive suite of tools for academic and casual learners:

## Model Transition:
* **Phase 1 (Prototyping):** Initially utilized ChatGPT to scaffold the basic bot structure and command handlers.
* **Phase 2 (Optimization):** Shifted to Gemini (Gemini 3 Flash/Pro) for deep logic refinement. Gemini’s specialized performance in programming tasks allowed for better handling of the complex Aiogram 3.0 syntax and more accurate API integrations.

* **AI Grammar Checker:** Powered by **Gemini AI** to analyze and provide feedback on text structures.
* **Vocabulary Management:** Users can save, practice, delete, and share personalized word lists.
* **Level Assessment:** A `/test` command to help users determine their current English proficiency.
* **Daily Engagement:** Daily `/quiz` tasks to maintain learning consistency.
* **User Profiles:** Tracks stats and levels through an integrated **SQLite** database.

## 🧰 Technical Stack
* **Framework:** `Aiogram 3.0` (Asynchronous Python framework).
* **AI Engine:** `Google Gemini API` for text analysis.
* **Database:** `SQLite` for local persistent storage of user profiles and vocabulary.
* **Deployment:** Hosted on **Amvera Cloud** for 24/7 availability.

## 🏗 Development Workflow (AI-Assisted Architecture)
This project was built using a **Human-in-the-loop AI development model**. 
* **Logic Design:** I acted as the Lead Architect, designing the interaction flows and database schemas.
* **Prompt Engineering:** Developed high-precision prompts to generate core logic. 
* **Debugging & Refining:** As the AI often missed crucial project-specific context, I was responsible for manually refining the code, fixing integration bugs, and ensuring the asynchronous logic of Aiogram 3.0 functioned correctly on the server.

## 📋 Available Commands
| Command | Action |
| :--- | :--- |
| `/start` | Restart the bot |
| `/profile` | View your stats and level |
| `/grammar` | AI Grammar Checker ✍️ |
| `/vocab` | Create and practice vocabulary lists |
| `/test` | Check your English level |
| `/help` | Detailed instruction menu |


**Note:** Please be aware that the current codebase for English Map Bot contains some unfinished sections. This is because my studies began during development, which prevented me from finalizing everything. Additionally, please keep in mind that this project was developed entirely using AI-generated code.
