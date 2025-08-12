# 🚀 Quick Start Guide - N8N Telegram RAG Bot

Get your Telegram RAG bot up and running in 5 minutes!

## Prerequisites Checklist

- [ ] N8N instance running (self-hosted or cloud)
- [ ] Telegram bot token from @BotFather
- [ ] Pinecone account and API key
- [ ] OpenAI API key

## ⚡ Quick Setup (5 minutes)

### 1. Create Telegram Bot (1 min)
1. Message @BotFather on Telegram
2. Send `/newbot`
3. Choose a name and username
4. Copy the bot token

### 2. Set Up Pinecone (2 min)
1. Go to [Pinecone Console](https://app.pinecone.io/)
2. Create account and get API key
3. Create index:
   - Name: `telegram-rag-bot`
   - Dimension: `1536`
   - Metric: `Cosine`
   - Pods: `1` (free tier)

### 3. Get OpenAI API Key (1 min)
1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Create account and get API key
3. Add billing method (required)

### 4. Import Workflow (1 min)
1. Copy `telegram-rag-bot-enhanced.json`
2. In N8N: Workflows → Import from JSON
3. Paste and import

## 🔧 Configuration

### Set Up Credentials in N8N

#### Telegram Bot API
- **Name**: `telegram-credentials`
- **Bot Token**: Your bot token

#### Pinecone API
- **Name**: `pinecone-credentials`
- **API Key**: Your Pinecone API key
- **Environment**: Your environment (e.g., `us-east1-gcp`)

#### OpenAI API
- **Name**: `openai-credentials`
- **API Key**: Your OpenAI API key

### Environment Variables
Set these in your N8N instance:
```bash
PINECONE_INDEX_NAME=telegram-rag-bot
PINECONE_ENVIRONMENT=your-environment
```

## 🚀 Activate & Test

1. **Activate Workflow**: Click "Activate" button
2. **Test Bot**: Send `/start` to your bot on Telegram
3. **Ask Questions**: Try asking about AI, ML, or any topic

## 📚 Initial Knowledge Base

The bot starts with a basic knowledge base. To add your own content:

### Option 1: Use Setup Script
```bash
pip install -r requirements.txt
python setup.py
```

### Option 2: Manual Upload
1. Prepare your documents/text
2. Use the workflow's storage functionality
3. Send messages to the bot (they'll be stored automatically)

## 🔍 How It Works

1. **User sends message** → Telegram webhook triggers N8N
2. **Create embedding** → OpenAI converts text to vector
3. **Search Pinecone** → Find similar content in knowledge base
4. **Build context** → Combine relevant information
5. **Generate response** → OpenAI creates answer with context
6. **Send response** → Bot replies to user
7. **Store message** → Save for future learning

## 🐛 Common Issues

### Bot Not Responding
- Check webhook URL in N8N
- Verify bot token
- Ensure N8N is accessible from internet

### Pinecone Errors
- Verify API key and environment
- Check index name matches environment variable
- Ensure index is ready (wait 1-2 minutes after creation)

### OpenAI Errors
- Check API key
- Verify account has credits
- Check rate limits

## 📈 Next Steps

- **Customize Knowledge Base**: Add your own documents
- **Improve Responses**: Adjust OpenAI parameters
- **Add Features**: Image processing, file uploads
- **Monitor Usage**: Check execution logs
- **Scale Up**: Add more Pinecone pods for production

## 🆘 Need Help?

1. Check N8N execution logs
2. Review Pinecone console for index status
3. Verify all credentials are correct
4. Ensure environment variables are set

## 💰 Cost Estimate

**Free Tier:**
- Pinecone: 1 index, 100K operations/month
- OpenAI: $0.002 per 1K tokens
- N8N: Self-hosted (free)
- Telegram: Free

**Typical Monthly Cost:** $5-20 for moderate usage

---

**🎉 You're all set! Your Telegram RAG bot is ready to learn and help users!**
