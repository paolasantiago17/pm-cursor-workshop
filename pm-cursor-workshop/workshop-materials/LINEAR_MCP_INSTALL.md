# Install Linear MCP in Cursor (2026)

Linear is **not** a Marketplace plugin like Zapier. You add it as an **MCP server**.

---

## Method A — Tools & MCP (try this first)

1. Open **Cursor Settings** with **`Cmd + Shift + J`** (Mac) or **`Ctrl + Shift + J`** (Windows).  
   *(Not the same as general VS Code settings `Cmd + ,`.)*

2. In the left sidebar, click **`Tools & MCP`** (or **`MCP`** on some builds).

3. **Search** for `Linear` in the list (do not use Marketplace).

4. Click **`Add to Cursor`** (or **Install**) next to Linear.

5. When prompted, complete **OAuth** in the browser (log in to Linear → Allow).

6. Confirm Linear shows **enabled** with a green/connected indicator.

7. **`Cmd + Shift + P`** → **Developer: Reload Window**

---

## Method B — One-click deeplink

Paste this in your browser address bar (or click from Linear’s docs):

```
cursor://anysphere.cursor-deeplink/mcp/install?name=Linear&config=eyJ1cmwiOiJodHRwczovL21jcC5saW5lYXIuYXBwL21jcCJ9
```

Cursor should open and offer to add the server. Complete OAuth when asked.

---

## Method C — Project config (already in this repo)

This repo includes [`.cursor/mcp.json`](../.cursor/mcp.json):

```json
{
  "mcpServers": {
    "linear": {
      "url": "https://mcp.linear.app/mcp"
    }
  }
}
```

1. Open folder **`pm-cursor-workshop`** in Cursor (must be project root).
2. Reload window (`Cmd + Shift + P` → Reload Window).
3. **`Cmd + Shift + J`** → **Tools & MCP** → find **linear** → enable → authenticate.

---

## Method D — Global config (all projects)

Create or edit **`~/.cursor/mcp.json`** with the same JSON as Method C.

Restart Cursor.

---

## Method E — API key (if OAuth fails)

1. Linear → **Settings** → **API** → **Personal API keys** → create key.
2. Use in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "linear": {
      "command": "npx",
      "args": ["-y", "@linear/mcp"],
      "env": {
        "LINEAR_API_KEY": "lin_api_YOUR_KEY_HERE"
      }
    }
  }
}
```

3. Restart Cursor.

---

## How to verify it works

1. **`Cmd + Shift + J`** → **Tools & MCP** → **linear** is ON.
2. Open **Agent** (`Cmd + I`) in `pm-cursor-workshop`.
3. Ask: **“List my Linear teams”** or **“What issues are in the current cycle?”**
4. Approve the MCP tool call when Cursor asks.
5. Optional: **Output** panel → **`Cmd + Shift + U`** → dropdown **MCP Logs** if something fails.

---

## “I looked in Marketplace”

| Place | Linear there? |
|-------|----------------|
| Cursor **Marketplace** (plugins) | Often **no** — Zapier may be here, Linear usually is not |
| **Tools & MCP** (`Cmd+Shift+J`) | **Yes** — search Linear |
| **`.cursor/mcp.json`** | **Yes** — this repo |

---

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| No Tools & MCP in settings | Update Cursor to latest; use `mcp.json` Method C |
| linear gray / needs auth | Click Connect / Authenticate; or OAuth via deeplink |
| OAuth loop / error | Terminal: `rm -rf ~/.mcp-auth` → restart Cursor → reconnect |
| No tools in Agent | Use **Agent** not Ask mode; enable linear toggle in chat tools list |
| Wrong settings page | Use **`Cmd+Shift+J`**, not **`Cmd+,`** |

Official: [Linear MCP docs](https://linear.app/docs/mcp) · [Cursor MCP help](https://cursor.com/help/customization/mcp)
