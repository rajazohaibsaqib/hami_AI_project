# HamiAI - Voice Clinical Assistant

[![Django](https://img.shields.io/badge/Django-5.2.6-green.svg)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

HamiAI is an innovative AI-powered virtual clinical assistant built with Django. It enables healthcare professionals and patients to conduct structured medical interviews through voice interactions, supporting both English and Urdu languages. The application leverages advanced AI to ask relevant clinical questions, generate comprehensive SOAP notes, and provide treatment recommendations.

## 🌟 Features

- **Voice-Powered Conversations**: Utilize Web Speech API for seamless voice input and output
- **AI-Driven Interviews**: Intelligent questioning system that adapts to patient responses
- **Multi-Language Support**: Full support for English and Urdu languages
- **Clinical Report Generation**: Automated creation of structured medical reports including:
  - Clinical Summary
  - SOAP Notes (Subjective, Objective, Assessment, Plan)
  - After Visit Summary
  - Treatment Recommendations with medication suggestions and diet plans
- **Professional Medical Language**: Maintains appropriate clinical terminology throughout interactions
- **Real-time Interaction**: Immediate AI responses with voice synthesis
- **User-Friendly Interface**: Clean, intuitive web interface with responsive design

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- A modern web browser with Web Speech API support

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/hami_ai_project.git
   cd hami_ai_project
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   # On Windows
   .venv\Scripts\activate
   # On macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Navigate to the Django project directory**
   ```bash
   cd hami_project
   ```

5. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open your browser and visit**
   ```
   http://127.0.0.1:8000/
   ```

## 📖 Usage

1. **Select Language**: Choose between English or Urdu from the dropdown menu
2. **Start Conversation**: Click "Start Recording" to begin voice input
3. **Speak Clearly**: Describe your symptoms or respond to the AI doctor's questions
4. **Interactive Dialogue**: The AI will ask relevant follow-up questions one at a time
5. **Generate Report**: Click "Generate Report" to create a comprehensive clinical summary
6. **Review Results**: View structured SOAP notes, treatment recommendations, and summaries

## 🏗️ Architecture

- **Backend**: Django 5.2.6 web framework
- **AI Integration**: OpenRouter API with GPT-3.5-turbo model
- **Voice Processing**: Web Speech API for recognition and synthesis
- **Database**: SQLite (development) / PostgreSQL (production recommended)
- **Frontend**: HTML5, CSS3, JavaScript (vanilla)

## 🔧 Configuration

### API Key Setup

The application uses OpenRouter API for AI interactions. Update the API key in `hami/views.py`:

```python
OPENROUTER_API_KEY = 'your-openrouter-api-key-here'
```

### Language Settings

Currently supports:
- English (`en-US`)
- Urdu (`ur-PK`)

Additional languages can be added by extending the language selector and updating the AI prompts.

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📋 Future Enhancements

- [ ] User session management for multi-patient support
- [ ] Database integration for conversation history
- [ ] Advanced AI models for more accurate diagnoses
- [ ] Integration with electronic health records (EHR)
- [ ] Mobile application development
- [ ] Additional language support

## ⚠️ Disclaimer

**This application is for educational and demonstration purposes only.** It is not intended to replace professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns. The AI-generated recommendations should not be considered as medical advice.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Django Framework for the robust web backend
- OpenRouter for AI API services
- Web Speech API for voice capabilities
- Medical professionals for guidance on clinical workflows

## 📞 Support

For questions or support, please open an issue on GitHub or contact the development team.

---

**Made with ❤️ for better healthcare accessibility**</content>
<parameter name="filePath">c:\Users\works\Desktop\zip\hami_ai_project\README.md