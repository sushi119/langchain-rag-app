# 🤖 AI-Powered Document Chatbot

An intelligent chatbot that can answer both general questions and questions about your uploaded documents. Simply chat naturally or upload PDF/TXT files to get document-specific answers!

## ✨ What This App Does

**🔀 Hybrid Intelligence:**
- **General Chat**: Ask anything - math, coding help, explanations, general knowledge
- **Document Q&A**: Upload documents and ask specific questions about their content
- **Smart Detection**: Automatically knows whether to use general knowledge or search your documents
- **Conversation Memory**: Remembers your chat history for natural follow-up questions

**📚 Document Features:**
- Upload PDF or TXT files
- Ask questions like "What does this document say about X?"
- Get answers with source citations
- Automatic text processing and indexing

**💬 Chat Features:**
- Natural conversation flow
- Follow-up questions work seamlessly
- Clear mode indicators (General vs Document search)
- One-click conversation reset

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation & Setup

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/langchain-rag-app.git
cd langchain-rag-app
```

2. **Set up your OpenAI API key:**
```bash
# Create .env file
echo "OPENAI_API_KEY=sk-your-actual-api-key-here" > .env
```

3. **Install and run:**
```bash
# Terminal 1 - Backend
./start_backend.sh

# Terminal 2 - Frontend  
cd frontend
npm install
npm start
```

4. **Open your browser:**
Visit `http://localhost:3000` and start chatting!

## 💡 How to Use

### General Questions (No Upload Required)
```
You: What is 2+2?
Bot: 2+2 equals 4. 💬 General

You: Explain machine learning
Bot: Machine learning is a subset of AI... 💬 General
```

### Document Questions (After Upload)
```
You: What does my document say about Python?
Bot: According to your document, Python is... 📚 RAG (3 sources)

You: Summarize this document
Bot: This document discusses... 📚 RAG (5 sources)
```

### Mixed Conversation
```
You: What is Python? (general)
Bot: Python is a programming language... 💬 General

You: What does my document say about Python? (document)
Bot: Your document mentions Python 3.10... 📚 RAG (2 sources)

You: Can you explain that more simply? (general)
Bot: Sure! Python 3.10 is... 💬 General
```

## 🎯 Key Features

### Smart Question Detection
- **General questions** → Uses ChatGPT's knowledge
- **Document questions** → Searches your uploaded files
- **Automatic switching** → No manual mode selection needed

### Document Processing
- Supports PDF and TXT files
- Automatic text chunking and indexing
- Vector-based similarity search
- Source citation and relevance scoring

### Conversation Intelligence
- Maintains chat history across questions
- Handles follow-up questions naturally
- Context-aware responses
- One-click conversation reset

## 📁 Project Structure

```
langchain-rag-app/
├── app.py                      # Backend server
├── rag_service.py             # AI processing logic
├── requirements.txt           # Python dependencies
├── .env                       # Your API key (create this)
├── start_backend.sh           # Easy backend startup
├── frontend/                  # React frontend
│   ├── src/
│   │   ├── App.js            # Main app component
│   │   └── components/       # Chat and upload components
│   └── package.json          # Frontend dependencies
└── README.md                  # This file
```

## 🔧 Configuration

### OpenAI API Key Setup
1. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create `.env` file in project root:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### Cost Considerations
- **General questions**: ~$0.002 per request
- **Document questions**: ~$0.005 per request (includes embedding costs)
- **Free tier**: $5 credit for new accounts (3 months)

## 🚨 Troubleshooting

### Common Issues

**"Insufficient quota" error:**
- Add credits to your OpenAI account
- Check your API key is correct

**"Failed to fetch" error:**
- Make sure backend is running on port 5001
- Check for port conflicts

**Documents not processing:**
- Ensure file is PDF or TXT format
- Check file size (under 10MB recommended)

### Getting Help
- Check browser console for errors
- Look at backend terminal for detailed error messages
- Ensure all dependencies are installed correctly

## 🎓 What You'll Learn

This project demonstrates modern AI application development:

- **Retrieval Augmented Generation (RAG)**: Combining document search with AI
- **Conversational AI**: Building chatbots with memory and context
- **Document Processing**: Automatic text extraction and indexing
- **Hybrid Intelligence**: Smart routing between general and document-specific knowledge
- **Vector Search**: Finding relevant information using embeddings
- **Real-time Chat**: Building responsive chat interfaces

## 🛠️ Technical Implementation

### Backend Architecture
- **Flask**: Lightweight web server for API endpoints
- **LangChain**: Framework for building AI applications
- **OpenAI API**: GPT-3.5-turbo for natural language processing
- **ChromaDB**: Vector database for document similarity search
- **Conversation Memory**: Maintains chat context across interactions

### Frontend Features
- **React**: Modern UI framework with component-based architecture
- **Real-time Chat**: Instant message exchange with typing indicators
- **File Upload**: Drag-and-drop document processing
- **Mode Indicators**: Clear visual feedback for question types
- **Responsive Design**: Works on desktop and mobile devices

### AI Processing Pipeline
1. **Question Analysis**: Detects if question is about documents or general
2. **Document Search**: Finds relevant text chunks using vector similarity
3. **Context Building**: Combines question with relevant document content
4. **AI Generation**: Uses ChatGPT to generate natural responses
5. **Response Formatting**: Returns answer with source citations

## 🚀 Deployment Options

### Local Development
- Perfect for learning and testing
- No deployment required
- Full control over environment

### Cloud Deployment
- **Heroku**: Easy deployment with Procfile
- **Railway**: Simple container deployment
- **AWS/GCP**: Scalable production deployment
- **Docker**: Containerized deployment option

## 📊 Performance & Costs

### Response Times
- **General questions**: ~2-3 seconds
- **Document questions**: ~3-5 seconds (includes search time)
- **Large documents**: ~5-10 seconds (processing time)

### API Costs (Approximate)
- **General chat**: $0.002 per question
- **Document search**: $0.005 per question
- **Monthly usage**: $5-20 for moderate usage

## 🔒 Security & Privacy

- **API Key Protection**: Never commit your OpenAI key to git
- **Local Processing**: Documents processed on your machine
- **No Data Storage**: Conversations not permanently stored
- **Secure Communication**: HTTPS recommended for production

## 📈 Future Enhancements

### Planned Features
- **Multi-language Support**: Process documents in different languages
- **Advanced Search**: Boolean queries and filters
- **Document Comparison**: Compare multiple documents
- **Export Features**: Save conversations and summaries
- **User Authentication**: Multi-user support
- **API Endpoints**: External integration capabilities

### Advanced Integrations
- **Slack Bot**: Chat directly in Slack
- **Discord Bot**: Gaming community integration
- **WhatsApp**: Mobile messaging support
- **Email Processing**: Automatic document extraction

## 🤝 Contributing

This is an open-source learning project. Feel free to:
- Fork the repository
- Submit issues and feature requests
- Create pull requests with improvements
- Share your own implementations

## 📄 License

MIT License - Feel free to use this project for learning, portfolios, or commercial applications.

## 🙏 Acknowledgments

- **LangChain**: For the amazing AI framework
- **OpenAI**: For providing powerful language models
- **React Community**: For excellent documentation and tools
- **Open Source**: For making AI accessible to everyone

---

**Ready to build your own AI chatbot?** 🚀

Clone this repository, add your OpenAI API key, and start chatting with your documents!

