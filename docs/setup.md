# Setup

## Function Health MCP server

This plugin requires the Function Health MCP server to be connected separately — the plugin does not bundle or manage the MCP server itself.

### Option A: Managed integration (no setup needed)

If you use Claude.ai or Claude Desktop, Function Health may be available as a managed integration — a pre-configured MCP server that Anthropic hosts for you. To check:

1. Open Claude.ai and go to your integration settings, or check Claude Desktop's MCP server list
2. Look for "Function Health" in the available or connected integrations
3. If it's listed, enable it — the MCP tools will be available automatically with no further setup

### Option B: Manual setup

If Function Health is not available as a managed integration, you need to add the MCP server manually. This requires knowing the command to start the Function Health MCP server (the server package, its install location, or a Docker command — depending on how the server is distributed).

```bash
claude mcp add function-health -- <command-to-start-server>
```

Replace `<command-to-start-server>` with the actual command for your Function Health MCP server installation. Consult the Function Health MCP server's own documentation for installation instructions and the correct start command.

### Required MCP tools

Whichever path you use, the plugin expects three MCP tools from the server:

- `overall_summary` — total in-range/out-of-range counts and directional trends
- `category_summary` — detailed breakdown by health category
- `get_action_plans` — Function Health's protocol recommendations

## Personalization (recommended)

Create a `PERSONALIZATION.md` file in your project directory to tailor the analysis to your context. This tells the analysis skill your age, sex, health goals, exercise habits, dietary approach, supplements, conditions, and medications so it can adjust interpretations. Without it, the skill will ask for this context before analyzing.

**If you cloned or have the plugin source:**

```bash
cp PERSONALIZATION.md.example PERSONALIZATION.md
```

**If you installed via `claude plugin install`:**

The plugin files are managed by Claude Code and not in your working directory. Create `PERSONALIZATION.md` in your project directory using this template:

```markdown
# Personalization

## Demographics
- **Age:**
- **Sex:**

## Health goals
-

## Exercise
- **Type:**
- **Frequency:**
- **Duration:**

## Dietary approach

## Current supplements
-

## Known conditions
-

## Current medications
-

## Additional context
```

Fill in whatever details are relevant — the more context you provide, the more tailored the analysis.

## Verify your setup

After installation and setup, confirm everything is working:

1. **Check the plugin is loaded:**

   ```bash
   claude plugin list
   ```

   You should see `function-health` in the output.

2. **Check MCP tools are connected:**

   ```bash
   claude mcp list
   ```

   You should see `function-health` with three tools (`overall_summary`, `category_summary`, `get_action_plans`). If the tools are missing, revisit the [MCP server setup](#function-health-mcp-server) above.

3. **Try a test prompt:**
   Ask Claude "What Function Health tools do you have access to?" — it should list the three tools above.
