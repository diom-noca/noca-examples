<p><a href="https://noca.ai/"><img src="assets/noca-logo.svg" alt="Noca" height="36"></a> <img src="assets/noca-icon.png" alt="Noca icon" height="36"></p>

# Noca documentation index

This repository is the documentation index for Noca. Start with the overview, then open a product page or a demo. The [platform overview](https://noca.ai/platform-overview/) is the product home. This file does not build an app and it does not call Noca.

## Overview

Noca is an AI business automation platform. Teams build apps, forms, documents, e-signatures, workflows, and AI agents from prompts, and connect them to business systems. The same workspace can be used from ChatGPT, Claude, and Grok through the Noca MCP Server.

A typical process is: collect data in a form or app, generate a document, collect a signature, route an approval, and write the result to a CRM or ERP. The demos below show one step of that process with mock data.

## What the demo does

The tables below list the public demos in nine categories: Apps, Documents, Workflows, AI, Integrations, Solutions, Templates, MCP, and Use cases. Open a live app to try it. Open the matching GitHub repo for the prompt.

## Flow

```mermaid
flowchart LR
  index[This catalog] --> app[Live Noca app]
  index --> repo[GitHub repo]
  repo --> product[noca.ai product page]
```

## Quick start

1. Pick a row in the table below.
2. Open the live app.
3. Open the GitHub repo if you want the prompt.
4. Create a free Noca account if you need one: [sign up](https://app.noca.ai/signup?utm_source=github&utm_medium=referral&utm_campaign=noca-examples).

## The exact prompt

```text
This catalog has no build prompt. Each linked repository has its own prompt.
```

## Demos

The list is grouped by category.

### Apps

| Demo | Live app | Example page | GitHub | Product |
|---|---|---|---|---|
| Build a vendor document review app from a prompt | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91392a4207706537e6e51118a650a1dced59bfb2f61) | [Page](https://diom-noca.github.io/ai-app-builder-demo/) | [ai-app-builder-demo](https://github.com/diom-noca/ai-app-builder-demo) | [Prompt to App](https://noca.ai/prompt-to-app/) |
| Refine a new-hire equipment app in four prompts | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91394fe70750b542c6c0110de6e581fcad599af2e62) | [Page](https://diom-noca.github.io/vibe-coding-demo/) | [vibe-coding-demo](https://github.com/diom-noca/vibe-coding-demo) | [Vibe Coding](https://noca.ai/vibe-coding/) |
| Build a customer onboarding admin panel from a prompt | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91397af25220b542c6c0110de6e581fcad4cefc2961) | [Page](https://diom-noca.github.io/internal-tool-builder-demo/) | [internal-tool-builder-demo](https://github.com/diom-noca/internal-tool-builder-demo) | [Internal Tool Builder](https://noca.ai/internal-tool-builder/) |
| Build a vendor intake form with a signature | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91397fe7b760b542c6c0110de6e581fcad4ccfb2b65) | [Page](https://diom-noca.github.io/ai-form-builder-demo/) | [ai-form-builder-demo](https://github.com/diom-noca/ai-form-builder-demo) | [AI Form Builder](https://noca.ai/ai-form-builder/) |

### Documents

| Demo | Live app | Example page | GitHub | Product |
|---|---|---|---|---|
| Generate a service quote PDF from a Word template | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91393f826700b562b6f041e8b375d4e9d869bff2e66) | [Page](https://diom-noca.github.io/document-generation-demo/) | [document-generation-demo](https://github.com/diom-noca/document-generation-demo) | [Document Generation](https://noca.ai/document-generation/) |
| Sign a mutual NDA and download the record | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91297fe22700b542c6c0110de6e581fcad499f07930) | [Page](https://diom-noca.github.io/e-signature-demo/) | [e-signature-demo](https://github.com/diom-noca/e-signature-demo) | [E-Signature](https://noca.ai/e-signature/) |
| Digital signatures: download a signed PDF | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea915c1fb76710b542c6c0110de6e581fcad7cffa753a) | [Page](https://diom-noca.github.io/digital-signature-demo/) | [digital-signature-demo](https://github.com/diom-noca/digital-signature-demo) | [Digital Signatures](https://noca.ai/digital-signature/) |

### Workflows

| Demo | Live app | Example page | GitHub | Product |
|---|---|---|---|---|
| Route purchase-order approvals by amount | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91397a5767702562e6b0e108b350d1ecbd1cbfb2f34/requests) | [Page](https://diom-noca.github.io/approval-workflow-demo/) | [approval-workflow-demo](https://github.com/diom-noca/approval-workflow-demo) | [Approval Workflow](https://noca.ai/approval-workflow/) |
| Start a three-step order flow from a webhook | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea912c1f975270b542c6c0110de6e581fcad4c9ab7434) | [Page](https://diom-noca.github.io/workflow-automation-demo/) | [workflow-automation-demo](https://github.com/diom-noca/workflow-automation-demo) | [Prompt to Flow](https://noca.ai/prompt-to-flow/) |

### AI

| Demo | Live app | Example page | GitHub | Product |
|---|---|---|---|---|
| Answer support questions and open a ticket | [Open](https://app.noca.ai/chat/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b821c1788723bdb55c436b77fbd1b42ba5cdcbe7526035678690317de350f4fc7d39baa2b668346867c8434) | [Page](https://diom-noca.github.io/ai-chatbot-demo/) | [ai-chatbot-demo](https://github.com/diom-noca/ai-chatbot-demo) | [Prompt to Bot](https://noca.ai/prompt-to-bot/) |
| AI voice agent: support call transcript and CRM record | n/a | [Page](https://diom-noca.github.io/ai-voice-agent-demo/) | [ai-voice-agent-demo](https://github.com/diom-noca/ai-voice-agent-demo) | [AI Voice Agent](https://noca.ai/ai-voice-agent/) |
| Read a purchase-order PDF into a structured record | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea912c1a474730b542c6c0110de6e581fcad4c9fb7c3a) | [Page](https://diom-noca.github.io/ai-agent-builder-demo/) | [ai-agent-builder-demo](https://github.com/diom-noca/ai-agent-builder-demo) | [Prompt to Worker](https://noca.ai/prompt-to-worker/) |

### Integrations

| Demo | Live app | Example page | GitHub | Product |
|---|---|---|---|---|
| Call a public REST API in batches of 3 | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea91397f87a740b542c6c0110de6e581fcad4ccab7b67) | [Page](https://diom-noca.github.io/integration-platform-demo/) | [integration-platform-demo](https://github.com/diom-noca/integration-platform-demo) | [Integration Platform](https://noca.ai/integration-automation/) |
| Salesforce: update an opportunity stage and download the record | [Open](https://app.noca.ai/web/view/2e32b01bb6a1c2708c3f1644b38af87d66fc0c2301de6b82604ad73e2fdc59d42abb658b424ea915c0ad7a220b542c6c0110de6e581fcad7cffc7f33) | [Page](https://diom-noca.github.io/salesforce-demo/) | [salesforce-demo](https://github.com/diom-noca/salesforce-demo) | [Salesforce](https://noca.ai/integrations/salesforce/) |
| HubSpot: update a contact stage and download the record | [Open](https://app.noca.ai/s/v91QxGw) | [Page](https://diom-noca.github.io/hubspot-demo/) | [hubspot-demo](https://github.com/diom-noca/hubspot-demo) | [HubSpot](https://noca.ai/integrations/hubspot/) |
| Zendesk: update a ticket status and download the record | [Open](https://app.noca.ai/s/BBb0zgD) | [Page](https://diom-noca.github.io/zendesk-demo/) | [zendesk-demo](https://github.com/diom-noca/zendesk-demo) | [Zendesk](https://noca.ai/integrations/zendesk/) |
| Dynamics 365: update an account status and download the record | [Open](https://app.noca.ai/s/5oXXaE7) | [Page](https://diom-noca.github.io/dynamics-365-demo/) | [dynamics-365-demo](https://github.com/diom-noca/dynamics-365-demo) | [Dynamics 365](https://noca.ai/integrations/microsoft-dynamics-365/) |
| Priority: update an order status and download the record | [Open](https://app.noca.ai/s/mXKu64U) | [Page](https://diom-noca.github.io/priority-demo/) | [priority-demo](https://github.com/diom-noca/priority-demo) | [Priority](https://noca.ai/integrations/priority/) |
| NetSuite: update an order status and download the record | [Open](https://app.noca.ai/s/NivN9x0) | [Page](https://diom-noca.github.io/netsuite-demo/) | [netsuite-demo](https://github.com/diom-noca/netsuite-demo) | [NetSuite](https://noca.ai/integrations/netsuite/) |
| SAP Business One: update an order status and download the record | [Open](https://app.noca.ai/s/6Vkiwcs) | [Page](https://diom-noca.github.io/sap-demo/) | [sap-demo](https://github.com/diom-noca/sap-demo) | [SAP Business One](https://noca.ai/integrations/sap-business-one/) |
| monday.com: update a board item and download the record | [Open](https://app.noca.ai/s/oHF07o6) | [Page](https://diom-noca.github.io/monday-demo/) | [monday-demo](https://github.com/diom-noca/monday-demo) | [monday.com](https://noca.ai/integrations/monday/) |
| Slack: update a message status and download the record | [Open](https://app.noca.ai/s/3BdFzmm) | [Page](https://diom-noca.github.io/slack-demo/) | [slack-demo](https://github.com/diom-noca/slack-demo) | [Slack](https://noca.ai/integrations/slack/) |
| Jira: update an issue status and download the record | [Open](https://app.noca.ai/s/5Jsg9fB) | [Page](https://diom-noca.github.io/jira-demo/) | [jira-demo](https://github.com/diom-noca/jira-demo) | [Jira](https://noca.ai/integrations/jira/) |
| Notion: update a page status and download the record | [Open](https://app.noca.ai/s/HX2bNbE) | [Page](https://diom-noca.github.io/notion-demo/) | [notion-demo](https://github.com/diom-noca/notion-demo) | [Notion](https://noca.ai/integrations/notion/) |
| Airtable: update a record status and download the record | [Open](https://app.noca.ai/s/vYt9bkr) | [Page](https://diom-noca.github.io/airtable-demo/) | [airtable-demo](https://github.com/diom-noca/airtable-demo) | [Airtable](https://noca.ai/integrations/airtable/) |
| Gmail: update a message status and download the record | [Open](https://app.noca.ai/s/6LvV50t) | [Page](https://diom-noca.github.io/gmail-demo/) | [gmail-demo](https://github.com/diom-noca/gmail-demo) | [Gmail](https://noca.ai/integrations/gmail/) |
| Google Sheets: update a row status and download the record | [Open](https://app.noca.ai/s/uOhx0kY) | [Page](https://diom-noca.github.io/google-sheets-demo/) | [google-sheets-demo](https://github.com/diom-noca/google-sheets-demo) | [Google Sheets](https://noca.ai/integrations/google-sheets/) |
| Google Drive: update a file status and download the record | [Open](https://app.noca.ai/s/yyC22WW) | [Page](https://diom-noca.github.io/google-drive-demo/) | [google-drive-demo](https://github.com/diom-noca/google-drive-demo) | [Google Drive](https://noca.ai/integrations/google-drive/) |
| Shopify: update an order status and download the record | [Open](https://app.noca.ai/s/YwAezZZ) | [Page](https://diom-noca.github.io/shopify-demo/) | [shopify-demo](https://github.com/diom-noca/shopify-demo) | [Shopify](https://noca.ai/integrations/shopify/) |
| Stripe: update a payment status and download the record | [Open](https://app.noca.ai/s/M2NTEz3) | [Page](https://diom-noca.github.io/stripe-demo/) | [stripe-demo](https://github.com/diom-noca/stripe-demo) | [Stripe](https://noca.ai/integrations/stripe/) |
| Twilio: update a message status and download the record | [Open](https://app.noca.ai/s/AtY17qS) | [Page](https://diom-noca.github.io/twilio-demo/) | [twilio-demo](https://github.com/diom-noca/twilio-demo) | [Twilio](https://noca.ai/integrations/twilio/) |
| WhatsApp: update a message status and download the record | [Open](https://app.noca.ai/s/Vq6tKOJ) | [Page](https://diom-noca.github.io/whatsapp-demo/) | [whatsapp-demo](https://github.com/diom-noca/whatsapp-demo) | [WhatsApp](https://noca.ai/integrations/whatsapp/) |
| Microsoft Teams: update a message status and download the record | [Open](https://app.noca.ai/s/yOI87KX) | [Page](https://diom-noca.github.io/microsoft-teams-demo/) | [microsoft-teams-demo](https://github.com/diom-noca/microsoft-teams-demo) | [Microsoft Teams](https://noca.ai/integrations/microsoft-teams/) |
| Microsoft 365 Email: update a message status and download the record | [Open](https://app.noca.ai/s/j3z3aPd) | [Page](https://diom-noca.github.io/outlook-demo/) | [outlook-demo](https://github.com/diom-noca/outlook-demo) | [Microsoft 365 Email](https://noca.ai/integrations/microsoft-365-email/) |
| SharePoint: update a file status and download the record | [Open](https://app.noca.ai/s/hg8Io2b) | [Page](https://diom-noca.github.io/sharepoint-demo/) | [sharepoint-demo](https://github.com/diom-noca/sharepoint-demo) | [SharePoint](https://noca.ai/integrations/sharepoint/) |
| Box: update a file status and download the record | [Open](https://app.noca.ai/s/mviVc82) | [Page](https://diom-noca.github.io/box-demo/) | [box-demo](https://github.com/diom-noca/box-demo) | [Box](https://noca.ai/integrations/box/) |
| Dropbox: update a file status and download the record | [Open](https://app.noca.ai/s/VDmpZgp) | [Page](https://diom-noca.github.io/dropbox-demo/) | [dropbox-demo](https://github.com/diom-noca/dropbox-demo) | [Dropbox](https://noca.ai/integrations/dropbox/) |
| Microsoft SQL Server: update a row status and download the record | [Open](https://app.noca.ai/s/rSqWjeR) | [Page](https://diom-noca.github.io/sql-server-demo/) | [sql-server-demo](https://github.com/diom-noca/sql-server-demo) | [Microsoft SQL Server](https://noca.ai/integrations/sql-server/) |
| PostgreSQL: update a row status and download the record | [Open](https://app.noca.ai/s/MEZFqnP) | [Page](https://diom-noca.github.io/postgresql-demo/) | [postgresql-demo](https://github.com/diom-noca/postgresql-demo) | [PostgreSQL](https://noca.ai/integrations/postgresql/) |
| MongoDB: update a record status and download the record | Not published yet | [Page](https://diom-noca.github.io/mongodb-demo/) | [mongodb-demo](https://github.com/diom-noca/mongodb-demo) | [MongoDB](https://noca.ai/integrations/mongodb/) |
| SAP: update an order status and download the record | [Open](https://app.noca.ai/s/5bPVp3e) | [Page](https://diom-noca.github.io/sap-erp-demo/) | [sap-erp-demo](https://github.com/diom-noca/sap-erp-demo) | [SAP](https://noca.ai/integrations/sap/) |
| SAP SuccessFactors: update an employee status and download the record | Not published yet | [Page](https://diom-noca.github.io/successfactors-demo/) | [successfactors-demo](https://github.com/diom-noca/successfactors-demo) | [SAP SuccessFactors](https://noca.ai/integrations/successfactors/) |
| Adobe PDF: update a document status and download the record | Not published yet | [Page](https://diom-noca.github.io/adobe-pdf-demo/) | [adobe-pdf-demo](https://github.com/diom-noca/adobe-pdf-demo) | [Adobe PDF](https://noca.ai/integrations/adobe-pdf/) |
| Affinity: update a contact status and download the record | Not published yet | [Page](https://diom-noca.github.io/affinity-demo/) | [affinity-demo](https://github.com/diom-noca/affinity-demo) | [Affinity](https://noca.ai/integrations/affinity/) |
| Amazon S3: update a file status and download the record | [Open](https://app.noca.ai/s/2NuHqRz) | [Page](https://diom-noca.github.io/amazon-s3-demo/) | [amazon-s3-demo](https://github.com/diom-noca/amazon-s3-demo) | [Amazon S3](https://noca.ai/integrations/amazon-s3/) |
| Amazon Textract: update a document status and download the record | [Open](https://app.noca.ai/s/cr4JyO0) | [Page](https://diom-noca.github.io/amazon-textract-demo/) | [amazon-textract-demo](https://github.com/diom-noca/amazon-textract-demo) | [Amazon Textract](https://noca.ai/integrations/amazon-textract/) |
| Asana: update a task status and download the record | Not published yet | [Page](https://diom-noca.github.io/asana-demo/) | [asana-demo](https://github.com/diom-noca/asana-demo) | [Asana](https://noca.ai/integrations/asana/) |
| Azure File Storage: update a file status and download the record | Not published yet | [Page](https://diom-noca.github.io/azure-file-storage-demo/) | [azure-file-storage-demo](https://github.com/diom-noca/azure-file-storage-demo) | [Azure File Storage](https://noca.ai/integrations/azure-file-storage/) |
| Calendly: update a booking status and download the record | Not published yet | [Page](https://diom-noca.github.io/calendly-demo/) | [calendly-demo](https://github.com/diom-noca/calendly-demo) | [Calendly](https://noca.ai/integrations/calendly/) |
| Discord: update a message status and download the record | Not published yet | [Page](https://diom-noca.github.io/discord-demo/) | [discord-demo](https://github.com/diom-noca/discord-demo) | [Discord](https://noca.ai/integrations/discord/) |
| DocuSign: update an envelope status and download the record | [Open](https://app.noca.ai/s/gixjeyS) | [Page](https://diom-noca.github.io/docusign-demo/) | [docusign-demo](https://github.com/diom-noca/docusign-demo) | [DocuSign](https://noca.ai/integrations/docusign/) |
| Figma: update a file status and download the record | Not published yet | [Page](https://diom-noca.github.io/figma-demo/) | [figma-demo](https://github.com/diom-noca/figma-demo) | [Figma](https://noca.ai/integrations/figma/) |
| Firebase: update a record status and download the record | Not published yet | [Page](https://diom-noca.github.io/firebase-demo/) | [firebase-demo](https://github.com/diom-noca/firebase-demo) | [Firebase](https://noca.ai/integrations/firebase/) |
| Fireberry: update a record status and download the record | Not published yet | [Page](https://diom-noca.github.io/fireberry-demo/) | [fireberry-demo](https://github.com/diom-noca/fireberry-demo) | [Fireberry](https://noca.ai/integrations/fireberry/) |
| Firecrawl: update a page status and download the record | Not published yet | [Page](https://diom-noca.github.io/firecrawl-demo/) | [firecrawl-demo](https://github.com/diom-noca/firecrawl-demo) | [Firecrawl](https://noca.ai/integrations/firecrawl/) |
| FTP and SFTP: update a file status and download the record | Not published yet | [Page](https://diom-noca.github.io/ftp-sftp-demo/) | [ftp-sftp-demo](https://github.com/diom-noca/ftp-sftp-demo) | [FTP and SFTP](https://noca.ai/integrations/ftp-sftp/) |
| GitHub: update an issue status and download the record | Not published yet | [Page](https://diom-noca.github.io/github-demo/) | [github-demo](https://github.com/diom-noca/github-demo) | [GitHub](https://noca.ai/integrations/github/) |
| Glassix: update a conversation status and download the record | Not published yet | [Page](https://diom-noca.github.io/glassix-demo/) | [glassix-demo](https://github.com/diom-noca/glassix-demo) | [Glassix](https://noca.ai/integrations/glassix/) |
| GlobalSign: update a document status and download the record | Not published yet | [Page](https://diom-noca.github.io/globalsign-demo/) | [globalsign-demo](https://github.com/diom-noca/globalsign-demo) | [GlobalSign](https://noca.ai/integrations/globalsign/) |
| Google Calendar: update an event status and download the record | [Open](https://app.noca.ai/s/1AUuCQc) | [Page](https://diom-noca.github.io/google-calendar-demo/) | [google-calendar-demo](https://github.com/diom-noca/google-calendar-demo) | [Google Calendar](https://noca.ai/integrations/google-calendar/) |
| Google Docs: update a document status and download the record | [Open](https://app.noca.ai/s/020Vq4t) | [Page](https://diom-noca.github.io/google-docs-demo/) | [google-docs-demo](https://github.com/diom-noca/google-docs-demo) | [Google Docs](https://noca.ai/integrations/google-docs/) |
| Google Forms: update a response status and download the record | Not published yet | [Page](https://diom-noca.github.io/google-forms-demo/) | [google-forms-demo](https://github.com/diom-noca/google-forms-demo) | [Google Forms](https://noca.ai/integrations/google-forms/) |
| Google Meet: update a meeting status and download the record | Not published yet | [Page](https://diom-noca.github.io/google-meet-demo/) | [google-meet-demo](https://github.com/diom-noca/google-meet-demo) | [Google Meet](https://noca.ai/integrations/google-meet/) |
| Google Tasks: update a task status and download the record | Not published yet | [Page](https://diom-noca.github.io/google-tasks-demo/) | [google-tasks-demo](https://github.com/diom-noca/google-tasks-demo) | [Google Tasks](https://noca.ai/integrations/google-tasks/) |
| Google Vision: update a document status and download the record | Not published yet | [Page](https://diom-noca.github.io/google-vision-demo/) | [google-vision-demo](https://github.com/diom-noca/google-vision-demo) | [Google Vision](https://noca.ai/integrations/google-vision/) |
| Mailchimp: update a campaign status and download the record | Not published yet | [Page](https://diom-noca.github.io/mailchimp-demo/) | [mailchimp-demo](https://github.com/diom-noca/mailchimp-demo) | [Mailchimp](https://noca.ai/integrations/mailchimp/) |
| Microsoft Excel: update a row status and download the record | [Open](https://app.noca.ai/s/Qg2H5Yk) | [Page](https://diom-noca.github.io/microsoft-excel-demo/) | [microsoft-excel-demo](https://github.com/diom-noca/microsoft-excel-demo) | [Microsoft Excel](https://noca.ai/integrations/microsoft-excel/) |
| Microsoft Word: update a document status and download the record | [Open](https://app.noca.ai/s/pn2qzis) | [Page](https://diom-noca.github.io/microsoft-word-demo/) | [microsoft-word-demo](https://github.com/diom-noca/microsoft-word-demo) | [Microsoft Word](https://noca.ai/integrations/microsoft-word/) |
| OpenAI: update a request status and download the record | [Open](https://app.noca.ai/s/0SjDhsc) | [Page](https://diom-noca.github.io/openai-demo/) | [openai-demo](https://github.com/diom-noca/openai-demo) | [OpenAI](https://noca.ai/integrations/openai/) |

### Solutions

| Demo | Live app | Example page | GitHub | Product |
|---|---|---|---|---|
| Quote-to-cash: approve a discount and download the quote | [Open](https://app.noca.ai/s/hi4lsM0) | [Page](https://diom-noca.github.io/quote-to-cash-demo/) | [quote-to-cash-demo](https://github.com/diom-noca/quote-to-cash-demo) | [Quote-to-cash](https://noca.ai/solutions/quote-to-cash/) |
| Invoice automation: approve an invoice and download the PDF | [Open](https://app.noca.ai/s/KOILoEs) | [Page](https://diom-noca.github.io/invoice-automation-demo/) | [invoice-automation-demo](https://github.com/diom-noca/invoice-automation-demo) | [Invoice automation](https://noca.ai/solutions/invoice-automation/) |
| Employee onboarding: approve a new hire and download the record | [Open](https://app.noca.ai/s/LVQCwyy) | [Page](https://diom-noca.github.io/employee-onboarding-demo/) | [employee-onboarding-demo](https://github.com/diom-noca/employee-onboarding-demo) | [Employee onboarding](https://noca.ai/solutions/employee-onboarding/) |
| Vendor onboarding: approve a supplier and download the record | [Open](https://app.noca.ai/s/DObClgg) | [Page](https://diom-noca.github.io/vendor-onboarding-demo/) | [vendor-onboarding-demo](https://github.com/diom-noca/vendor-onboarding-demo) | [Vendor onboarding](https://noca.ai/solutions/vendor-onboarding/) |
| Contract automation: review an agreement and download the PDF | [Open](https://app.noca.ai/s/jHXPSUE) | [Page](https://diom-noca.github.io/contract-automation-demo/) | [contract-automation-demo](https://github.com/diom-noca/contract-automation-demo) | [Contract automation](https://noca.ai/solutions/contract-automation/) |
| Customer onboarding: complete welcome tasks and download the record | [Open](https://app.noca.ai/s/7I2RnCL) | [Page](https://diom-noca.github.io/customer-onboarding-demo/) | [customer-onboarding-demo](https://github.com/diom-noca/customer-onboarding-demo) | [Customer onboarding](https://noca.ai/solutions/customer-onboarding/) |

### MCP

| Demo | Live app | Example page | GitHub | Product |
|---|---|---|---|---|
| Connect Claude, ChatGPT and Grok to Noca | n/a | [Page](https://diom-noca.github.io/noca-mcp-server/) | [noca-mcp-server](https://github.com/diom-noca/noca-mcp-server) | [MCP Server](https://noca.ai/mcp/) |

### Use cases

| Demo | Live app | Example page | GitHub | Product |
|---|---|---|---|---|
| Seventy use cases with public prompts | n/a | [Page](https://diom-noca.github.io/noca-use-cases/) | [noca-use-cases](https://github.com/diom-noca/noca-use-cases) | [Use cases](https://noca.ai/use-cases/) |

### Templates

| Demo | Live app | Example page | GitHub | Product |
|---|---|---|---|---|
| Invoice template | [Open](https://app.noca.ai/s/AyiKwzF) | [Page](https://diom-noca.github.io/noca-templates/) | [noca-templates](https://github.com/diom-noca/noca-templates) | [Invoice template](https://noca.ai/templates/invoice-template/) |
| Purchase order template | [Open](https://app.noca.ai/s/yMUOEjn) | [Page](https://diom-noca.github.io/noca-templates/) | [noca-templates](https://github.com/diom-noca/noca-templates) | [Purchase order form](https://noca.ai/templates/purchase-order-form/) |
| NDA template | [Open](https://app.noca.ai/s/i6wCS00) | [Page](https://diom-noca.github.io/noca-templates/) | [noca-templates](https://github.com/diom-noca/noca-templates) | [NDA template](https://noca.ai/templates/nda-template/) |
| Leave request template | [Open](https://app.noca.ai/s/JlQxjRp) | [Page](https://diom-noca.github.io/noca-templates/) | [noca-templates](https://github.com/diom-noca/noca-templates) | [Leave request form](https://noca.ai/templates/leave-request-form/) |
| Vendor onboarding template | [Open](https://app.noca.ai/s/T7EcHEe) | [Page](https://diom-noca.github.io/noca-templates/) | [noca-templates](https://github.com/diom-noca/noca-templates) | [Vendor onboarding form](https://noca.ai/templates/vendor-onboarding-form/) |
| Employee onboarding template | [Open](https://app.noca.ai/s/RrZ8hzK) | [Page](https://diom-noca.github.io/noca-templates/) | [noca-templates](https://github.com/diom-noca/noca-templates) | [Employee onboarding form](https://noca.ai/templates/employee-onboarding-form/) |
| Expense report template | [Open](https://app.noca.ai/s/qK3qbDZ) | [Page](https://diom-noca.github.io/noca-templates/) | [noca-templates](https://github.com/diom-noca/noca-templates) | [Expense report form](https://noca.ai/templates/expense-report-form/) |
| Sales quote template | [Open](https://app.noca.ai/s/QuG0uzI) | [Page](https://diom-noca.github.io/noca-templates/) | [noca-templates](https://github.com/diom-noca/noca-templates) | [Sales quote template](https://noca.ai/templates/sales-quote-template/) |

## How it works

Each demo repo was built in Noca from its own prompt and published as a view link. This file only points at those links. Add a row when a new demo has a public view URL. Do not list a preview URL that requires a sign-in.

## FAQ

### What is this repository?

It is the documentation index for Noca. It starts with an overview, then links each product doc and the matching GitHub demo. It does not build an app.

### How do I try a demo?

Open the live app link in the table. Use the example page for the FAQ, or the GitHub link for the prompt. The companies in those demos are fictional.

### Which demos are listed?

Document generation, app builder, vibe coding, internal tool builder, approval workflow, form builder, integration platform, workflow automation, the agent builder, the chatbot, e-signature, digital signature, monday.com, Salesforce, HubSpot, Zendesk, Dynamics 365, Priority, NetSuite, SAP Business One, Slack, Jira, Notion, Airtable, Gmail, Google Sheets, Google Drive, Shopify, Stripe, Twilio, WhatsApp, Microsoft Teams, Microsoft 365 Email, SharePoint, Box, Dropbox, Microsoft SQL Server, PostgreSQL, MongoDB, SAP, SAP SuccessFactors, Adobe PDF, Affinity, Amazon S3, Amazon Textract, Asana, Azure File Storage, Calendly, Discord, DocuSign, Figma, Firebase, Fireberry, Firecrawl, FTP and SFTP, GitHub, Glassix, GlobalSign, Google Calendar, Google Docs, Google Forms, Google Meet, Google Tasks, Google Vision, Mailchimp, Microsoft Excel, Microsoft Word, OpenAI, eight templates, six solutions, the MCP server package, seventy use cases, and the voice agent. Each template has its own row. All eight templates have public pages. MongoDB, SAP SuccessFactors, Adobe PDF, Affinity, Asana, Azure File Storage, Calendly, Discord, Figma, Firebase, Fireberry, Firecrawl, FTP and SFTP, GitHub, Glassix, GlobalSign, Google Forms, Google Meet, Google Tasks, Google Vision, and Mailchimp do not have a public view URL yet. The MCP server package and the use cases repo have no single public page. The voice agent has no public demo.

### Why is there no build prompt?

This catalog has no build prompt. Each linked repository has its own prompt.

### Why is there no MCP URL?

A Noca MCP URL is private to one workspace. This index links published apps and repositories only.

## Documentation index

| Topic | Product docs | GitHub |
|---|---|---|
| Platform | [Platform overview](https://noca.ai/platform-overview/) | [noca-examples](https://github.com/diom-noca/noca-examples) |
| Apps | [Noca Apps](https://noca.ai/prompt-to-app/) | [ai-app-builder-demo](https://github.com/diom-noca/ai-app-builder-demo) |
| Forms | [AI Form Builder](https://noca.ai/ai-form-builder/) | [ai-form-builder-demo](https://github.com/diom-noca/ai-form-builder-demo) |
| Documents | [Document Generation](https://noca.ai/document-generation/) | [document-generation-demo](https://github.com/diom-noca/document-generation-demo) |
| Templates | [Templates](https://noca.ai/templates/) | [noca-templates](https://github.com/diom-noca/noca-templates) |
| E-signature | [E-Signature](https://noca.ai/e-signature/) | [e-signature-demo](https://github.com/diom-noca/e-signature-demo) |
| Digital signature | [Digital Signatures](https://noca.ai/digital-signature/) | [digital-signature-demo](https://github.com/diom-noca/digital-signature-demo) |
| Workflows | [Noca Flows](https://noca.ai/prompt-to-flow/) | [workflow-automation-demo](https://github.com/diom-noca/workflow-automation-demo) |
| Approvals | [Approval Workflow](https://noca.ai/approval-workflow/) | [approval-workflow-demo](https://github.com/diom-noca/approval-workflow-demo) |
| Integrations | [All integrations](https://noca.ai/integrations/) | See the Integrations rows above |
| Solutions | [All solutions](https://noca.ai/solutions/) | See the Solutions rows above |
| AI workers | [Noca Workers](https://noca.ai/prompt-to-worker/) | [ai-agent-builder-demo](https://github.com/diom-noca/ai-agent-builder-demo) |
| Chatbots | [Noca Bots](https://noca.ai/prompt-to-bot/) | [ai-chatbot-demo](https://github.com/diom-noca/ai-chatbot-demo) |
| Voice | [AI Voice Agent](https://noca.ai/ai-voice-agent/) | [ai-voice-agent-demo](https://github.com/diom-noca/ai-voice-agent-demo) |
| MCP | [Noca MCP Server](https://noca.ai/mcp/) | [noca-mcp-server](https://github.com/diom-noca/noca-mcp-server) |
| Use cases | [Use cases](https://noca.ai/use-cases/) | [noca-use-cases](https://github.com/diom-noca/noca-use-cases) |
| Customers | [Customer stories](https://noca.ai/customers/) | |
| Comparisons | [Compare Noca](https://noca.ai/compare/) | |
| Glossary | [Glossary](https://noca.ai/glossary/) | |
| Support | [Help Center](https://support.noca.ai/) | |
| Videos | [Video library](https://noca.ai/videos/) | |
| Machine-readable index | [llms.txt](https://noca.ai/llms.txt) | |

## Related Noca products

- [Platform overview](https://noca.ai/platform-overview/)
- [Noca Apps (Prompt to App)](https://noca.ai/prompt-to-app/)
- [Noca Flows (Prompt to Flow)](https://noca.ai/prompt-to-flow/)
- [Document Generation](https://noca.ai/document-generation/)
- Solution: [All solutions](https://noca.ai/solutions/)
- Customer story: [All customer stories](https://noca.ai/customers/)
- Comparison: [Compare Noca](https://noca.ai/compare/)

## About Noca

Noca is an AI business automation platform that combines apps, forms, document generation, e-signatures, workflows, AI agents and 60+ enterprise integrations (Salesforce, NetSuite, SAP, Priority, HubSpot, monday.com and more). Teams build with natural-language prompts and run their processes from ChatGPT, Claude and Grok through the Noca MCP Server.
