

# Mental Health AI – Python Desktop Application

## Overview

Mental Health AI is an independently developed Python-based desktop application that integrates a locally hosted Large Language Model (LLM) through Ollama to provide AI-powered mental health support and conversational interaction.

The project explores how artificial intelligence can be integrated into a desktop application to create an interactive user experience. It combines Python programming, prompt engineering, local AI model integration and SQLite database management.

**Development Disclaimer:** All programming, scripting and code implementation within this project were completed independently. No AI tools were used to generate, write or develop any of the application's source code. The LLM is exclusively used as part of the application's functionality.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main application development |
| Ollama | Local LLM execution and integration |
| Qwen 2.5 3B | Language model powering the AI |
| SQLite | Database management and data storage |
| Prompt Engineering | Structuring AI instructions and responses |

## Key Features & Implementation

- **AI Integration:** Connects a Python application to a locally hosted LLM using Ollama.
- **Prompt Engineering:** Uses structured prompts to guide the model's responses and improve conversational relevance.
- **Database Management:** Uses SQLite for storing and managing application data.
- **Desktop Application:** Provides an interactive application built with Python.
- **Local AI Execution:** Runs the language model locally, without requiring a cloud-based LLM API.
- **Independent Development:** All application scripts and source code were written independently without AI-generated code.

## Installation & Setup

Follow the instructions below to set up and run the project on your local machine.

### 1. Download the Project

1. Navigate to the GitHub repository.
2. Select the green **Code** button.
3. Select **Download ZIP**.
4. Extract the downloaded ZIP file to your preferred directory.

### 2. Install Ollama

The application requires Ollama to run the language model locally.

1. Visit the official Ollama website: https://ollama.com/
2. Download and install Ollama for your operating system.
3. Open a terminal or command prompt.
4. Run the following command:

```bash
ollama pull qwen2.5:3b
```

This downloads the Qwen 2.5 3B model required by the application.

### 3. Open the Project in an IDE

1. Open a suitable Python IDE, such as PyCharm or Visual Studio Code.
2. Open the extracted project directory.
3. Locate the **AI Project** folder.
4. Ensure that all Python scripts within the AI Project folder are loaded and accessible in your IDE.

### 4. Run the Application

Once Ollama is installed and the required model has been downloaded:

1. Make sure Ollama is running.
2. Locate the Python file named **`junk`** within the project.
3. Run this file through your IDE.

The application should initialise and connect to the locally running Ollama model.

## Requirements

Before running the application, ensure you have:

- Python installed.
- Ollama installed and running.
- The `qwen2.5:3b` model downloaded.
- A suitable Python IDE.
- All project scripts extracted and accessible.

## Project Purpose & Learning Outcomes

This project provided practical experience in software engineering and artificial intelligence, strengthening my understanding of:

- Integrating locally hosted LLMs into Python applications.
- Prompt engineering and AI-generated responses.
- Working with databases using SQLite.
- Structuring and developing a multi-script Python application.
- Connecting different software components to build a functional application.
- Independently designing, implementing and debugging software without AI-generated code.

It also provided an opportunity to explore the practical applications of AI in mental health support and the challenges involved in developing AI-powered applications.

---

**Disclaimer:** This application is an educational software project and is not intended to replace professional mental health advice, diagnosis or treatment.
