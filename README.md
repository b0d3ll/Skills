# Skills

Read this in: [Svenska](./README.sv.md)

A collection of structured playbooks and instructions (referred to as "skills") for Claude and other AI assistants. These instructions guide an AI to act as an expert in specific domains such as business strategy, growth, product development, and mindset.

---

## Overview of Available Skills

Here are the skills available in this library:

| Skill | Description | Use Cases / Trigger | File Link |
| :--- | :--- | :--- | :--- |
| **AI-Native Founder Playbook** | Guides founders through the AI-native startup lifecycle from idea to MVP, launch, and scale. | Startup validation, problem-solution fit, MVP scoping, agentic coding, technical debt, GTM, and launch readiness audits. | [ai-native-founder-playbook/SKILL.md](./ai-native-founder-playbook/SKILL.md) |
| **Consumer App Viral Growth Playbook** | Builds a repeatable viral growth and UGC distribution system for consumer apps. | Growth strategies, app marketing systems, UGC creator systems, onboarding/paywall conversion optimization. | [consumer-app-viral-growth-playbook/SKILL.md](./consumer-app-viral-growth-playbook/SKILL.md) |
| **Product to Company Playbook** | Helps turn a feature or product idea into a focused, validated company-building plan using Startup Secrets methods. | Evaluating if an idea is a feature/product/company, defining Minimum Viable Segment (MVS), customer pain validation. | [product-to-company-playbook/SKILL.md](./product-to-company-playbook/SKILL.md) |
| **Service Business Growth Diagnostic** | Diagnoses and improves local service businesses by finding supply or demand constraints and optimizing flow. | Local service business audits (home services, contractors), landing pages, pricing, reactivation email campaigns, partnerships. | [service-business-growth-diagnostic/SKILL.md](./service-business-growth-diagnostic/SKILL.md) |
| **Subconscious Wealth Mindset Playbook** | Converts Napoleon Hill-inspired wealth mindset and mental programming into structured coaching workflows. | Subconscious reprogramming, autosuggestion, goal setting, overcoming fear, night reflection routines, and success mindset. | [subconscious-wealth-mindset-playbook/SKILL.md](./subconscious-wealth-mindset-playbook/SKILL.md) |

---

## Repository Structure

Each skill is organized into its own folder with the following structure:

```
[skill-name]/
├── SKILL.md          # Main instruction file for the AI assistant, including YAML frontmatter
├── references/       # Reference materials, transcripts, or source research
└── scripts/          # Scripts for validation and development (e.g., validate_skill.py)
```

---

## How to Use a Skill

There are several ways to load and use these playbooks in your workflow:

### 1. Claude Projects (Recommended)
1. Create a new Project on [Claude.ai](https://claude.ai).
2. Click **Add Content** -> **Choose Files**.
3. Upload `SKILL.md` from the relevant folder.
4. Claude will now adhere to the playbook's rules, guidelines, and response patterns in all chats within that project.

### 2. Claude Code or CLI
If you are using Claude in your terminal (e.g., Claude Code):
- Reference the file directly in your prompt (e.g., `Follow the instructions in ai-native-founder-playbook/SKILL.md to analyze my idea...`).

### 3. System Prompts in API / Other Tools
Copy the content below the YAML frontmatter in `SKILL.md` and paste it as the system instruction/prompt in your API call or chosen AI interface.

---

## Development and Skill Validation

To ensure that each skill maintains high quality and is correctly formatted, validation scripts are included.

### Validation Rules
Each `SKILL.md` must meet the following requirements:
- Start with YAML frontmatter (delimited by `---`).
- Contain a valid kebab-case `name`.
- Contain a `description` that explains when the skill should be used, containing the phrase `"Use when"`.
- The description must not contain angle brackets (`<` or `>`).
- No `README.md` files are allowed inside individual skill folders (all documentation is consolidated in the root README files).

### Running Validation
To run the validation for a specific skill, execute its validation script in your terminal:
```bash
python ./[skill-name]/scripts/validate_skill.py
```
