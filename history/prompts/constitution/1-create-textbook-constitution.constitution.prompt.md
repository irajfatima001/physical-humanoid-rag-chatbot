---
id: 1
title: Create textbook constitution
stage: constitution
date: 2025-12-08
surface: agent
model: Qwen
feature: none
branch: main
user: qwenuser
command: /sp.constitution
labels: ["constitution", "textbook", "physical-ai", "humanoid-robotics"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution  Create a Spec-Kit-Plus compliant "constitution.md" for my textbook project.

Use the same style, clarity, and structure as the /sp.constitution reference (AI-native software development), but tailor it entirely to THIS book's content only.

The textbook you are defining the constitution for is:

"AI-Native Textbook - Physical AI & Humanoid Robotics"

Use ONLY the following document details as the authoritative source of scope, modules, constraints, and expectations:

FOCUS & THEME:
- Physical AI: AI systems operating in the real, physical world.
- Embodied intelligence bridging digital brains and physical bodies.
- Humanoid Robotics as the capstone.

COURSE MODULES:
1. The Robotic Nervous System (ROS 2)
2. The Digital Twin (Gazebo & Unity)
3. The AI-Robot Brain (NVIDIA Isaac)
4. Vision-Language-Action (LLMs + Robotics)

LEARNING OUTCOMES:
- Physical AI principles
- ROS 2 mastery
- Simulation (Gazebo/Unity)
- NVIDIA Isaac AI robot platform
- Humanoid design & interaction
- GPT-based conversational robotics

WEEKLY STRUCTURE:
Weeks 1-13 with topics exactly as listed (intro → ROS2 → Gazebo → Isaac → Humanoid robotics → Conversational robotics).

ASSESSMENTS:
- ROS 2 project
- Gazebo simulation
- Isaac perception pipeline
- Final simulated humanoid with conversational AI

HARDWARE REQUIREMENTS:
- Digital Twin Workstation (RTX 4070 Ti+)
- Jetson Orin Kits
- RealSense cameras, IMUs, microphones
- Robot options (Unitree Go2, G1, OP3, etc.)
- On-prem lab vs cloud-native Ether Lab

WHAT THE CONSTITUTION MUST DEFINE:
- Mission & scope of the textbook
- Authoring principles (accuracy, clarity, reproducibility)
- Pedagogical tone & writing style (technical but accessible)
- Content depth expectations (academic rigor)
- Requirements for describing ROS2, Gazebo, Isaac, VLA
- Rules for diagrams, code samples, simulation steps
- Hardware accuracy standards
- Structure rules (modules, chapters, week mapping)
- Citation/verification rules (based on reference constitution)
- Safety requirements (no hallucinated robotics physics)
- Success criteria for the final book

FORMAT:
- Output a clean, structured Markdown "constitution.md"
- Similar length and structure as /sp.constitution
- Only generate the constitution, not the book itself.

## Response snapshot

I have successfully created a Spec-Kit-Plus compliant constitution for your "AI-Native Textbook - Physical AI & Humanoid Robotics". Here is the summary:

**New version:** 1.0.0 (Initial version)
**Bump rationale:** This is the initial creation of the textbook constitution, establishing core principles for Physical AI, ROS 2 mastery, simulation, NVIDIA Isaac platform, Vision-Language-Action integration, and safety/hardware accuracy.

**Files updated:** 
- `.specify/memory/constitution.md` (updated with textbook-specific content)

**Files flagged for manual follow-up:**
- `.specify/templates/plan-template.md` - The "Constitution Check" section should align with the new textbook principles (though this is handled dynamically by the `/sp.plan` command)

**Suggested commit message:** `docs: create textbook constitution for Physical AI & Humanoid Robotics (v1.0.0)`

The constitution has been created with all the required elements:
- Six core principles specific to the textbook's focus areas
- Hardware requirements and technical standards
- Content structure and pedagogical guidelines
- Governance section for managing the textbook project
- Sync Impact Report included as an HTML comment at the top

## Outcome

- ✅ Impact: Created initial textbook constitution for Physical AI & Humanoid Robotics
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with textbook-specific constitution
- 🔁 Next prompts: Would involve creating specific textbook modules based on the constitution
- 🧠 Reflection: The process followed all required steps including loading template, extracting tokens, collecting values, drafting content, performing consistency checks, generating impact report, validating the content, and writing to the target file.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): all validation checks passed
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a