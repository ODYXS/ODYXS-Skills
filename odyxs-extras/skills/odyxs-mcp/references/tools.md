# MCP Tools Reference

Look these up in the official documentation (check the version the project uses):

- https://modelcontextprotocol.io/

Topics: Tool Definition; Input Schema Patterns; Tool Response Formats; Tool Implementation Patterns.

## Gate

- Clear, descriptive tool names and descriptions.
- Validate every input with a schema (Zod or Pydantic).
- File tools: resolve the path and refuse anything outside the allowed directory. Database tools: validate table names against a strict pattern (SQL injection).
- Return structured errors.
- Rate limit, set timeouts, make write operations idempotent.
- Log to stderr.
