import React, { useState, useRef, useEffect } from 'react';
import './ChatInterface.css';

function ChatInterface({ hasDocuments }) {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleClearConversation = async () => {
    try {
      await fetch('http://localhost:5001/api/conversation/clear', {
        method: 'POST',
      });
      setMessages([]);
    } catch (error) {
      console.error('Error clearing conversation:', error);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!input.trim() || loading) return;

    const userMessage = {
      text: input,
      sender: 'user',
      timestamp: new Date().toLocaleTimeString()
    };

    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await fetch('http://localhost:5001/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question: input }),
      });

      const data = await response.json();
      
      const botMessage = {
        text: data.answer || data.error,
        sender: 'bot',
        timestamp: new Date().toLocaleTimeString(),
        error: !!data.error,
        mode: data.mode,  // "rag" or "general"
        sources: data.sources  // number of document sources
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      const errorMessage = {
        text: 'Sorry, I encountered an error. Please try again.',
        sender: 'bot',
        timestamp: new Date().toLocaleTimeString(),
        error: true
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-interface">
      <div className="chat-header">
        <h2>💬 Chat</h2>
        {messages.length > 0 && (
          <button 
            className="clear-button" 
            onClick={handleClearConversation}
            title="Clear conversation history"
          >
            🗑️ Clear
          </button>
        )}
      </div>
      <div className="chat-messages">
        {messages.length === 0 && (
          <div className="empty-state">
            <p>👋 Welcome!</p>
            <p className="empty-main">Ask questions or upload documents to get an answer!</p>
            {hasDocuments ? (
              <>
                <p className="empty-hint">💬 Try: "What is 2+2?" or "Explain Python"</p>
                <p className="empty-hint">📚 Or ask: "What does my document say?"</p>
              </>
            ) : (
              <>
                <p className="empty-hint">💬 Ask general questions: coding help, explanations, math, etc.</p>
                <p className="empty-hint">📄 Or upload a document on the left for document-specific answers!</p>
              </>
            )}
          </div>
        )}
        {messages.map((msg, index) => (
          <div key={index} className={`message ${msg.sender} ${msg.error ? 'error' : ''}`}>
            <div className="message-content">
              <p>{msg.text}</p>
              <div className="message-footer">
                <span className="timestamp">{msg.timestamp}</span>
                {msg.mode && msg.sender === 'bot' && (
                  <span className={`mode-badge ${msg.mode}`}>
                    {msg.mode === 'rag' ? `📚 RAG (${msg.sources} sources)` : '💬 General'}
                  </span>
                )}
              </div>
            </div>
          </div>
        ))}
        {loading && (
          <div className="message bot loading">
            <div className="message-content">
              <div className="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>
      
      <form className="chat-input-form" onSubmit={handleSubmit}>
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask a question about your documents..."
          disabled={loading}
          className="chat-input"
        />
        <button type="submit" disabled={loading || !input.trim()} className="send-button">
          {loading ? '⏳' : '📤'}
        </button>
      </form>
    </div>
  );
}

export default ChatInterface;

