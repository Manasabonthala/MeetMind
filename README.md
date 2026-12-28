
# 🧠 MeetMind
### AI-Powered Meeting Intelligence & Action Tracker

<p align="center">
  <b>Turn meeting conversations into actionable tasks.</b>
  <br>
  Extract tasks, assign ownership, identify deadlines, and organize priorities using Generative AI.
</p>

<p align="center">
  ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
  ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge)
  ![Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
  ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
</p>

---

## 📌 Project Overview

MeetMind is an AI-powered meeting intelligence application that transforms unstructured meeting notes into structured and organized action items.

Instead of manually reviewing meeting discussions, users can paste meeting notes into MeetMind and receive a structured summary containing:

- Tasks and action items
- Responsible owners
- Deadlines
- Priority levels

The application uses Google Gemini through LangChain to process meeting notes and extract meaningful information in a structured format.

## ✨ Key Features

- 🤖 **AI-Powered Extraction:** Extracts actionable tasks from natural-language meeting notes.
- 👤 **Owner Identification:** Identifies the person responsible for each task.
- 📅 **Deadline Detection:** Extracts deadlines when mentioned.
- 🚦 **Priority Classification:** Organizes tasks into High, Medium, and Low priorities.
- 📊 **Interactive Dashboard:** Displays total tasks and priority-wise task counts.
- 🎨 **Priority Highlighting:** Uses colour indicators to distinguish priority levels.
- 📥 **CSV Export:** Allows users to download extracted action items.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini | AI-powered meeting note processing |
| LangChain | LLM orchestration and processing pipeline |
| Pydantic | Structured output validation |
| Streamlit | Interactive web application |
| Pandas | Tabular data handling and CSV export |

## ⚙️ How It Works

1. User enters meeting notes or a transcript.
2. LangChain sends the input to Google Gemini using a structured prompt.
3. The AI identifies tasks, owners, deadlines, and priorities.
4. Pydantic validates the structured response.
5. The application displays the extracted tasks.
6. Users can view priority summaries and download the results as CSV.

## 🏗️ Application Architecture

```text
       Meeting Notes
             |
             v
       Streamlit UI
             |
             v
      LangChain Pipeline
             |
             v
       Google Gemini
             |
             v
    Structured Extraction
             |
             v
     Pydantic Validation
             |
             v
      Action Items JSON
             |
       +-----+------+
       |            |
       v            v
   Dashboard    CSV Export
```

## 📋 Sample Input

```text
John will complete the dashboard by Friday.
Sarah will review the project data.
Rahul will submit the final report by Monday.
Priya will prepare the presentation.
```

## 📤 Sample Output

```json
{
  "actions": [
    {
      "task": "Complete the dashboard",
      "owner": "John",
      "deadline": "Friday",
      "priority": "High"
    },
    {
      "task": "Review the project data",
      "owner": "Sarah",
      "deadline": "not_available",
      "priority": "Medium"
    }
  ]
}
```

*Illustrative output. Actual results depend on the meeting notes.*

## 🧠 Priority Logic

MeetMind uses a project-defined priority heuristic:

- **High:** Tasks with an explicitly mentioned deadline.
- **Medium:** Tasks without a specified deadline.
- **Low:** Tasks explicitly described as low priority.

Missing owners or deadlines are represented as `not_available` rather than inventing information.

## 📂 Project Structure

```text
MeetMind/
│
├── app.py
├── meetmind.py
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

**Note:** `.env` contains the API key and must remain private. It is excluded from GitHub through `.gitignore`.

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Manasabonthala/MeetMind.git
```

### 2. Navigate to the project directory

```bash
cd MeetMind
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project directory:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Google Gemini API key.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| GOOGLE_API_KEY | Google Gemini API key |

Never commit your API key or `.env` file to GitHub.

## 🔮 Future Enhancements

- Meeting transcript file uploads
- Editable action items
- Task search and filtering
- Task status tracking
- PDF report generation
- Meeting history and storage
- Calendar integration

## 👩‍💻 Developer

**Bonthala Manasa**

Computer Science & Engineering Graduate | Aspiring AI/ML Engineer

Interested in Python, Generative AI, LLM applications, and building practical AI-powered solutions.

### 🔗 Connect

- GitHub: [Bonthala Manasa](https://github.com/Manasabonthala)
- Project Repository: [MeetMind](https://github.com/Manasabonthala/MeetMind)

---

<p align="center">
  <b>Built with Python, LangChain, Google Gemini & Streamlit ❤️</b>
</p>
