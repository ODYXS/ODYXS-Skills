# MCP Resources Reference

Look these up in the official documentation (check the version the project uses):

- https://modelcontextprotocol.io/

Topics: Resource Basics; Common URI Schemes; Resource Templates; Content Types; Implementation Patterns; Resource Subscriptions.

## Gate

- Resource URIs are hierarchical and descriptive, with a correct MIME type.
- A `file://` resource resolves the path and refuses anything outside the allowed directory.
- Never expose sensitive data in resource content.
