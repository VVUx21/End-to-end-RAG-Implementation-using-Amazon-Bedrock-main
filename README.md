# End-to-end RAG Using Amazon Bedrock

This repo is a minimal demo of a Retrieval-Augmented Generation (RAG) workflow using Amazon Bedrock and Streamlit. It includes a simple chatbot UI and supporting scripts for testing Bedrock models.

## What you get
- Streamlit app for interactive Q&A with Bedrock
- Example scripts for local testing
- Basic project structure for a RAG prototype

## Quick start
1) Create a `.env` file with your Bedrock region:

```bash
region=us-east-1
model_id=anthropic.claude-3-haiku-20240307-v1:0
```

2) Install dependencies:

```bash
pip install -r requirements.txt
```

3) Run the app:

```bash
streamlit run bedrock_test.py
```

## Notes
- Make sure your AWS credentials are available in your environment.
- Some models require inference profiles; use a supported on-demand model or provide an inference profile ARN.

