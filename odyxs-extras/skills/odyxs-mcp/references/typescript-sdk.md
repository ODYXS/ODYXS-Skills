# TypeScript SDK Implementation

Look these up in the official documentation (check the version the project uses):

- https://modelcontextprotocol.io/
- https://github.com/modelcontextprotocol/typescript-sdk

Topics: Installation; Basic Server Setup; Resource Provider; Prompt Templates; Input Validation with Zod; Error Handling; Basic Client Setup; Notifications.

## Best practices

1. **Type Safety**: Use Zod for runtime validation
2. **Error Handling**: Always wrap errors in McpError
3. **Async/Await**: Use async/await throughout
4. **Logging**: Log to stderr, not stdout (stdio transport)
5. **Cleanup**: Handle graceful shutdown
6. **Testing**: Use unit tests with mock transports
7. **Performance**: Cache expensive operations
8. **Security**: Validate all inputs, sanitize outputs
