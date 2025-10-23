import os
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import ConversationalRetrievalChain
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory

class RAGService:
    """Service for handling RAG operations with LangChain"""
    
    def __init__(self):
        """Initialize the RAG service with embeddings and vector store"""
        self.embeddings = OpenAIEmbeddings()
        self.vectorstore = None
        self.qa_chain = None
        self.persist_directory = "./chroma_db"
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )
        
        # Initialize general chat LLM (works without documents)
        self.general_llm = ChatOpenAI(
            model_name="gpt-3.5-turbo",
            temperature=0.7
        )
        
        # Initialize or load existing vector store
        if os.path.exists(self.persist_directory):
            self.vectorstore = Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )
            self._initialize_qa_chain()
    
    def _initialize_qa_chain(self):
        """Initialize the QA chain with the vector store"""
        if self.vectorstore is None:
            return
        
        # Initialize LLM with conversational settings
        llm = ChatOpenAI(
            model_name="gpt-3.5-turbo",
            temperature=0.7  # Slightly higher for more natural conversation
        )
        
        # Create the Conversational Retrieval chain
        self.qa_chain = ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=self.vectorstore.as_retriever(
                search_kwargs={"k": 3}
            ),
            memory=self.memory,
            return_source_documents=True,
            verbose=False
        )
    
    def add_document(self, file_path: str):
        """Add a document to the vector store"""
        # Load document based on file type
        if file_path.endswith('.pdf'):
            loader = PyPDFLoader(file_path)
        else:
            loader = TextLoader(file_path, encoding='utf-8')
        
        documents = loader.load()
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        splits = text_splitter.split_documents(documents)
        
        # Create or update vector store
        if self.vectorstore is None:
            self.vectorstore = Chroma.from_documents(
                documents=splits,
                embedding=self.embeddings,
                persist_directory=self.persist_directory
            )
        else:
            self.vectorstore.add_documents(splits)
        
        # Persist the vector store
        self.vectorstore.persist()
        
        # Initialize/update QA chain
        self._initialize_qa_chain()
    
    def _is_document_related_question(self, question: str) -> bool:
        """Determine if a question is likely about the uploaded documents"""
        document_keywords = [
            'document', 'file', 'pdf', 'text', 'uploaded', 'according to',
            'what does', 'in the', 'from the', 'this says', 'mentioned',
            'summarize', 'summary'
        ]
        question_lower = question.lower()
        return any(keyword in question_lower for keyword in document_keywords)
    
    def ask_question(self, question: str, use_rag: bool = None) -> dict:
        """Ask a question and get an answer from the RAG system or general chat"""
        from langchain.schema import HumanMessage, AIMessage
        
        # If no documents, always use general mode
        if self.qa_chain is None:
            chat_history = self.memory.load_memory_variables({}).get("chat_history", [])
            messages = list(chat_history) + [HumanMessage(content=question)]
            response = self.general_llm(messages)
            
            self.memory.save_context(
                {"question": question},
                {"answer": response.content}
            )
            
            return {
                "answer": response.content,
                "mode": "general",
                "sources": 0
            }
        
        # If documents exist, decide whether to use RAG or general chat
        # Auto-detect if not specified
        if use_rag is None:
            use_rag = self._is_document_related_question(question)
        
        # Use RAG mode (search documents)
        if use_rag:
            result = self.qa_chain({"question": question})
            source_docs = result.get("source_documents", [])
            
            # If RAG found relevant sources, use that answer
            if len(source_docs) > 0:
                return {
                    "answer": result["answer"],
                    "mode": "rag",
                    "sources": len(source_docs)
                }
        
        # Fall back to general chat (or if use_rag=False)
        chat_history = self.memory.load_memory_variables({}).get("chat_history", [])
        messages = list(chat_history) + [HumanMessage(content=question)]
        response = self.general_llm(messages)
        
        self.memory.save_context(
            {"question": question},
            {"answer": response.content}
        )
        
        return {
            "answer": response.content,
            "mode": "general",
            "sources": 0
        }
    
    def clear_conversation(self):
        """Clear the conversation history"""
        self.memory.clear()
    
    def get_conversation_history(self):
        """Get the current conversation history"""
        return self.memory.load_memory_variables({}).get("chat_history", [])
    
    def get_document_count(self) -> int:
        """Get the number of documents in the vector store"""
        if self.vectorstore is None:
            return 0
        return self.vectorstore._collection.count()

