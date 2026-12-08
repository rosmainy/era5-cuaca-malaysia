# JetBrains Invitations & External Accounts

## 1. JetBrains Account
**Status:** Managed via Tuan Rosmainy al Falaki
**Integration:** IDE Plugins, AI Assistant

## 2. GitHub Account
**Status:** Active via `ghp_...` token in `.env`
**Integration:** MCP GitHub (Remote)

## 3. Tavily Account Discovery
**Date:** 2026-03-27 (discovered during Session 30)
**Account Email:** rosmainyenterprise@gmail.com
**Plan:** Researcher (Monthly plan)
**Credits:** 1,000 FREE credits/month (pay-as-you-go after limit)
**API Key:** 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
**Key Type:** Development key (full access)
**Features:**
- Real-time web search (LLM-optimized)
- Research mode (deep aggregation from multiple sources)
- Content extraction (full article text, clean markdown)
- Remote MCP server available

**Status:** ✅ ACTIVE, ready for integration
**Next Action:** Add Tavily MCP to Gemini CLI (Session 31)

**Strategic Value:**
- Tavily designed specifically for AI agents (not humans)
- Structured JSON output (vs HTML from Google)
- Pre-filtered results (no SEO spam, no ads)
- Production-grade reliability
- Complements MCP GitHub (code search + web search)

**Integration Path:**
1. Generate MCP link from Tavily dashboard (use rosmainyenterprise@gmail.com login)
2. Add remote MCP server to `.gemini/settings.json`
3. Restart Gemini CLI
4. Verify with `/mcp list` (should show tavily tools)
5. Test search query vs Google (compare quality)

**Use Cases for FalakTech:**
- Pattern research (better quality than Google)
- Latest documentation (real-time, not cached)
- Library compatibility checks (accurate, current)
- Best practices discovery (curated from top sources)
- Content extraction (save full articles to vault)

**Security Note:**
- API key stored in this doc for reference
- Add to .env file for secure usage: `TAVILY_API_KEY=tvly-dev-...`
- Verify .gitignore includes .env
