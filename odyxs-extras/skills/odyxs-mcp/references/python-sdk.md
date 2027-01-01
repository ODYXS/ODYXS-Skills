# Python SDK Implementation

Look these up in the official documentation (check the version the project uses):

- https://modelcontextprotocol.io/
- https://github.com/modelcontextprotocol/python-sdk

Topics: Installation; Basic Server Setup; Resource Provider; Resource Templates (Dynamic URIs); Prompt Templates; Input Validation with Pydantic; Error Handling; Logging; Context Managers and Cleanup; Basic Client Setup; Notifications.

## Best practices

1. **Type Safety**: Use Pydantic for all schemas
2. **Async/Await**: All handlers must be async
3. **Validation**: Validate inputs early with Pydantic
4. **Logging**: Log to stderr, never stdout
5. **Error Handling**: Wrap errors in McpError
6. **Resource Cleanup**: Use context managers
7. **Testing**: Use pytest-asyncio for async tests
8. **Performance**: Cache expensive operations
9. **Security**: Sanitize all inputs and outputs
10. **Documentation**: Include docstrings and type hints
