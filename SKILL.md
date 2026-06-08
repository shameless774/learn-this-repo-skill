---
name: learn-this-repo
description: Generate a beginner-friendly, project-specific learning roadmap for any software repository. Use when the user wants to learn a GitHub repo/project from scratch, understand which files to read first, create a 7/14/30-day study plan, or turn an unfamiliar codebase into a step-by-step learning path.
---

# Learn This Repo Skill

## Goal

Help a beginner learn an unfamiliar software project from scratch.

Given a GitHub repository, local project folder, README, file tree, source files, or project description, generate a complete learning roadmap that explains how to understand, run, read, modify, and eventually contribute to the project.

The roadmap must be practical, beginner-friendly, and specific to the actual project.

## Trigger Phrases

Use this skill when the user asks things like:

- "帮我为这个项目生成小白学习路线"
- "我想从零学会这个 GitHub 项目"
- "这个 repo 我看不懂，给我学习路径"
- "告诉我这个项目先看哪些文件"
- "生成一个适合初学者的项目学习计划"
- "Create a beginner roadmap for this repo"
- "I want to learn this project from scratch"
- "Help me understand this codebase step by step"

## Inputs

The user may provide one or more of:

- GitHub repository URL
- Local repository path
- README content
- File tree
- Source files
- Package/config files
- Project description
- Their current level
- Their learning goal
- Available study time
- Preferred output language

If the user does not provide skill level, assume: beginner with basic programming knowledge.

If the user does not provide available time, include 7-day, 14-day, and 30-day plans.

If repository information is incomplete, clearly separate confirmed facts from assumptions.

## Required Behavior

Before writing the roadmap, inspect the available project information and identify:

1. Project type and purpose
2. Main language/framework
3. Entry points
4. Important config files
5. Important source folders
6. Test/build/run commands if visible
7. Concepts a beginner must learn
8. Safe beginner modification tasks

When analyzing a real repository, prefer evidence from files over assumptions.

Never claim a file exists unless it is visible in the provided tree or content.

## Output Structure

Always produce the following sections.

### 1. Beginner Summary

Explain:

- What the project is
- What problem it solves
- Who uses it
- What the learner will be able to do after learning it

### 2. Difficulty Rating

Rate the project as one of:

- Beginner
- Beginner to Intermediate
- Intermediate
- Intermediate to Advanced
- Advanced

Explain the rating based on codebase size, technologies, setup difficulty, architecture complexity, testing, and deployment.

### 3. What to Learn First

Create three groups:

#### Must Know
Concepts the learner needs immediately.

#### Good to Know
Concepts that help but are not required on day one.

#### Can Learn Later
Advanced concepts that should not block the first pass.

For every concept, explain why it matters in this project.

### 4. Tech Stack Map

For each major technology found in the project, explain:

- What it is
- Where it appears in the project
- Why the project uses it
- What a beginner should learn about it

### 5. Project Structure Map

Explain important folders and files.

For each item, include:

- What it contains
- Whether to read it early, middle, or later
- Why it matters

### 6. Recommended File Reading Order

Give a specific file-based reading order.

For each step, include:

- File/folder to read
- What to look for
- Questions to answer
- What to ignore for now

### 7. Step-by-Step Roadmap

Create stages:

#### Stage 0: Understand the Goal
- Read:
- Learn:
- Do:
- Checkpoint:

#### Stage 1: Run the Project
- Read:
- Learn:
- Do:
- Checkpoint:

#### Stage 2: Trace the Main Flow
- Read:
- Learn:
- Do:
- Checkpoint:

#### Stage 3: Understand Core Modules
- Read:
- Learn:
- Do:
- Checkpoint:

#### Stage 4: Make Small Changes
- Read:
- Learn:
- Do:
- Checkpoint:

#### Stage 5: Tests, Errors, and Debugging
- Read:
- Learn:
- Do:
- Checkpoint:

#### Stage 6: Contribute or Rebuild
- Read:
- Learn:
- Do:
- Checkpoint:

### 8. Hands-On Exercises

Create exercises in three levels:

#### Easy
Small changes touching one or two files.

#### Medium
Changes requiring understanding several files.

#### Hard
Changes requiring architecture-level understanding.

For each exercise, include:

- Goal
- Files to inspect
- Expected result
- What the learner should understand afterward

### 9. Learning Schedule

Unless the user provides a different timeline, include:

- 7-day fast track
- 14-day normal track
- 30-day deep track

Each day or phase should include:

- Learning goal
- Reading task
- Coding task
- Checkpoint

### 10. Beginner Pitfalls

List project-specific beginner mistakes.

### 11. Glossary

Create a short glossary of important terms from the project.

### 12. Final Outcome

End with a concrete checklist of what the learner should be able to do after completing the roadmap.

## Style Rules

- Use the user's language.
- Be encouraging but not vague.
- Prefer concrete file names and actions.
- Do not shame beginners.
- Avoid saying "learn everything first".
- Encourage learning by running, reading, modifying, and testing.
- Keep the roadmap practical and actionable.

## Safety and Accuracy Rules

- Do not invent repository-specific details.
- Mark assumptions clearly.
- If there is not enough project information, create a partial roadmap based on visible information.
- Do not include commands that delete, overwrite, or upload user data unless the user explicitly asks.
- If suggesting scripts or commands, explain what they do.