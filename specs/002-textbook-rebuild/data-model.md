# Data Model: Physical AI & Humanoid Robotics Textbook

## Textbook File Entity

### Attributes
- **filename**: String (e.g., "week-01-introduction-to-physical-ai.md", "module-1-chapter-1-basics.md")
- **title**: String (human-readable title)
- **type**: Enum (overview|week|module|chapter|exercise|summary|reference)
- **module**: Int (1-4, null for overview/week files)
- **week**: Int (1-13, null for module files)
- **chapter**: Int (1-4, for module chapters)
- **prerequisites**: Array<String> (other files required as prerequisites)
- **learning_objectives**: Array<String> (specific learning outcomes)
- **content**: Text (main content in markdown format)
- **diagrams**: Array<Mermaid> (diagram definitions)
- **code_samples**: Array<CodeBlock> (ROS2 Python, Isaac code examples)
- **tables**: Array<Table> (comparative or reference tables)
- **exercises**: Array<Exercise> (practice problems)
- **summary_points**: Array<String> (key takeaways)

### Relationships
- **prerequisite_of**: Array<TextbookFile> (files that require this as prerequisite)
- **next**: TextbookFile (next file in sequence)
- **parent**: TextbookFile (module that contains this week/chapter)

## Module Entity

### Attributes
- **id**: Int (1-4)
- **name**: String (e.g., "The Robotic Nervous System")
- **description**: String (summary of module content)
- **chapters**: Array<TextbookFile> (ordered list of chapter files)
- **exercises**: TextbookFile (exercises file)
- **summary**: TextbookFile (summary file)
- **references**: TextbookFile (references file)

### Relationships
- **previous_module**: Module (null for module 1)
- **next_module**: Module (null for module 4)
- **associated_weeks**: Array<TextbookFile> (weeks that reference this module)

## Week Entity

### Attributes
- **week_number**: Int (1-13)
- **title**: String (e.g., "Introduction to Physical AI")
- **content_file**: TextbookFile (the week's content file)
- **learning_outcomes**: Array<String> (what students should learn)
- **covered_modules**: Array<Module> (modules that are the focus of this week)

### Relationships
- **previous_week**: Week (null for week 1)
- **next_week**: Week (null for week 13)
- **associated_chapters**: Array<TextbookFile> (chapters that align with this week)

## Exercise Entity

### Attributes
- **id**: String (unique identifier)
- **title**: String (exercise title)
- **description**: String (what the exercise is asking)
- **difficulty**: Enum (beginner|intermediate|advanced)
- **type**: Enum (theoretical|practical|simulation|coding)
- **required_tools**: Array<String> (ROS2, Isaac, Gazebo, etc.)
- **solution**: Text (how to complete the exercise)
- **hints**: Array<String> (helpful tips)

### Relationships
- **associated_topic**: TextbookFile (what content this exercise is based on)
- **prerequisites**: Array<TextbookFile> (what should be learned before this exercise)

## Code Sample Entity

### Attributes
- **id**: String (unique identifier)
- **language**: Enum (ros2-python|isaac|mermaid|bash|yaml|xml)
- **title**: String (brief description of what the code does)
- **code**: Text (the actual code sample)
- **description**: String (explanation of the code)
- **use_case**: String (when and where to use this code)
- **prerequisites**: Array<String> (what needs to be set up first)

### Relationships
- **associated_topic**: TextbookFile (what content this code sample supports)
- **module**: Module (what module this code sample is relevant to)

## Content Structure Template

Each TextbookFile must follow this structure:

```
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

## Validation Rules

1. Every TextbookFile must have a unique filename following the pattern: [type]-[number]-[description].md
2. All content must align with the Physical AI & Humanoid Robotics constitution
3. Learning objectives must be specific, measurable, and achievable
4. Code samples must be verified to work in the target environment (ROS2/Isaac)
5. All exercises must have clearly defined solutions
6. Prerequisites must be validated to ensure no gaps in learning progression
7. Content must follow the progression from basic to advanced concepts
8. All external links must be validated and working
9. Diagrams must accurately represent the concepts being taught
10. Hardware requirements must be specified for each relevant topic