# LangChain Webhook AI Analysis

A Python prototype that processes incoming webhook events through a LangChain pipeline to generate AI-powered ERP integration recommendations.

## What it does
- Receives a simulated webhook payload (order events, ERP triggers)
- Passes the payload through a LangChain prompt template
- Returns an AI analysis with recommended actions

## Tech stack
- Python 3.13
- LangChain + LangChain-Anthropic
- Claude (Anthropic) as the LLM

## Status
Mock mode: the LLM call is simulated. Swap in `ChatAnthropic` with a valid API key to run live.

## Related project
Built as an extension of [webhook-demo](https://github.com/lskrieg/webhook-demo), which handles Node.js webhook receiving and ERP simulation.