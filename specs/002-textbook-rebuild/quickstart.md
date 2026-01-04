# Quickstart Guide: Physical AI & Humanoid Robotics Textbook

## Prerequisites

Before working on the textbook content, ensure you have:

- Node.js (version 18 or higher)
- npm or yarn package manager
- Git for version control
- A text editor or IDE (VS Code recommended)
- Basic understanding of Markdown syntax
- Familiarity with Docusaurus (optional but helpful)

## Environment Setup

### 1. Clone the Repository

```bash
git clone [repository-url]
cd spackit
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Start Local Development Server

```bash
npm run start
```

This will start a local server at `http://localhost:3000` where you can view the textbook as you make changes.

## Textbook Structure Overview

The Physical AI & Humanoid Robotics textbook is organized as:

1. **Overview Files** - High-level introductions and foundational concepts
2. **Week Files** - 13 weeks of progressive learning (surface-level concepts)
3. **Module Files** - 4 in-depth modules for deep learning (detailed concepts)
4. **Reference Files** - Hardware requirements, capstone projects, etc.

## Creating New Content

### 1. Content Structure

All textbook files must follow this standard structure:

```markdown
---
title: [File Title]
description: [Brief description of content]
tags: [relevant tags]
---

## Objectives
- [Learning objective 1]
- [Learning objective 2]
- [Learning objective 3]

## Theory
[Theoretical concepts and explanations]

## Examples
[Practical examples with code snippets and diagrams]

## Simulation Steps
[Steps to implement concepts in simulation environment]

## Exercises
[Related practice problems]

## Summary
[Key takeaways and important points]
```

### 2. Filename Conventions

- Week files: `week-##-[description].md` (e.g., `week-01-introduction-to-physical-ai.md`)
- Module files: `module-#-[description].md` (e.g., `module-1-ros2.md`)
- Module chapters: `module-#-chapter-#-[description].md` (e.g., `module-1-chapter-1-basics.md`)
- Overview files: `[topic]-overview.md` (e.g., `ros2-overview.md`)

### 3. Adding Code Samples

When including code samples, use these syntax highlighting:

- ROS2 Python code: `{language=python}`
- Isaac code: `{language=python}` or `{language=c++}`
- Configuration files: `{language=yaml}`, `{language=xml}`, etc.
- Command line: `{language=bash}`

### 4. Adding Diagrams

Use Mermaid for diagrams:

```mermaid
graph TD
    A[Start] --> B{Decision}
    B --> C[Option 1]
    B --> D[Option 2]
```

### 5. Internal Linking

Link to other textbook content using relative paths:

```markdown
[Link text](./path-to-file.md)
```

## Updating Existing Files

1. Locate the file in the `/docs` directory
2. Update content to match the required structure
3. Ensure content aligns with Physical AI & Humanoid Robotics constitution
4. Add appropriate code samples, diagrams, and tables
5. Update learning objectives and exercises as needed

## Validation and Testing

### 1. Preview Changes

Always preview your changes by running the development server:

```bash
npm run start
```

### 2. Check for Broken Links

Docusaurus has built-in tools to check for broken links:

```bash
npm run build
```

### 3. Validate Content Structure

Ensure all files follow the required structure: Objectives → Theory → Examples → Simulation Steps → Exercises → Summary.

## Building and Deployment

### 1. Build for Production

```bash
npm run build
```

### 2. Deploy

Deployment is typically handled through a CI/CD pipeline, but locally you can serve the build:

```bash
npm run serve
```

## Best Practices

1. **Follow Constitution**: All content must align with the Physical AI & Humanoid Robotics constitution
2. **Progressive Learning**: Ensure content builds logically from basic to advanced concepts
3. **Practical Examples**: Include ROS2 Python and Isaac code samples where relevant
4. **Visual Aids**: Use Mermaid diagrams and tables to clarify complex concepts
5. **Safety First**: Ensure all hardware recommendations and procedures follow safety protocols
6. **Verification**: Validate all code samples and simulation steps work as described

## Help and Support

- For content-specific questions, refer to the Physical AI & Humanoid Robotics constitution
- For technical issues with the documentation platform, consult the Docusaurus documentation
- For collaboration and review processes, follow the established team workflows