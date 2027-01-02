# MCP Protocol Specification

Look these up in the official documentation (check the version the project uses):

- https://modelcontextprotocol.io/

Topics: Protocol Overview; Message Types; Connection Lifecycle; Core Methods; Error Codes; Transport Mechanisms; Protocol Versions.

## Best practices

1. **Validation**: Always validate params with JSON Schema
2. **Error handling**: Return structured errors with helpful messages
3. **Versioning**: Check protocol version in initialize
4. **Timeouts**: Implement request timeouts (30s recommended)
5. **Logging**: Log all protocol messages for debugging
6. **Stateless**: Design tools/resources to be stateless
7. **Idempotency**: Make tool calls idempotent when possible
8. **Notifications**: Use notifications for real-time updates
