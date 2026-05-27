# Workshop Prompts (copy-paste)

## Case 1 — Chat (`Cmd+L` / `Ctrl+L`)

```
Analyze Feedback
```

---

## Case 1 — Live IRL (Sheet → CSV → analyze)

**Prereqs:** Google Sheet with `timestamp,source,author,message`; Zapier MCP + Google Sheets “Get Data Range” enabled.

Replace `YOUR_SHEET_ID` with the ID from your spreadsheet URL.

**Agent** (`Cmd+I`):

```
Use Zapier Google Sheets tools to read all data rows from spreadsheet
YOUR_SHEET_ID (tab: feedback). Update feedback.csv in this project with
columns timestamp, source, author, message. Dedupe rows already in the CSV.

Then Analyze Feedback: cluster into 3-5 themes with sentiment, pain point,
and roadmap recommendation as a markdown table.

Call out whether the newest row changed any theme or sentiment.
```

**Short trigger** (if added to `voc-synthesis.mdc`):

```
Live VoC
```

**Recovery:**

```
Re-read the full feedback.csv; do not sample.
```

```
Add row count per theme and 2 verbatim quotes per theme.
```

---

## Case 2 — Agent (`Cmd+I` / `Ctrl+I`)

Requires **Linear MCP** connected.

```
Use the Linear MCP tools to fetch all issues in the current active cycle
assigned to the Frontend team (or labeled Frontend).

Then search this codebase for files likely tied to each issue by title/keywords.
Consider: file size, whether the file looks legacy, and git change activity in the last 3 days
(if you can infer from the repo).

Identify the top 2 issues most at risk of missing the sprint deadline.
For each: issue ID, title, why it is risky, which files/code drive the risk,
and one PM action (descope, pair senior dev, split ticket).

Quote exact file paths and line counts from the repo search — do not invent paths.
```

**If your Linear team is not named Frontend**, replace that term with your team name.

---

## Jira take-home (not live demo)

Add to `~/.cursor/mcp.json` per [Atlassian MCP](https://www.npmjs.com/package/@atlassian/mcp-atlassian):

```json
{
  "mcpServers": {
    "jira": {
      "command": "npx",
      "args": ["-y", "@atlassian/mcp-atlassian"],
      "env": {
        "ATLASSIAN_API_TOKEN": "YOUR_TOKEN",
        "ATLASSIAN_SITE_URL": "https://yourcompany.atlassian.net",
        "ATLASSIAN_USER_EMAIL": "you@company.com"
      }
    }
  }
}
```

Use the same Case 2 prompt with “Jira” instead of “Linear”.
