#!/usr/bin/env python3
"""
N8N Telegram RAG Bot Setup Script
This script helps set up the initial knowledge base for your RAG bot.
"""

import os
import json
import requests
from typing import List, Dict, Any
import openai
from pinecone import Pinecone, ServerlessSpec

class RAGBotSetup:
    def __init__(self, openai_api_key: str, pinecone_api_key: str, pinecone_environment: str):
        self.openai_api_key = openai_api_key
        self.pinecone_api_key = pinecone_api_key
        self.pinecone_environment = pinecone_environment
        
        # Initialize OpenAI client
        openai.api_key = openai_api_key
        
        # Initialize Pinecone client
        self.pc = Pinecone(api_key=pinecone_api_key)
    
    def create_pinecone_index(self, index_name: str, dimension: int = 1536) -> bool:
        """Create a new Pinecone index for storing vectors."""
        try:
            # Check if index already exists
            if index_name in [index.name for index in self.pc.list_indexes()]:
                print(f"Index '{index_name}' already exists.")
                return True
            
            # Create new index
            self.pc.create_index(
                name=index_name,
                dimension=dimension,
                metric='cosine',
                spec=ServerlessSpec(
                    cloud='aws',
                    region='us-east-1'
                )
            )
            print(f"Successfully created Pinecone index: {index_name}")
            return True
            
        except Exception as e:
            print(f"Error creating Pinecone index: {e}")
            return False
    
    def create_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Create embeddings for a list of texts using OpenAI."""
        try:
            response = openai.Embedding.create(
                input=texts,
                model="text-embedding-ada-002"
            )
            return [data.embedding for data in response.data]
        except Exception as e:
            print(f"Error creating embeddings: {e}")
            return []
    
    def upsert_to_pinecone(self, index_name: str, vectors: List[Dict[str, Any]]) -> bool:
        """Insert vectors into Pinecone index."""
        try:
            index = self.pc.Index(index_name)
            index.upsert(vectors=vectors)
            print(f"Successfully inserted {len(vectors)} vectors into Pinecone")
            return True
        except Exception as e:
            print(f"Error inserting into Pinecone: {e}")
            return False
    
    def setup_sample_knowledge_base(self, index_name: str):
        """Set up a sample knowledge base with common Q&A pairs."""
        sample_data = [
            {
                "question": "What is artificial intelligence?",
                "answer": "Artificial Intelligence (AI) is a branch of computer science that aims to create systems capable of performing tasks that typically require human intelligence. These tasks include learning, reasoning, problem-solving, perception, and language understanding.",
                "category": "AI Basics",
                "source": "sample_knowledge"
            },
            {
                "question": "How does machine learning work?",
                "answer": "Machine learning is a subset of AI where computers learn from data without being explicitly programmed. They identify patterns in data and make predictions or decisions based on those patterns. Common approaches include supervised learning, unsupervised learning, and reinforcement learning.",
                "category": "Machine Learning",
                "source": "sample_knowledge"
            },
            {
                "question": "What is a vector database?",
                "answer": "A vector database is a specialized database designed to store, manage, and search high-dimensional vector representations of data. It's commonly used in AI applications for similarity search, recommendation systems, and semantic search.",
                "category": "Databases",
                "source": "sample_knowledge"
            },
            {
                "question": "What is RAG?",
                "answer": "RAG (Retrieval-Augmented Generation) is an AI technique that combines information retrieval with text generation. It first retrieves relevant documents from a knowledge base, then uses that context to generate more accurate and informed responses.",
                "category": "AI Techniques",
                "source": "sample_knowledge"
            },
            {
                "question": "How do chatbots work?",
                "answer": "Chatbots work by processing user input, understanding the intent, and generating appropriate responses. Modern chatbots use AI techniques like natural language processing, machine learning, and sometimes RAG to provide intelligent and contextual responses.",
                "category": "Chatbots",
                "source": "sample_knowledge"
            }
        ]
        
        # Create embeddings for questions and answers
        all_texts = []
        for item in sample_data:
            all_texts.append(item["question"])
            all_texts.append(item["answer"])
        
        print("Creating embeddings for sample data...")
        embeddings = self.create_embeddings(all_texts)
        
        if not embeddings:
            print("Failed to create embeddings. Exiting.")
            return False
        
        # Prepare vectors for Pinecone
        vectors = []
        for i, item in enumerate(sample_data):
            # Question vector
            question_vector = {
                "id": f"q_{i}_{item['category'].lower().replace(' ', '_')}",
                "values": embeddings[i * 2],
                "metadata": {
                    "content": item["question"],
                    "type": "question",
                    "category": item["category"],
                    "source": item["source"],
                    "answer": item["answer"]
                }
            }
            
            # Answer vector
            answer_vector = {
                "id": f"a_{i}_{item['category'].lower().replace(' ', '_')}",
                "values": embeddings[i * 2 + 1],
                "metadata": {
                    "content": item["answer"],
                    "type": "answer",
                    "category": item["category"],
                    "source": item["source"],
                    "question": item["question"]
                }
            }
            
            vectors.extend([question_vector, answer_vector])
        
        # Insert into Pinecone
        return self.upsert_to_pinecone(index_name, vectors)
    
    def test_query(self, index_name: str, query: str, top_k: int = 3):
        """Test a query against the knowledge base."""
        try:
            # Create embedding for query
            query_embedding = self.create_embeddings([query])
            if not query_embedding:
                return None
            
            # Query Pinecone
            index = self.pc.Index(index_name)
            results = index.query(
                vector=query_embedding[0],
                top_k=top_k,
                include_metadata=True
            )
            
            print(f"\nQuery: {query}")
            print("Top matches:")
            for i, match in enumerate(results.matches):
                print(f"{i+1}. Score: {match.score:.3f}")
                print(f"   Content: {match.metadata['content'][:100]}...")
                print(f"   Type: {match.metadata['type']}")
                print(f"   Category: {match.metadata['category']}")
                print()
            
            return results
            
        except Exception as e:
            print(f"Error testing query: {e}")
            return None

def main():
    print("🤖 N8N Telegram RAG Bot Setup Script")
    print("=" * 50)
    
    # Get configuration from user
    openai_api_key = input("Enter your OpenAI API key: ").strip()
    pinecone_api_key = input("Enter your Pinecone API key: ").strip()
    pinecone_environment = input("Enter your Pinecone environment (e.g., us-east1-gcp): ").strip()
    index_name = input("Enter your Pinecone index name: ").strip()
    
    if not all([openai_api_key, pinecone_api_key, pinecone_environment, index_name]):
        print("❌ All fields are required!")
        return
    
    # Initialize setup
    setup = RAGBotSetup(openai_api_key, pinecone_api_key, pinecone_environment)
    
    # Create Pinecone index
    print(f"\n📊 Creating Pinecone index: {index_name}")
    if not setup.create_pinecone_index(index_name):
        print("❌ Failed to create Pinecone index!")
        return
    
    # Wait for index to be ready
    print("⏳ Waiting for index to be ready...")
    import time
    time.sleep(10)  # Give index time to initialize
    
    # Set up sample knowledge base
    print(f"\n📚 Setting up sample knowledge base...")
    if not setup.setup_sample_knowledge_base(index_name):
        print("❌ Failed to set up sample knowledge base!")
        return
    
    # Test queries
    print(f"\n🧪 Testing knowledge base with sample queries...")
    test_queries = [
        "What is AI?",
        "How does machine learning work?",
        "What is a vector database?",
        "Explain RAG",
        "How do chatbots work?"
    ]
    
    for query in test_queries:
        setup.test_query(index_name, query)
    
    print("\n✅ Setup completed successfully!")
    print(f"\n📋 Next steps:")
    print(f"1. Import the workflow into N8N")
    print(f"2. Set up your credentials in N8N")
    print(f"3. Configure environment variables")
    print(f"4. Activate the workflow")
    print(f"5. Test with your Telegram bot!")

if __name__ == "__main__":
    main()
