import React, { useState } from 'react';
import './DocumentUpload.css';

function DocumentUpload({ onUploadSuccess }) {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [message, setMessage] = useState({ text: '', type: '' });

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      setFile(selectedFile);
      setMessage({ text: '', type: '' });
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setMessage({ text: 'Please select a file first', type: 'error' });
      return;
    }

    const formData = new FormData();
    formData.append('file', file);

    setUploading(true);
    setMessage({ text: '', type: '' });

    try {
      const response = await fetch('http://localhost:5001/api/upload', {
        method: 'POST',
        body: formData,
      });

      const data = await response.json();

      if (response.ok) {
        setMessage({ text: `✅ ${data.message}`, type: 'success' });
        setFile(null);
        // Reset file input
        document.getElementById('file-input').value = '';
        // Notify parent component
        if (onUploadSuccess) {
          onUploadSuccess();
        }
      } else {
        setMessage({ text: `❌ ${data.error}`, type: 'error' });
      }
    } catch (error) {
      console.error('Upload error:', error);
      setMessage({ text: `❌ Failed to upload document: ${error.message}`, type: 'error' });
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="document-upload">
      <h3>📤 Upload Document</h3>
      <p className="upload-description">Upload PDF or TXT files</p>
      
      <div className="upload-container">
        <input
          type="file"
          id="file-input"
          accept=".pdf,.txt"
          onChange={handleFileChange}
          disabled={uploading}
          className="file-input"
        />
        
        {file && (
          <div className="file-selected">
            <p>📄 {file.name}</p>
            <p className="file-size">{(file.size / 1024).toFixed(2)} KB</p>
          </div>
        )}
        
        <button
          onClick={handleUpload}
          disabled={!file || uploading}
          className="upload-button"
        >
          {uploading ? 'Uploading...' : 'Upload & Process'}
        </button>
      </div>
      
      {message.text && (
        <div className={`message ${message.type}`}>
          {message.text}
        </div>
      )}
    </div>
  );
}

export default DocumentUpload;

