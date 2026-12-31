# Agensi security-review integration

The **Medical-CLI** repository is a standalone developer application, not an Agensi skill payload. Do not instruct an Agensi agent to clone this repository or execute `pip install` during skill use.

## Rejection remediation

Agensi review identified `SKILL.md` lines 23–39 in the **submitted Agensi package**, which reportedly instruct an agent to clone this repository and run `pip install`. That file is **not present in this repository**; fixing this repository alone does not update the submitted Agensi package. Update the original skill package in the Agensi dashboard.

Remove all runtime directives to `git clone`, `pip install`, run shell bootstrap scripts, download-and-execute code, or invoke remote installers. A documentation-only link to this repository is fine when it is not an instruction to retrieve or execute code. An Agensi skill should use only allowed, already available tools and bundled content, with no automatic installation or execution of external code.

See [agensi/SKILL.md](agensi/SKILL.md) for a compliant, self-contained replacement that uses web-accessible PubMed research through an agent's **existing** approved tools, without invoking this Python application. Verify tool availability and obtain patient-data consent for any external transmission; never assume clinical validity. If needed, package that file and its bundled references through Agensi rather than directing the agent to fetch source files.

**Important:** This is a proposed remediation, not an Agensi approval, endorsement, or clinical validation. Submit only after inspecting the actual Agensi package and its complete content. No automatic resubmission occurs.
