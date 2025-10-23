import React, { useState, useEffect } from 'react';
import './App.css';
import ChatInterface from './components/ChatInterface';
import DocumentUpload from './components/DocumentUpload';

function App() {
  const [hasDocuments, setHasDocuments] = useState(false);
  const [documentCount, setDocumentCount] = useState(0);

  const checkDocuments = async () => {
    try {
      const response = await fetch('http://localhost:5001/api/documents');
      const data = await response.json();
      setHasDocuments(data.has_documents);
      setDocumentCount(data.document_count);
    } catch (error) {
      console.error('Error checking documents:', error);
    }
  };

  useEffect(() => {
    checkDocuments();
  }, []);

  const handleUploadSuccess = () => {
    checkDocuments();
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>🤖 LangChain RAG Chatbot</h1>
        <p className="subtitle">Ask questions or upload documents to get an answer!</p>
      </header>
      
      <div className="container">
        <div className="sidebar">
          <DocumentUpload onUploadSuccess={handleUploadSuccess} />
          <div className="document-info">
            <p>📄 Documents indexed: <strong>{documentCount}</strong></p>
            {documentCount === 0 && (
              <p className="mode-info">💬 General Chat Only</p>
            )}
            {documentCount > 0 && (
              <div className="mode-info-multi">
                <p className="mode-info hybrid">🔀 Hybrid Mode</p>
                <p className="mode-hint">Ask general questions OR document-specific questions!</p>
              </div>
            )}
          </div>
        </div>
        
        <div className="main-content">
          <ChatInterface hasDocuments={hasDocuments} />
        </div>
      </div>
    </div>
  );
}

export default App;
