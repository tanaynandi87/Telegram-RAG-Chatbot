# N8N Telegram RAG Bot with Pinecone DB

This N8N workflow creates a Telegram chatbot that uses Pinecone DB for Retrieval-Augmented Generation (RAG). The bot can answer questions based on stored knowledge and learn from conversations.

## Features

- **Telegram Integration**: Receives messages from Telegram users
- **Pinecone Vector Database**: Stores and retrieves relevant context for questions
- **OpenAI Integration**: Generates intelligent responses using GPT models
- **RAG Implementation**: Combines retrieved context with AI generation
- **Automatic Learning**: Stores new conversations for future reference
- **Smart Context Building**: Retrieves relevant information before generating responses

## Workflow Overview

```
Telegram Message → Check Message → Query Pinecone → Build Context → OpenAI Chat → Send Response
                    ↓
              Prepare Storage → Check Storage → Upsert to Pinecone → Log Interaction
```

## Prerequisites

1. **N8N Instance**: Running N8N (self-hosted or cloud)
2. **Telegram Bot**: Bot token from @BotFather
3. **Pinecone Account**: API key and index
4. **OpenAI API**: API key for GPT models
5. **Vector Embeddings**: For proper RAG implementation

## Setup Instructions

### 1. Install Required N8N Nodes

Ensure you have the following N8N nodes installed:
- `n8n-nodes-base.telegramTrigger`
- `n8n-nodes-base.telegram`
- `n8n-nodes-base.pinecone`
- `n8n-nodes-base.openAi`
- `n8n-nodes-base.if`
- `n8n-nodes-base.code`

### 2. Create Pinecone Index

1. Go to [Pinecone Console](https://app.pinecone.io/)
2. Create a new index with:
   - **Dimension**: 1536 (for OpenAI embeddings)
   - **Metric**: Cosine
   - **Pods**: 1 (free tier) or more for production

### 3. Set Up Credentials

In N8N, create the following credentials:

#### Telegram Bot API
- **Name**: `telegram-credentials`
- **Bot Token**: Your bot token from @BotFather

#### Pinecone API
- **Name**: `pinecone-credentials`
- **API Key**: Your Pinecone API key
- **Environment**: Your Pinecone environment (e.g., `us-east1-gcp`)

#### OpenAI API
- **Name**: `openai-credentials`
- **API Key**: Your OpenAI API key

### 4. Configure Environment Variables

Set these environment variables in your N8N instance:

```bash
PINECONE_INDEX_NAME=your-index-name
PINECONE_ENVIRONMENT=your-environment
OPENAI_MODEL=gpt-3.5-turbo
```

### 5. Import the Workflow

1. Copy the `telegram-rag-bot-workflow.json` file
2. In N8N, go to Workflows → Import from JSON
3. Paste the workflow content
4. Update the credential references if needed

### 6. Activate the Workflow

1. Click the "Activate" button in N8N
2. The Telegram webhook will be automatically set up
3. Test by sending a message to your bot

## Workflow Components

### 1. Telegram Trigger
- Listens for incoming messages
- Triggers the workflow on new messages

### 2. Message Processing
- Checks if message contains text
- Routes to both query and storage paths

### 3. Pinecone Query
- Searches for relevant context using the message text
- Returns top 5 most similar documents

### 4. Context Building
- Extracts relevant information from Pinecone results
- Builds a prompt combining context and question

### 5. OpenAI Integration
- Generates response using the built context
- Uses GPT-3.5-turbo for cost-effectiveness

### 6. Response Sending
- Sends AI-generated response back to Telegram
- Supports Markdown formatting

### 7. Knowledge Storage
- Stores new conversations in Pinecone
- Enables continuous learning

## Customization Options

### Vector Embeddings
Currently, the workflow uses placeholder vectors. For production:

1. **Add Embedding Node**: Use OpenAI's text-embedding-ada-002
2. **Update Storage**: Replace placeholder vectors with real embeddings
3. **Improve Retrieval**: Use proper vector similarity search

### Response Generation
- **Model Selection**: Change OpenAI model in the workflow
- **Temperature**: Adjust creativity (0.0 = focused, 1.0 = creative)
- **Max Tokens**: Control response length

### Storage Logic
- **Filtering**: Customize what gets stored
- **Metadata**: Add more fields for better organization
- **Retention**: Implement cleanup policies

## Advanced Features

### 1. Multi-Modal Support
- Add image processing nodes
- Store image descriptions in Pinecone
- Handle file uploads

### 2. Conversation Memory
- Implement conversation threading
- Store conversation context
- Enable follow-up questions

### 3. Analytics
- Track usage patterns
- Monitor response quality
- Generate insights

### 4. Security
- Add user authentication
- Implement rate limiting
- Filter inappropriate content

## Troubleshooting

### Common Issues

1. **Webhook Not Working**
   - Check bot token
   - Verify N8N is accessible from internet
   - Check firewall settings

2. **Pinecone Errors**
   - Verify API key and environment
   - Check index name
   - Ensure index is ready

3. **OpenAI Errors**
   - Check API key
   - Verify account has credits
   - Check rate limits

4. **Vector Dimension Mismatch**
   - Ensure Pinecone index dimension matches embedding model
   - Recreate index if needed

### Debug Mode

Enable debug mode in N8N to see detailed execution logs:
1. Go to Settings → Workflows
2. Enable "Debug Mode"
3. Check execution logs for errors

## Performance Optimization

1. **Batch Processing**: Process multiple messages together
2. **Caching**: Cache frequent queries
3. **Async Processing**: Handle long-running operations
4. **Connection Pooling**: Optimize database connections

## Cost Considerations

- **OpenAI**: ~$0.002 per 1K tokens
- **Pinecone**: Free tier available, then pay-per-use
- **N8N**: Self-hosted or cloud pricing
- **Telegram**: Free for bot usage

## Monitoring and Maintenance

1. **Regular Backups**: Export workflow configurations
2. **Performance Monitoring**: Track response times
3. **Error Tracking**: Monitor failed executions
4. **Usage Analytics**: Track bot interactions

## Support

For issues and questions:
1. Check N8N documentation
2. Review Pinecone documentation
3. Check OpenAI API documentation
4. Review workflow logs for errors

## License

This workflow is provided as-is for educational and development purposes.
