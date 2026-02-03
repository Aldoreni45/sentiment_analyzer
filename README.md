# 💬 Sentiment Analyzer

A powerful AI-powered sentiment analysis application built with Streamlit and Groq's LLaMA3 model. This project provides real-time sentiment analysis through an intuitive chat interface.

## 🚀 Features

- **AI-Powered Analysis**: Uses Groq's LLaMA3 model for accurate sentiment detection
- **Real-time Chat Interface**: Interactive web-based chat UI
- **Structured Results**: Get sentiment classification (Positive/Neutral/Negative) with confidence scores
- **Modern UI**: Clean, responsive design with Streamlit
- **JSON API Responses**: Reliable structured output format

## 📋 Prerequisites

- Python 3.11 or higher
- Groq API key (get one at [https://console.groq.com/](https://console.groq.com/))

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Aldoreni45/sentiment_analyzer.git
cd sentiment_analyzer
```

### 2. Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\Activate
# macOS/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install streamlit groq python-dotenv textblob
```

### 4. Set Up Environment Variables
Create a `.env` file in the project root:
```env
GROQ_API_KEY=your_groq_api_key_here
```

## 🏃‍♂️ Running the Project

### Method 1: Web Interface (Recommended)
```bash
streamlit run main.py
```
The app will open in your browser at `http://localhost:8501`

### Method 2: Direct Python Execution
```bash
python main.py
```

## 📖 Usage

1. **Launch the application** using one of the methods above
2. **Enter your message** in the chat input field
3. **Get instant sentiment analysis** with:
   - Sentiment classification (Positive/Neutral/Negative)
   - Confidence score (0-100%)
   - Detailed analysis results

## 🏗️ Project Structure

```
sentiment_analyzer/
├── main.py              # Main application file
├── .env                 # Environment variables (API keys)
├── .gitignore          # Git ignore file
├── pyproject.toml      # Project dependencies
├── README.md           # This file
└── .venv/              # Virtual environment (don't commit)
```

## 🔧 Configuration

### API Keys
- Add your Groq API key to the `.env` file
- Get your API key from [Groq Console](https://console.groq.com/)

### Model Configuration
The app uses `llama-3.1-8b-instant` model by default for fast and accurate sentiment analysis.

## 📊 How It Works

1. **Input Processing**: User enters text through the chat interface
2. **API Call**: Text is sent to Groq's LLaMA3 model with structured prompts
3. **Sentiment Analysis**: Model analyzes text and returns JSON response
4. **Result Display**: App formats and displays the sentiment analysis results

## 🐛 Troubleshooting

### Common Issues

**"No pyvenv.cfg file" Error**
```bash
# Make sure you're in the correct directory and virtual environment is activated
.venv\Scripts\Activate
```

**Missing Dependencies**
```bash
# Install all required packages
pip install streamlit groq python-dotenv textblob
```

**API Key Issues**
- Ensure your `.env` file is in the project root
- Verify your Groq API key is valid and active
- Check that the API key has sufficient credits

**Port Already in Use**
```bash
# Run on a different port
streamlit run main.py --server.port 8502
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) - For the amazing web app framework
- [Groq](https://groq.com/) - For providing fast AI inference
- [LLaMA3](https://ai.meta.com/llama/) - For the powerful language model

## 📞 Support

If you encounter any issues or have questions, please:
1. Check the troubleshooting section above
2. Open an issue on GitHub
3. Contact the project maintainer

---

**Happy Sentiment Analyzing! 🎉**