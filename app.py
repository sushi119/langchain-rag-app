from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
from rag_service import RAGService

load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize RAG service
rag_service = RAGService()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy"})

@app.route('/api/upload', methods=['POST'])
def upload_document():
    """Upload and process a document"""
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file provided"}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400
        
        if not file.filename.endswith('.txt') and not file.filename.endswith('.pdf'):
            return jsonify({"error": "Only .txt and .pdf files are supported"}), 400
        
        # Save file temporarily
        temp_path = f"temp_{file.filename}"
        file.save(temp_path)
        
        # Process the document
        print(f"Processing document: {file.filename}")
        rag_service.add_document(temp_path)
        
        # Clean up
        os.remove(temp_path)
        
        print(f"Successfully processed: {file.filename}")
        return jsonify({
            "message": "Document uploaded and processed successfully",
            "filename": file.filename
        })
    
    except Exception as e:
        print(f"ERROR in upload: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat endpoint for asking questions"""
    try:
        data = request.json
        question = data.get('question', '')
        
        if not question:
            return jsonify({"error": "No question provided"}), 400
        
        # Get answer from RAG service (returns dict with answer, mode, sources)
        result = rag_service.ask_question(question)
        
        return jsonify({
            "question": question,
            "answer": result["answer"],
            "mode": result["mode"],  # "rag" or "general"
            "sources": result["sources"]  # number of document chunks used
        })
    
    except Exception as e:
        print(f"ERROR in chat: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

@app.route('/api/documents', methods=['GET'])
def get_documents():
    """Get list of processed documents"""
    try:
        doc_count = rag_service.get_document_count()
        return jsonify({
            "document_count": doc_count,
            "has_documents": doc_count > 0
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/conversation/clear', methods=['POST'])
def clear_conversation():
    """Clear the conversation history"""
    try:
        rag_service.clear_conversation()
        return jsonify({
            "message": "Conversation cleared successfully"
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/conversation/history', methods=['GET'])
def get_conversation_history():
    """Get the conversation history"""
    try:
        history = rag_service.get_conversation_history()
        return jsonify({
            "history": [{"role": msg.type, "content": msg.content} for msg in history]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)

